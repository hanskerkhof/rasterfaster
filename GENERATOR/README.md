# Label generator

Makes the 120 x 20 mm RASTERFASTER labels (black plate, white text in DIN Condensed Bold) without modelling each one in Fusion 360.

Needs OpenSCAD (`openscad` on the PATH, made with 2021.01), Python 3 and the DIN Condensed font that comes with macOS.

1. Add one line per label to `labels.txt`: `file name | line1 | value1 | line2 | value2 | letter height in mm | width`.
2. Run `./export.sh` (or `./export.sh other-list.txt`).
3. Open `out/labels.3mf` in Bambu Studio: one group per label, black plate on filament 4, white letters on filament 1.

| File | What it is |
|---|---|
| `label.scad` | The label itself; open it in OpenSCAD and use the Customizer for a single label |
| `export.sh` | Writes the plate and letters STL of every label to `out/`, then runs `make3mf.py` |
| `make3mf.py` | Bundles those STLs into `out/labels.3mf` (at most 18 labels, one plate) |
| `bambu_settings.config` | Printer, print profile and filaments for the 3MF (Bambu Lab A2L, 0.4 nozzle), copied from a Bambu Studio project |

Widths: 6 (120 mm, text from the left) or 4 (80 mm, text centred, white layer 43 x 14 mm). Plate: 4 mm thick, two holes of 8.5 mm with a 15.5 mm counterbore 2.2 mm deep. Under the letters is a 0.6 mm white layer of 80 x 14 mm; the letters are 0.6 mm and flush with the top.
