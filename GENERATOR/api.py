"""The parts generator's own API (for frontend/3d-generator): makes parts from a few fields and keeps them in the library. First kind: labels.

It is a separate process on port 8101: the API of the 3d-tool (backend/, port 8100) does not know about it. From backend/ it only imports
helpers, and it writes nothing outside the library's GENERATED folder except deleted labels (<backup>/_GENERATOR_DELETED).

It also serves the built app (frontend/3d-generator, `npm run build`) at http://localhost:8101, from where it can be installed as a PWA.

Run: backend/.venv1/bin/python GENERATOR/api.py      (env: RF_ROOT, RF_BACKUP, RF_DOCS, RF_GENERATOR_PORT, RF_GENERATOR_FRONTEND)

    GET    /api/generator/info              what the page needs: letter widths of label.scad, the library folder, what is missing
    GET    /api/generator/events            server-sent events: the version of the built app, again when a new build appears
    GET    /api/generator/font              DIN Condensed Bold, for the live preview
    GET    /api/generator/labels            the generated labels, newest first
    POST   /api/generator/labels            make (or remake) one: two STL files and a .label.json with the fields
    DELETE /api/generator/labels/{id}       move the label's files out of the library (409 when a document uses it; ?force=true)
    GET    /api/generator/labels.3mf?id=..  a Bambu Studio project with the chosen labels

GENERATOR/label.scad is the only description of the geometry: the STL files are made with OpenSCAD from it.
Env: RF_GENERATED (folder inside the library, default GENERATED/LABELS), RF_OPENSCAD, RF_LABEL_FONT.
"""
import asyncio
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Annotated, Literal

import uvicorn
from fastapi import APIRouter, FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse, Response, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator

sourceDir = Path(__file__).resolve().parent
backendDir = sourceDir.parent / "backend"
sys.path.append(str(backendDir))

import appconfig  # noqa: E402  (where the library, the backups and the documents are: the same rules as the 3d-tool)
from rf_library import ops  # noqa: E402

sidecarSuffix = ".label.json"
# files the browser must always re-check, or a new build is not noticed
revalidatedFiles = {"", "index.html", "ngsw.json", "ngsw-worker.js", "manifest.webmanifest"}
noControls = r"^[^\x00-\x1f\x7f]*$"


class LabelFields(BaseModel):
    prefix: str = Field(default="27.1 NB LABELS", max_length=60, pattern=noControls)
    name: str = Field(min_length=1, max_length=80, pattern=noControls)
    line1: str = Field(default="", max_length=60, pattern=noControls)
    value1: str = Field(default="", max_length=60, pattern=noControls)
    line2: str = Field(default="", max_length=60, pattern=noControls)
    value2: str = Field(default="", max_length=60, pattern=noControls)
    capHeight: float = Field(default=0, ge=0, le=14)  # 0: automatic
    units: Literal[4, 6] = 6  # width on the 20 mm grid

    @field_validator("prefix", "name")
    @classmethod
    def trimmed(cls, text: str) -> str:
        return text.strip()


class LabelRequest(LabelFields):
    overwrite: bool = False


class Label(LabelFields):
    id: str  # the file name of the plate without .stl
    plate: str  # library paths, as the file list of the app knows them
    letters: str
    modified: str


def openscad_path() -> str | None:
    found = os.environ.get("RF_OPENSCAD") or shutil.which("openscad")
    if found:
        return found
    return next((p for p in ("/opt/homebrew/bin/openscad", "/usr/local/bin/openscad") if Path(p).exists()), None)


def font_path() -> Path:
    return Path(os.environ.get("RF_LABEL_FONT", "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"))


def letter_widths(scad: str) -> dict[str, int]:
    """The width table of label.scad: the preview places letters with the same numbers."""
    table = scad[scad.index("widths = ["):scad.index("two_lines =")]
    return {json.loads(f'"{char}"'): int(width) for char, width in re.findall(r'\["((?:\\.|[^"\\])+)",(\d+)\]', table)}


def scad_string(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_stl(openscad: str, fields: LabelFields, part: str, target: Path) -> None:
    values = {"part": part, "line1": fields.line1, "value1": fields.value1, "line2": fields.line2, "value2": fields.value2}
    command = [openscad, "-o", str(target), "-D", f"cap_height={fields.capHeight}", "-D", f"grid_units={fields.units}"]
    for key, value in values.items():
        command += ["-D", f"{key}={scad_string(value)}"]
    try:
        done = subprocess.run(command + [str(sourceDir / "label.scad")], capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail="OpenSCAD took too long")
    if done.returncode != 0 or not target.is_file():
        errors = [line for line in done.stderr.splitlines() if line.startswith("ERROR")]
        raise HTTPException(status_code=422, detail=errors[0] if errors else "OpenSCAD could not make this label")


def build_state(directory: Path | None) -> dict | None:
    """Which build of the app is on disk: its version and an id that changes with every build. None while there is none (or it is being written)."""
    if directory is None:
        return None
    try:
        data = (directory / "ngsw.json").read_bytes()
        return {"version": str(json.loads(data)["appData"]["version"]), "build": hashlib.sha1(data).hexdigest()[:12]}
    except (OSError, ValueError, KeyError, TypeError):
        return None


async def build_events(directory: Path | None, disconnected, seconds: float = 2):
    """The event stream: the build now, then every new one; a comment in between keeps a dead connection from staying open."""
    sent = None
    while not await disconnected():
        state = build_state(directory)
        if state and state != sent:
            sent = state
            yield f"event: build\ndata: {json.dumps(state)}\n\n"
        else:
            yield ": waiting\n\n"
        await asyncio.sleep(seconds)


def load_3mf_builder():
    spec = importlib.util.spec_from_file_location("rf_make3mf", sourceDir / "make3mf.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.build_3mf


def create_router(libraryRoot: Path, backupRoot: Path, documentsRoot: Path, built: Path | None = None) -> APIRouter:
    router = APIRouter(prefix="/api/generator")
    folderName = os.environ.get("RF_GENERATED", "GENERATED/LABELS").strip("/")
    folder = libraryRoot / folderName

    def read_label(labelId: str) -> Label | None:
        plate, letters = folder / f"{labelId}.stl", folder / f"{labelId} LETTERS.stl"
        sidecar = folder / f"{labelId}{sidecarSuffix}"
        data = ops.read_json(sidecar, None)
        if not isinstance(data, dict) or not plate.is_file() or not letters.is_file():
            return None
        try:
            fields = LabelFields(**data)
        except ValueError:
            return None
        stamp = datetime.fromtimestamp(sidecar.stat().st_mtime, timezone.utc).isoformat()
        return Label(**fields.model_dump(), id=labelId, plate=f"{folderName}/{plate.name}",
                     letters=f"{folderName}/{letters.name}", modified=stamp)

    def require(labelId: str) -> Label:
        label = read_label(labelId) if "/" not in labelId and "\\" not in labelId else None
        if label is None:
            raise HTTPException(status_code=404, detail="no such label")
        return label

    @router.get("/info")
    def info():
        missing = []
        if not (sourceDir / "label.scad").is_file():
            missing.append("GENERATOR/label.scad")
        if openscad_path() is None:
            missing.append("OpenSCAD")
        if not font_path().is_file():
            missing.append("the DIN Condensed font")
        widths = letter_widths((sourceDir / "label.scad").read_text()) if (sourceDir / "label.scad").is_file() else {}
        return {"widths": widths, "folder": folderName, "missing": missing}

    @router.get("/events")
    async def events(request: Request):
        return StreamingResponse(build_events(built, request.is_disconnected), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})

    @router.get("/font")
    def font():
        if not font_path().is_file():
            raise HTTPException(status_code=404, detail="DIN Condensed Bold not found")
        return FileResponse(font_path(), media_type="font/ttf")

    @router.get("/labels", response_model=list[Label])
    def labels():
        if not folder.is_dir():
            return []
        found = [read_label(f.name[: -len(sidecarSuffix)]) for f in folder.glob(f"*{sidecarSuffix}")]
        return sorted((label for label in found if label), key=lambda label: label.modified, reverse=True)

    @router.post("/labels", response_model=Label, status_code=201)
    def make(request: LabelRequest):  # a plain def: runs in the thread pool, OpenSCAD takes a while
        openscad = openscad_path()
        if openscad is None or not (sourceDir / "label.scad").is_file():
            raise HTTPException(status_code=503, detail="OpenSCAD or GENERATOR/label.scad is missing")
        if not any((request.line1, request.value1, request.line2, request.value2)):
            raise HTTPException(status_code=422, detail="the label has no text")
        try:
            fileName = ops.clean_name(f"{request.prefix} {request.name}".strip() + ".stl", True)
        except ops.LibraryError as error:
            raise HTTPException(status_code=422, detail=str(error))
        labelId = fileName[: -len(".stl")]
        if labelId.upper().endswith(" LETTERS"):
            raise HTTPException(status_code=422, detail="a name cannot end in LETTERS")
        targets = [folder / f"{labelId}.stl", folder / f"{labelId} LETTERS.stl"]
        sidecar = folder / f"{labelId}{sidecarSuffix}"
        if any(t.exists() for t in targets):
            if not sidecar.is_file():
                raise HTTPException(status_code=422, detail="a file with this name exists that the generator did not make")
            if not request.overwrite:
                raise HTTPException(status_code=409, detail="a label with this name exists")
        folder.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as temporary:
            made = [Path(temporary) / "plate.stl", Path(temporary) / "letters.stl"]
            with ThreadPoolExecutor(max_workers=2) as pool:
                list(pool.map(lambda job: render_stl(openscad, request, *job), zip(("plate", "letters"), made)))
            # both exist now: only then is anything in the library replaced
            for source, target in zip(made, targets):
                shutil.move(source, target)
        ops.atomic_write_json(sidecar, LabelFields(**request.model_dump(exclude={"overwrite"})).model_dump())
        return require(labelId)

    @router.delete("/labels/{labelId}", status_code=204)
    def delete(labelId: str, force: bool = False):
        label = require(labelId)
        if not force:
            used = {**ops.documents_using(documentsRoot, label.plate, False), **ops.documents_using(documentsRoot, label.letters, False)}
            if used:
                raise HTTPException(status_code=409, detail=f"used in the document(s): {', '.join(sorted(used))}")
        # kept outside the library, not in the 3d-tool's Trash: that has an index which only its own API should write
        keep = backupRoot / "_GENERATOR_DELETED" / f"{time.strftime('%Y%m%d-%H%M%S')} {time.time_ns() % 1_000_000}" / folderName
        keep.mkdir(parents=True)
        for file in (folder / f"{labelId}.stl", folder / f"{labelId} LETTERS.stl", folder / f"{labelId}{sidecarSuffix}"):
            shutil.move(file, keep / file.name)
        return Response(status_code=204)

    @router.get("/labels.3mf")
    def project(id: Annotated[list[str], Query(min_length=1)]):
        chosen = [require(labelId) for labelId in id]
        buffer = io.BytesIO()
        try:
            load_3mf_builder()([(c.id, libraryRoot / c.plate, libraryRoot / c.letters) for c in chosen], buffer)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error))
        return Response(buffer.getvalue(), media_type="model/3mf", headers={"Content-Disposition": 'attachment; filename="labels.3mf"'})

    return router


def mount_app(app: FastAPI, directory: Path) -> bool:
    """Serves the built app at / (after the API routes). Returns whether there was a build."""
    if not (directory / "index.html").is_file():
        return False

    @app.middleware("http")
    async def revalidate_shell(request, call_next):
        response = await call_next(request)
        if request.url.path.rsplit("/", 1)[-1] in revalidatedFiles:
            response.headers["Cache-Control"] = "no-cache"
        return response

    app.mount("/", StaticFiles(directory=directory, html=True), name="app")
    return True


def create_app() -> FastAPI:
    paths = appconfig.resolve_paths(os.environ, sourceDir.parent, Path.home(), False, None)
    app = FastAPI(title="RASTERFASTER generator API")
    built = Path(os.environ.get("RF_GENERATOR_FRONTEND", sourceDir.parent / "frontend" / "3d-generator" / "dist" / "3d-generator" / "browser"))
    app.include_router(create_router(paths["libraryRoot"], paths["backupRoot"], paths["documentsRoot"], built))
    mount_app(app, built)
    return app


if __name__ == "__main__":
    uvicorn.run(create_app(), host="127.0.0.1", port=int(os.environ.get("RF_GENERATOR_PORT", "8101")),
                timeout_graceful_shutdown=1)  # an open event stream must not keep Ctrl-C waiting
