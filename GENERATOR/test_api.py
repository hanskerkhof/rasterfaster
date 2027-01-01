"""The label generator API (run: backend/.venv1/bin/python -m pytest GENERATOR). The real OpenSCAD run is skipped where OpenSCAD is not installed."""
import asyncio
import io
import zipfile

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

import api as generator


@pytest.fixture
def client(tmp_path):
    app = FastAPI()
    app.include_router(generator.create_router(tmp_path / "lib", tmp_path / "backup", tmp_path / "docs"))
    (tmp_path / "lib").mkdir()
    return TestClient(app)


def fake_render(openscad, fields, part, target):
    target.write_text("solid x\nfacet normal 0 0 1\nouter loop\nvertex 0 0 0\nvertex 1 0 0\nvertex 0 1 0\nendloop\nendfacet\nendsolid x\n")


@pytest.fixture
def fake(monkeypatch):
    monkeypatch.setattr(generator, "render_stl", fake_render)
    monkeypatch.setattr(generator, "openscad_path", lambda: "openscad")


def test_widths_come_from_the_scad_file():
    widths = generator.letter_widths((generator.sourceDir / "label.scad").read_text())
    assert widths["N"] == 444 and widths['"'] > 0 and widths["\\"] > 0


def test_make_list_conflict_and_delete(client, fake, tmp_path):
    body = {"name": "PLAY_06", "line1": "NB_PLAY_06"}
    made = client.post("/api/generator/labels", json=body)
    assert made.status_code == 201
    assert made.json()["plate"] == "GENERATED/LABELS/27.1 NB LABELS PLAY_06.stl"
    assert client.post("/api/generator/labels", json=body).status_code == 409
    assert client.post("/api/generator/labels", json={**body, "overwrite": True}).status_code == 201
    assert [item["name"] for item in client.get("/api/generator/labels").json()] == ["PLAY_06"]

    project = client.get("/api/generator/labels.3mf", params={"id": made.json()["id"]})
    assert "3D/3dmodel.model" in zipfile.ZipFile(io.BytesIO(project.content)).namelist()

    assert client.delete(f"/api/generator/labels/{made.json()['id']}").status_code == 204
    assert client.get("/api/generator/labels").json() == []
    assert list((tmp_path / "backup" / "_GENERATOR_DELETED").rglob("*.stl"))


def test_delete_asks_when_a_document_uses_the_label(client, fake, tmp_path):
    made = client.post("/api/generator/labels", json={"name": "used", "line1": "a"}).json()
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "d.json").write_text('{"id": "d", "name": "Rack", "items": [{"path": "%s"}]}' % made["plate"])
    url = f"/api/generator/labels/{made['id']}"
    assert client.delete(url).status_code == 409
    assert client.delete(url, params={"force": True}).status_code == 204


def test_refuses_bad_input_and_foreign_files(client, fake, tmp_path):
    assert client.post("/api/generator/labels", json={"name": "x"}).status_code == 422
    assert client.post("/api/generator/labels", json={"name": "../x", "line1": "a"}).status_code == 422
    assert client.post("/api/generator/labels", json={"name": "a", "line1": "a\nb"}).status_code == 422
    folder = tmp_path / "lib" / "GENERATED" / "LABELS"
    folder.mkdir(parents=True)
    (folder / "27.1 NB LABELS mine.stl").write_text("mine")
    assert client.post("/api/generator/labels", json={"name": "mine", "line1": "a", "overwrite": True}).status_code == 422
    assert (folder / "27.1 NB LABELS mine.stl").read_text() == "mine"


@pytest.mark.skipif(generator.openscad_path() is None, reason="OpenSCAD is not installed")
def test_openscad_makes_a_real_label(client):
    made = client.post("/api/generator/labels", json={"name": "Q", "line1": 'A"\\'})
    assert made.status_code == 201, made.text


def test_serves_the_built_app_next_to_the_api(tmp_path):
    (tmp_path / "index.html").write_text("app")
    app = FastAPI()
    app.get("/api/x")(lambda: "api")
    assert generator.mount_app(app, tmp_path)
    web = TestClient(app)
    assert web.get("/").text == "app" and web.get("/").headers["Cache-Control"] == "no-cache"
    assert web.get("/api/x").json() == "api"


@pytest.mark.skipif(generator.openscad_path() is None, reason="OpenSCAD is not installed")
def test_four_wide_label_is_80_mm_with_centred_text(client, tmp_path):
    made = client.post("/api/generator/labels", json={"name": "narrow", "line1": "HH", "units": 4}).json()
    for key, middle in (("plate", 40), ("letters", 40)):
        xs = [float(line.split()[1]) for line in (tmp_path / "lib" / made[key]).read_text().splitlines() if line.strip().startswith("vertex")]
        assert (min(xs) + max(xs)) / 2 == pytest.approx(middle, abs=0.3)
    assert client.post("/api/generator/labels", json={"name": "n", "line1": "a", "units": 5}).status_code == 422


def test_events_push_every_new_build(tmp_path):
    async def connected():
        return False

    async def run():
        stream = generator.build_events(tmp_path, connected, seconds=0)
        assert (await anext(stream)).startswith(":")  # no build yet
        (tmp_path / "ngsw.json").write_text('{"appData": {"version": "1.0.0"}}')
        assert '"version": "1.0.0"' in await anext(stream)
        assert (await anext(stream)).startswith(":")  # nothing new
        (tmp_path / "ngsw.json").write_text('{"appData": {"version": "1.1.0"}}')
        assert '"version": "1.1.0"' in await anext(stream)

    asyncio.run(run())
