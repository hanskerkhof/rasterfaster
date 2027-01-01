# RASTERFASTER generator

Makes parts for RASTERFASTER assemblies and keeps them in the library; for now: labels. Live preview while you type.

It runs next to the 3d-tool and does not change it: its own dev server (4201) and its own API (8101, `GENERATOR/api.py`).

```bash
npm run api    # the API, with the Python environment of backend/.venv1
npm start      # http://localhost:4201   (in a second terminal)
```

**As an installed app (PWA):** `npm run app` builds it and serves it together with the API on http://localhost:8101; open that in Chrome and
choose **Install Rasterfaster Generator** in the address bar (Safari: File ▸ Add to Dock). The app needs the API running (`npm run api` after a build).

A new build (`npm run build`) is announced to open apps at once: a **NEW** badge to reload.

First time: `npm ci`. Needs OpenSCAD and the DIN Condensed font of macOS.

**Save to library** makes `<prefix> <name>.stl` (black plate) and `<prefix> <name> LETTERS.stl` (white) with OpenSCAD from `GENERATOR/label.scad`, in
`~/Documents/3D/RASTERFASTER/GENERATED/LABELS`, so the 3d-tool lists them after **Reload**. Tick labels and press **Bambu 3MF** for a print project.
Removing a label moves its files to `_GENERATOR_DELETED` in the backup folder.

Environment of the API: `RF_ROOT`, `RF_BACKUP`, `RF_DOCS` (as for the 3d-tool's API), `RF_GENERATED`, `RF_OPENSCAD`, `RF_LABEL_FONT`, `RF_GENERATOR_PORT`.
