#!/usr/bin/env python3
"""Bundle the label STLs in out/ into a Bambu Studio project, out/labels.3mf.

Every label becomes one object with two parts (black plate, white letters).
Usage: make3mf.py [name ...]   (no names: every label in labels.txt)
Printer and filaments come from bambu_settings.config.
"""
import json, struct, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

HERE = Path(__file__).resolve().parent
WHITE, BLACK = 1, 4                    # filament slots in bambu_settings.config
COLUMNS_X, ROWS_Y = (100, 230), range(30, 255, 25)   # label centres on the bed
TOWER = (150, 270)                     # prime tower, clear of the labels
CENTRE = (60, 10, 2)                   # middle of a label in STL coordinates
CORE = ('unit="millimeter" xml:lang="en-US" '
        'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
        'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
        'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" '
        'requiredextensions="p"')
MODEL_REL = "http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"


def read_stl(path, centre=CENTRE):
    data = path.read_bytes()
    if data.startswith(b"solid") and b"vertex" in data[:600]:
        points = [tuple(map(float, line.split()[1:4])) for line in data.splitlines()
                  if line.strip().startswith(b"vertex")]
    else:
        count = struct.unpack_from("<I", data, 80)[0]
        points = [struct.unpack_from("<3f", data, 84 + 50 * i + 12 + 12 * k)
                  for i in range(count) for k in range(3)]
    index, triangles = {}, []
    for i in range(0, len(points), 3):
        tri = [index.setdefault(tuple(round(c - o, 5) for c, o in zip(p, centre)), len(index))
               for p in points[i:i + 3]]
        if len(set(tri)) == 3:
            triangles.append(tri)
    return list(index), triangles


def mesh_object(object_id, vertices, triangles):
    v = "".join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x, y, z in vertices)
    t = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in triangles)
    return (f'<object id="{object_id}" type="model"><mesh><vertices>{v}</vertices>'
            f'<triangles>{t}</triangles></mesh></object>')


def meta(key, value):
    return f'<metadata key="{key}" value={quoteattr(str(value))}/>'


def build_3mf(entries, target):
    """Writes a Bambu Studio project to `target` (a path or a file object). `entries`: [(title, plate stl, letters stl)]."""
    slots = [(x, y) for x in COLUMNS_X for y in ROWS_Y]
    if len(entries) > len(slots):
        raise ValueError(f"{len(entries)} labels do not fit on one plate (max {len(slots)})")

    settings = json.loads((HERE / "bambu_settings.config").read_text())
    settings["wipe_tower_x"], settings["wipe_tower_y"] = [str(TOWER[0])], [str(TOWER[1])]

    files, objects, items, configs, instances, rels = {}, [], [], [], [], []
    for n, ((title, plate, letters), (x, y)) in enumerate(zip(entries, slots), 1):
        group = 3 * n
        meshes, components, parts = [], [], []
        for k, (stl, slot) in enumerate(((plate, BLACK), (letters, WHITE))):
            part_id = group - 2 + k
            if k == 0:  # the plate says how wide this label is; the letters move with it
                xs = [v[0] for v in read_stl(stl, (0, 0, 0))[0]]
                centre = ((min(xs) + max(xs)) / 2, CENTRE[1], CENTRE[2])
            meshes.append(mesh_object(part_id, *read_stl(stl, centre)))
            components.append(f'<component p:path="/3D/Objects/label_{n}.model" objectid="{part_id}"/>')
            parts.append(f'<part id="{part_id}" subtype="normal_part">{meta("name", stl.name)}'
                         f'{meta("matrix", "1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1")}{meta("extruder", slot)}</part>')
        files[f"3D/Objects/label_{n}.model"] = f'<model {CORE}><resources>{"".join(meshes)}</resources></model>'
        rels.append(f'<Relationship Target="/3D/Objects/label_{n}.model" Id="rel-{n}" Type="{MODEL_REL}"/>')
        objects.append(f'<object id="{group}" type="model"><components>{"".join(components)}</components></object>')
        items.append(f'<item objectid="{group}" transform="1 0 0 0 1 0 0 0 1 {x} {y} {CENTRE[2]}" printable="1"/>')
        configs.append(f'<object id="{group}">{meta("name", title)}'
                       f'{meta("extruder", BLACK)}{"".join(parts)}</object>')
        instances.append(f'<model_instance>{meta("object_id", group)}{meta("instance_id", 0)}'
                         f'{meta("identify_id", 100 + n)}</model_instance>')

    rel_ns = 'xmlns="http://schemas.openxmlformats.org/package/2006/relationships"'
    files["[Content_Types].xml"] = (
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    files["_rels/.rels"] = (f'<Relationships {rel_ns}><Relationship Target="/3D/3dmodel.model" '
                            f'Id="rel-1" Type="{MODEL_REL}"/></Relationships>')
    files["3D/_rels/3dmodel.model.rels"] = f'<Relationships {rel_ns}>{"".join(rels)}</Relationships>'
    files["3D/3dmodel.model"] = (
        f'<model {CORE}><metadata name="Application">BambuStudio-{settings["version"]}</metadata>'
        '<metadata name="BambuStudio:3mfVersion">1</metadata>'
        f'<resources>{"".join(objects)}</resources><build>{"".join(items)}</build></model>')
    files["Metadata/model_settings.config"] = (
        f'<config>{"".join(configs)}<plate>{meta("plater_id", 1)}{meta("locked", "false")}'
        f'{"".join(instances)}</plate></config>')
    files["Metadata/project_settings.config"] = json.dumps(settings, indent=4)

    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for path, text in files.items():
            if not text.startswith(("<?xml", "{")):
                text = '<?xml version="1.0" encoding="UTF-8"?>\n' + text
            z.writestr(path, text)


def main():
    names = sys.argv[1:]
    if not names:
        for line in (HERE / "labels.txt").read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                names.append(line.split("|")[0].strip())
    entries = []
    for name in names:
        plate, letters = (HERE / "out" / f"27.1 NB LABELS {name}{suffix}.stl" for suffix in ("", " LETTERS"))
        for stl in (plate, letters):
            if not stl.exists():
                sys.exit(f"Missing {stl.name}: run export.sh first")
        entries.append(("NB LABELS " + name, plate, letters))
    target = HERE / "out" / "labels.3mf"
    try:
        build_3mf(entries, target)
    except ValueError as error:
        sys.exit(str(error))
    print(f"{target}  ({len(names)} labels)")


if __name__ == "__main__":
    main()
