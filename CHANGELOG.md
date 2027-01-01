# CHANGELOG

Newest first. Every bullet starts with its scope: **FE** (frontend, `frontend/3d-tool`) or **BE** (API, `backend`).

## 2027-01-01 - New label button (generator 0.1.5)

### Added
- **FE** (`frontend/3d-generator`): **New label** empties the form; the file name follows Line 1 until one is typed.

## 2027-01-01 - New version badge (generator 0.1.4)

### Added
- **FE** (`new-version.ts`) and **BE** (`GENERATOR/api.py`, `GET /api/generator/events`): the API pushes every new build over server-sent events; the app shows a **NEW** badge in the toolbar and on its Dock icon, and reloads into it on a click.

## 2027-01-01 - 4 wide labels (generator 0.1.3)

### Added
- **FE** (`frontend/3d-generator`) and **Tool** (`GENERATOR/label.scad`, `api.py`, `export.sh`, `make3mf.py`): a width choice, 6 wide (120 mm, as before) or 4 wide (80 mm) with the text centred between the holes.

## 2027-01-01 - The generator is installable, with its own icon (generator 0.1.2)

### Added
- **FE** (`frontend/3d-generator`): a PWA (manifest, service worker, "Update available" button) with its own icon: the cube in orange with a white plus, so it is not mistaken for the 3d-tool.
- **BE** (`GENERATOR/api.py`): serves the built app on port 8101 (`npm run app`).

## 2027-01-01 - Parts generator app, first kind: labels (generator 0.1.0)

### Added
- **FE** (`frontend/3d-generator`): a second Angular app (port 4201) with the layout and look of the 3d-tool: live 3D preview of a label while typing, a list of the generated labels, and a Bambu Studio 3MF of the ticked ones. The 3d-tool is not changed.
- **BE** (`GENERATOR/api.py`, port 8101, separate from the 3d-tool's API): makes the two STL files with OpenSCAD from `label.scad` and keeps them in the library under `GENERATED/LABELS`.

### Changed
- **Tool** (`GENERATOR/label.scad`, `make3mf.py`): text curves have 24 segments instead of 64, about half the OpenSCAD time; the 3MF builder can be used by the API.

## 2027-01-01 - Label generator (0.12.40)

### Added
- **Tool** (`GENERATOR/`): makes the 120 x 20 mm labels from a list of texts. `label.scad` (OpenSCAD) builds the black plate and the white letters, `export.sh` writes both STL files for every line of `labels.txt`, and `make3mf.py` bundles them into a Bambu Studio project with the filaments set.

## 2026-11-10 - Rendering panel: thumbnails in the queue (0.12.39)

### Changed
- **FE** (`app.html`, `app.scss`): the *Up next* list of the Rendering panel shows the quick draft of each waiting render (a picture, or the short video for a turntable) in front of its line, like the render that runs; a grey box of the same size stands in until its draft is made, so the rows do not jump. The API already made these drafts and told the page about them, so nothing changed in the backend.

## 2026-11-09 - Opening the catalog closes the file list's preview (0.12.38)

### Fixed
- **FE** (`app.ts`): the Quick Look preview of the file list stayed open, on top of the catalog, after **Open in Catalog** (and the **C** key or the Catalog button). Opening the catalog closes it now.

## 2026-11-09 - File list menu: Copy Name (0.12.37)

### Added
- **FE** (`library/tree/tree-panel.ts`): the context menu of the file list has **Copy Name** (**Copy Names** for several): the name only, without the folder and without `.stl`, one per line (a folder keeps its whole name, also when it has a dot in it).

## 2026-11-06 - The document panel is on top of the view's overlays (0.12.36)

### Fixed
- **FE** (`src/styles.scss`): the document panel had no stacking order of its own, so the dashed picture frame and the other overlays of the 3D view were drawn over it (the Views panel, with `z-index: 5`, was on top). Every floating panel (`float-panel`) now has `z-index: 5`.

## 2026-11-05 - A closed "Render ... is ready" message stays closed (0.12.35)

### Fixed
- **FE** (`render.service.ts`, `app.html`): the message "Render of … is ready: click to view" came back after it was closed: every page that loads (or reloads, e.g. into a new version) is told about the newest finished render by the API and showed its message again. The id of the render whose message was closed (✕) or opened is now kept in this browser (`rasterfaster.renderSeen`), and a render that was seen does not raise its message again (a new render does).

## 2026-11-05 - Docking: the panel itself has to reach the bottom (0.12.34)

### Fixed
- **FE** (`floating-panel.ts`): the drop zone never showed when a panel was dragged "all the way down": the rule was that the *pointer* had to reach the bottom edge, but the panel stops at the bottom with the pointer still on its bar, far above it. Now it docks when the panel's bottom edge reaches the bottom of the view and the drag goes on downward (a short drag down does not dock; a panel that was already hanging out of the view is fitted into it, 40 px short of the bottom, when the drag starts).

## 2026-11-05 - The button is called + View (0.12.32)

### Changed
- **FE** (`views-panel.ts`): **+ Save view** is **+ View** (its hover text says what it saves); the Views panel is 220 px wide by default (at least 200) now that its bar needs less room.

## 2026-11-05 - Docking: a panel dragged to the bottom becomes its top bar (0.12.33)

### Added
- **FE** (`panel-dock.ts`, `styles.scss`, `app.html`): **docking**. Drag a panel (Document, Views, Gallery or the Rendering… panel) down until its bottom edge is at the bottom of the view and you push on: a dashed zone shows ("Release to dock"), and on release the panel shrinks to its **top bar** in a row along the bottom (side by side, in the order they were docked, none wider than 260 px). On a docked bar the fold button is the **undock** button (⤢): the panel glides back to the place and size it had **before** the drag, in full; pressing the docked bar and moving up does the same. The move is a 280 ms glide. Docking only changes how a panel is drawn (`.float-panel.docked`), so its saved place and size are untouched; which panels are docked is remembered in this browser (`rasterfaster.dockedPanels`).

### Changed
- **FE** (`floating-panel.ts`, `panel-edges.ts`, `panel-fold.ts`, `views-panel.ts`, `images-panel.ts`, `document-panel.ts`): the panels share their code. **`FloatingPanel`** is the base of Views, Gallery and Document (place and size, fold, saving, move, resize, staying inside the view, docking; the document panel adds its magnets and the view-cube keep-out as overrides), `<app-panel-edges>` holds the resize handles, `<app-panel-fold dockId=…>` the fold / undock button. A new panel is: extend `FloatingPanel`, `this.setup({ id, minWidth, defaultWidth, minHeight })`, a `panel-bar` with `(pointerdown)="barDown($event)"`, `<app-panel-edges>`, a body. Places are kept under `rasterfaster.panel.<id>` (the old keys are read once). Moving a panel with a size of its own fits it in the view first.

## 2026-11-05 - The document panel has a title (0.12.31)

### Added
- **FE** (`document-panel.ts`, `app.scss`): the document panel's bar has the title **Document** on the left, like Views and Gallery; the save status (◇ ■ Saved) moved to the right, next to the fold button. The panel is 260 px wide by default (it was 240; at least 260 when resized) so both sides of the bar have room.

## 2026-11-05 - Every panel folds from the right of its bar; none leaves the screen (0.12.30)

### Added
- **FE** (`panel-fold.ts`, `keep-inside.ts`, `drag-scroll.ts` untouched): the collapse / expand button is one shared component, the last thing on the right of the top bar of the document panel, the Views panel, the Gallery and the **Rendering…** panel (which can now be folded to its bar; the percentage stays in sight; remembered). The bar of each panel is three parts: title and counts on the left, the grip in the middle, buttons and the fold button on the right (`.bar-start`, `.bar-end` in `src/styles.scss`), so the grip never sits behind a button; the Views panel is 250 px wide by default (at least 245) and the Gallery 300 (at least 285) to make room for that.
- **FE**: no panel can be dragged out of the view any more: the Views panel and the Gallery stay completely inside while they are dragged (they could be pushed down to a 28 px strip), come back inside when the view gets smaller or the file panel opens (`watchInside`), and the Rendering… panel moves back in when the window gets smaller or when it appears. The document panel already did this.

### Fixed
- **FE**: the shared panel class of 0.12.29 was called `panel`, which the file panel's `aside.panel` already used: its styles put the Views panel (and the document panel) out of position, below the window. It is called `float-panel` now.

## 2026-11-05 - One look for all panels (0.12.29)

### Changed
- **FE** (`src/styles.scss`, `drag-handle.ts`, the four panels): the floating panels share their styling: the global classes **`float-panel`** (the box: colour, border, radius, text size) and **`panel-bar`** (the top bar) with an `<app-drag-handle />` in it. A new panel only needs those three. The **whole top bar** lights up on hover (the document panel only had its middle part) with the same hover text everywhere, and the grip dots sit in the **middle** of every bar. The **Rendering…** panel now has a top bar of its own with the step ("Rendering…", "Loading the scene…") in it; it is moved by that bar (double-click puts it back), no longer by its body. The document panel's bar is a drag bar except where it holds buttons.

## 2026-11-05 - Views panel: change the size like the document panel (0.12.28)

### Added
- **FE** (`views-panel.ts`): the Views panel can be resized like the document panel: drag its left or right edge, its bottom edge or either bottom corner (the corner shows a small mark); the list of views scrolls inside when the panel is lower than its views. Size and place are remembered in this browser; double-click the title bar for the default size. Minimum 180 × 110 px.

## 2026-11-05 - A drag handle in the bar of every movable panel (0.12.27)

### Added
- **FE** (`drag-handle.ts`, `views-panel.ts`, `images-panel.ts`, `document-panel.ts`, `app.html`): the panels that can be moved show six grip dots (⠿) in their top bar: at the left of the Views and Gallery bars, in the middle of the free part of the document panel's bar (it had a faint line), and at the top of the Rendering… panel. The bar lights up and the dots get brighter while the pointer is over it (cursor: grab).

## 2026-11-05 - The quick draft in the render progress panel (0.12.26)

### Added
- **FE** (`app.html`, `app.scss`): the **Rendering…** panel shows the quick draft of the render that runs (the picture, or the draft video of a turntable: the one the Gallery's pending card shows) as a small thumbnail at its left, as soon as the API has made it.

## 2026-11-05 - The render progress panel can be moved (0.12.25)

### Added
- **FE** (`app.ts`, `app.html`, `app.scss`): the **Rendering…** panel can be dragged anywhere (by its body, not its buttons), stays inside the window, and double-click puts it back. The place is remembered in this browser (`rasterfaster.renderProgressSpot`).

## 2026-11-05 - Views: click the marked view again to deselect it (0.12.24)

### Added
- **FE** (`views-panel.ts`, `document.store.ts`): a second click on the view the camera is on clears its mark (`clearViewMark`): the blue mark goes, and so does the amber "changed" mark of a view the camera came from. It stays clear, also when the camera comes back to that pose, until a view is chosen, saved or replaced again. The hover text says "again: deselect". A store test covers it.

## 2026-11-05 - The T key for the Trash is gone (0.12.23)

### Removed
- **FE** (`app.ts`, `app.html`, `README.md`): the **T** key that opened and closed the Trash, and the T on the Trash button. The Trash opens from its button; **C** still opens the catalog.

## 2026-11-05 - Catalog: more line spacing in a long part title (0.12.22)

### Changed
- **FE** (`catalog-dialog.ts`): the title on a part's page has a line height of 28 px (20 px text), so a long name that wraps onto two lines is no longer cramped.

## 2026-11-05 - Catalog menu: Open page and Show together are off on the page itself (0.12.21)

### Changed
- **FE** (`catalog-dialog.ts`): in the context menu of a part, **Open page** and **Show together** are disabled (hints: "you are on this page", "use TOGETHER on this page") for the part whose page is open: the page has its own TOGETHER button.

## 2026-11-05 - Dragging in a long list scrolls it (0.12.19)

### Fixed
- **FE** (`drag-scroll.ts`, `document-panel.ts`, `views-panel.ts`): dragging a part (or a view) to the top or bottom edge of its list now scrolls the list (faster the closer the pointer is to the edge, or beyond it), so the first and the last place can be reached in a long list. The places are measured inside the list's content, so they stay right while it scrolls.

## 2026-11-05 - Folded groups are kept with the document (0.12.18)

### Changed
- **FE**, **BE** (`document.store.ts`, `backend/main.py`): folding or unfolding a group in the part list is saved with the document (`collapsed` on the group), quietly like the camera: no undo step, no new version, and undoing an edit does not unfold a group. It was only remembered until the page was reloaded. Store and backend tests cover it.

## 2026-11-05 - The part list can be reordered by dragging (0.12.17)

### Added
- **FE** (`document-panel.ts`, `document.store.ts`): the parts list of the document panel has the same drag as the Views: a **⋮⋮ grip** on every part and group row (on hover); the dragged row lifts and is dimmed, a dashed gap of its height shows where it lands, Esc cancels. A **group** is dragged by its header and moves with all its parts as one block (its parts are hidden while it is dragged); a **part of a group** moves inside its group only, so a drag never changes who is in which group (ungroup first to move it out). `moveItems` / `reorderItems` make it one undo step ("Reorder parts"); two store tests cover them. The order of the list is the order of the BOM and the exports.

## 2026-11-05 - Views panel: drag a view to another place (0.12.16)

### Added
- **FE** (`views-panel.ts`, `document.store.ts`): a view can be dragged by its **⋮⋮ grip** (shown on hover): the row lifts and is dimmed, a dashed gap of the row's own height shows where it will land (the other rows make room), the numbers follow when it is dropped, Esc cancels. The keys 1 – 9 follow the order. `moveSavedView` makes it one undo step ("Reorder views"); a store test covers it.

## 2026-11-05 - Views panel: Design or Render view (0.12.15)

### Added
- **FE** (`views-panel.ts`): every saved view shows its mode before its name: a small blue-grey cube for a Design view, a warm camera for a Render view (views saved before the mode was kept show nothing). The hover text of the row starts with `Design view` or `Render view`. The same icon is in the view list of the Render dialog (`view-mode-icon.ts`, shared by both). In the Render dialog the Design views are dimmed, and picking one moves only the camera (`goToSavedView(id, cameraOnly)`): the app is no longer switched to Design mode behind the dialog, nor its display mode, light and ground changed.

## 2026-11-05 - ID codes without a digit: IDstrz (0.12.14)

### Fixed
- **FE** (`catalog.logic.ts`): `RF16_STROZZI v4 P1 IDstrz` and `RF16_STROZZI_BOTTOM 12deg v1 IDstrz` were not taken as one set, because a code needed a digit. A capital `ID` straight followed by three or more lower-case letters is a code too (`IDstrz`); words such as `IDLER` (6 files in the library) and `Idle` are still not.

## 2026-11-05 - Context menu on the thumbnails; + ADD N for parts that belong together (0.12.13)

### Added
- **FE** (`catalog-menu.ts`, `catalog-dialog.ts`): a **context menu** on the catalog's cards, and on the tiles and rows of a part's page (right-click), in the style of the app's object menu (font, icons, grey hints, separators, flyouts, Esc closes only the menu). Rows: Open page, Add to Document, **Add N Parts Together** (for parts that belong together), Find in browser, Reveal in Finder, **Copy ▸** (path, relative path, file name), **Alternatives ▸** (ALT I, II ...), Show together, Check this part, and with Manage on Rename…, Duplicate, Move to…, Move to Trash. On a ticked card the menu acts on all ticked parts (Add, Find in browser, Copy, Move, Trash).
- **FE**: the **+ ADD** button that shows on a card on hover reads **+ ADD N** for a part that belongs together with others, and adds all N of them to the document.

## 2026-11-05 - Reload: read the library from disk again (0.12.12)

### Added
- **FE** (`app.ts`, `app.html`, `catalog-dialog.ts`): a **⟳ Reload** button next to Catalog and Trash re-reads the library from disk (every open folder of the file list, the search, the missing-file check and the Trash count) and says so in a toast; the catalog has **⟳ RELOAD** in its header that re-reads its parts (drawings that are still current are kept) and the file list behind it. For files changed outside the app, instead of a browser reload.

## 2026-11-05 - Parts with the same ID code belong together (0.12.11)

### Added
- **FE** (`catalog.logic.ts`, `catalog.logic.spec.ts`, `catalog-dialog.ts`): a third filename convention for TOGETHER: parts of one folder that carry the same ID code are companions, whatever the rest of their names say (`RF3.1 SPEAKER ENCLOSURE ID3 P3`, `RF3.1 INTERCOM GRILL MOUNT ID3 P2`, `RF3.1 8w MOUNT with SCREWS ID3 P1`). `idKey` reads `ID3`, `id1`, `iD1`, `ID_Qwx6`, `IdQ45wd`: `ID`, an optional `_` or `-`, then letters and digits with at least one digit, as a separate word (so `IDLER` and `ID-CARD` are not codes); the case does not matter. They get the TOGETHER view, the `N PARTS` badge, ADD TO DOCUMENT (N) and Move to Trash for the group; the legend uses their part numbers (P1, P2, P3).

## 2026-11-05 - Object menu: Reveal in Finder and Open in catalog (0.12.10)

### Added
- **FE** (`object-menu.ts`, `document.store.ts`, `app.ts`): the right-click menu of a part in the 3D view has **Reveal in Finder** and **Open in catalog** below Find in browser (for one part of the library; not for several parts or the geometry of an imported 3MF).

## 2026-11-05 - Paste puts the copies where the originals are (0.12.9)

### Changed
- **FE** (`document.store.ts`, `document.store.spec.ts`): ⌘V (and Paste in the object menu) places the copied parts exactly at the position of the originals, as Fusion 360 does, instead of at the view centre snapped to the grid. The new parts are selected, so they can be moved right away; the paste is one undo step as before; after Cut it puts the parts back where they were.

## 2026-11-05 - Key T opens the Trash (0.12.8)

### Added
- **FE** (`app.ts`, `app.html`): press **T** to open the Trash (under the same conditions as **C** for the catalog: not while typing, with a dialog open, or with a modifier key held); the Trash button shows the key. **T** again closes the Trash.

## 2026-11-05 - A toast after ADD TO DOCUMENT, FIND IN BROWSER for parts shown together, FIND remembered (0.12.7)

### Added
- **FE** (`catalog-dialog.ts`): the **FIND** text of the catalog is kept in local storage (`rasterfaster.catalogFind`): opening the catalog again, or reloading the page, brings back the same search.
- **FE** (`catalog-dialog.ts`, `app.ts`, `app.html`): in TOGETHER mode **FIND IN BROWSER (N)** closes the catalog and selects the open part and all its companions in the file list (the single-part behaviour is unchanged).
- **FE** (`app.ts`, `app.html`, `app.scss`): adding parts from the catalog shows a toast over the dialog: `Added to the document: <name>` (or `Added N parts ...` with their names) once they are in, green and gone after 3 s; if the add fails, `Could not add ...` with the reason, red, for 6 s (the old error line sits behind the dialog).

## 2026-11-05 - ADD TO DOCUMENT adds all the parts shown together (0.12.5)

### Changed
- **FE** (`catalog-dialog.ts`, `app.html`): on a part's page in TOGETHER mode **ADD TO DOCUMENT (N)** adds all N parts of the scene to the document in one step (`addMany`, as the file list's multi-add); in the other modes, and for a part without companions, it adds the open part as before. The button names the number of parts.

## 2026-11-05 - Key C opens the catalog (0.12.4)

### Added
- **FE** (`app.ts`, `app.html`, `app.scss`): press **C** to open the parts catalog (not while typing in a field, with a dialog open, or with ⌘ / ⌃ / ⌥ / ⇧ held); the Catalog button shows the key.

## 2026-11-05 - Catalog: alternatives ALT I, ALT II ... can be toggled (0.12.3)

### Added
- **FE** (`catalog.logic.ts`, `catalog-dialog.ts`): the filename convention for alternatives. `ALT I`, `ALT II` ... (also `ALTI`, `ALT_II`, `alt-III`, any case; a roman numeral) marks an alternative of the base model, which is the same name without ALT; a slot has the base or one alternative (`altLevel`, `altKey`, `altLabel`, `alternativesOf`). A part's page shows an **ALTERNATIVES** row in the data panel (BASE, ALT I, ALT II ...) and the same buttons next to DRAWING / 3D / TOGETHER over the picture; click one to switch to it (the picture mode stays).

### Changed
- **FE**: alternatives are not companions of each other. The parts that belong together (TOGETHER, the `N PARTS` badge) now ignore the ALT mark and count a part with alternatives once: its companion is shown with the same ALT as the open part, else its base, else its first alternative. `3.43 USB-C FEMALE BACK ALT I` goes with `3.43 USB-C FEMALE FRONT`.

## 2026-11-05 - ESLint for the frontend (0.12.2)

### Added
- **Tool** (`frontend/3d-tool/eslint.config.js`, `package.json`): angular-eslint (TypeScript, Angular and template accessibility rules). `npm run lint` runs it, `npm run check` runs the boundary check and the lint. Result: 0 errors; 35 warnings left on purpose: 28 clickable elements without keyboard support (`click-events-have-key-events`, `interactive-supports-focus`, `mouse-events-have-key-events`) and 6 outputs named like DOM events (`no-output-native`), to be fixed one by one. `a && b()` and `a ? b() : c()` statements are allowed.

### Fixed
- **FE**: small lint findings: `prefer-const` (`document-panel.ts`), an `interface` for `ScreenRect`, `cause` kept on the import errors (`document.store.ts`), a useless escape (`name-similarity.ts`), a `for-of` in `zip.ts`, a comma expression in `svg-view.ts`.

## 2026-11-05 - Same shape also finds a part turned by quarter turns (0.12.1)

### Fixed
- **BE** (`backend/rf_library/duplicates.py`): the shape check missed a part exported lying down and again standing up (e.g. `3.26 - GBJ - 4w DC 1x CENTERED` and its twin in the DC jack mount). A shape now matches under any of the 24 quarter turns, using the box, volume, surface and centre of mass plus second and third moments (weight spread and lopsidedness), so a LEFT part is still not matched with its RIGHT mirror image. Symmetric parts do match their mirror. Cached measures are renamed `moments` (old ones are recomputed once). Per-part checks look at the closest sizes first, up to 4000 files / 500 MB.
- **FE** (`catalog-dialog.ts`): the tooltip of the shape check says so. Version 0.12.1.

## 2026-11-05 - The parts catalog, and the library as a package of its own (0.12.0)

The release of everything between 0.11.32 and 0.11.83 (the entries below tell each step). In short:

### Added
- **FE**, **BE**: **The Catalog** (button next to the Trash): a near full-screen dialog with a numbered card for every STL of the library, a line drawing on every card (drawn in the browser, kept in `RASTERFASTER_APP/.catalog-cache`), folder chips, Find (the file list's syntax), sort, and a scroll that handles thousands of parts. `GET /api/catalog` and the thumbnail cache are its API.
- **FE**: **A page for every part** (click a card, `#part=` link): the drawing, or the part in 3D (the Quick Look preview, embedded), the facts (size, volume, file size, documents that use it, path), the files and folders around it as a list or a strip with a breadcrumb trail (subfolders included), ← → through the folder, a resizable facts column, and **Add to document**, **Find in browser**, **Reveal in Finder**.
- **FE**: **Management** (the **Manage** switch in the panel header and the catalog, on by default; off makes the library read-only): tick boxes, Move to Trash with Undo (the same Trash as the file list; a dry run names the documents that use the files; Enter says yes, Backspace asks), Rename, Duplicate, Move (with new folders), and the same for a whole folder.
- **FE**, **BE**: **Clean-up tools you start yourself**: the **_OLD** and **UNUSED** filters, **Check for doubles** (exactly the same files) and **Check for same shape** (a part exported again, triangulated differently or moved in an assembly: the box, volume, surface and centre of mass agree), each with a list of groups and Open / Rename / Move / Trash on every copy; **Check this part** on a part's page; nothing is marked or decided for you.
- **FE**: **Parts that belong together**: a filename convention (LEFT / RIGHT, TOP / BOTTOM, FRONT / BACK, UPPER / LOWER pairs, and numbered parts P1, P2, P3 of one set) shows them in one 3D scene, each in its own colour, at the places their STL files give them, with an `N PARTS` badge on their thumbnails and Move to Trash for the whole group.
- **FE**, **BE**: **FIND IN FUSION** on a part's page: in which of your `.f3d` files (the local Fusion folder, `RF_FUSION`, and Fusion's cache; each hit labelled LOCAL or CACHE) the part is a component, with where it sits and Reveal; `GET /api/fusion/*`, built on `scripts/f3dsearch.py`.

### Changed
- **FE**, **BE**: **The library is its own unit**: the API is the package `backend/rf_library` (router, `ops.py`, `searchterms.py`), the UI is `frontend/3d-tool/src/library`, imported as `@rasterfaster/library` (a barrel, `RF_LIBRARY_CONFIG`, a plug-in point for finders), with `npm run check:boundaries` keeping the app's dependency on it one way. Ready to be published separately; the file list follows the Manage switch.
- **FE**: the hidden-line drawing code (`svg-view.ts`) lives in the library; the contour lines of curved parts are no longer dashed.

## 2026-11-05 - Catalog: Backspace on a part's page asks to move it to the Trash (0.11.83)

### Added
- **FE** (`catalog-dialog.ts`): on a part's page **Backspace** (or Delete) opens the question before a Move to Trash for the open part, as the button does (with TOGETHER shown, for the whole group); Enter says yes, Esc no. It does nothing while a name is being typed or another question is open, and only with Manage on. The key no longer reaches the app behind the catalog while it is open (Delete there removes a part from the open document).

## 2026-11-05 - Catalog: an N PARTS badge on the thumbnails of parts that belong together (0.11.82)

### Added
- **FE** (`catalog.logic.ts`, `catalog-dialog.ts`): the thumbnails of parts that belong together (LEFT / RIGHT, TOP / BOTTOM ... pairs, and numbered P1, P2, P3 sets) have a badge in the upper right corner of the picture saying how many parts the set has (`3 PARTS`), on the cards of the catalog and on the tiles of the strip on a part's page; the tooltip says why and how to see them together.

## 2026-11-05 - Catalog: numbered parts P1, P2, P3 belong together (0.11.81)

### Added
- **FE** (`catalog.logic.ts`, `preview/quick-look.ts`, `catalog-dialog.ts`, README): a second filename convention for parts that belong together: numbered parts **P1, P2, P3 ...** of one set. Names in one folder that are the same once the part number and the position words (LEFT, TOP ...) are taken out, wherever they sit and whatever the separators or double spaces (`3.21 P1 USBA BOTTOM ALT III EIGHT`, `3.21 USBA TOP_P2_ALT III  EIGHT`, `3.21 P3 USBA FRONT ALT III EIGHT`), are one set and can be viewed TOGETHER like the LEFT / RIGHT pairs. A part number is `P` and digits between separators (`Screw-Terminal-P5.08` is a pitch and does not count). The legend names the parts by number and position (`P1 BOTTOM`, `P2 TOP`, `P3 FRONT`), and the colours follow the part numbers, so each part keeps its colour whichever of them is open.

## 2026-11-05 - Catalog: the doubles results under DOUBLES (0.11.80)

### Changed
- **FE** (`catalog-dialog.ts`): on a part's page the `IDENTICAL` and `SAME SHAPE` rows now sit directly under the `DOUBLES` row that made them, above `TOGETHER` and `FUSION` (they were below the Fusion row).

## 2026-11-05 - Catalog: Move to Trash takes the TOGETHER parts too (0.11.79)

### Changed
- **FE** (`catalog-dialog.ts`): while a part is viewed TOGETHER, the trash button of its page reads **MOVE ALL n TOGETHER TO TRASH** and moves the part and all the parts it belongs with in one batch (one Put Back brings them back); **ONLY THIS ONE TO TRASH** is there for the open part alone. The question before it lists the files (up to eight), says why they belong together, and names the documents that use any of them. In the plain and the 3D view the button is the same as before.

## 2026-11-05 - Catalog: the parts of the TOGETHER view marked in the strip and the list (0.11.78)

### Added
- **FE** (`catalog-dialog.ts`): while a part is viewed TOGETHER with its companions, their thumbnails in the strip and their rows in the list are marked in the colour the part has in the 3D view (a coloured bar and frame on a tile, a coloured bar and tint on a row; the open one keeps its blue frame and gets the bar too), so the legend and the folder panel match.

## 2026-11-05 - Catalog: parts that belong together (0.11.77)

### Added
- **FE** (`catalog.logic.ts`, `preview/together.ts`, `preview/quick-look.ts`, `catalog-dialog.ts`): a **filename convention** for parts that belong together: names in the same folder that are the same except for one of the word pairs **LEFT / RIGHT**, **TOP / BOTTOM**, **FRONT / BACK** or **UPPER / LOWER** (whole words, any case: `3.43 USB-C FEMALE FRONT` and `3.43 USB-C FEMALE BACK`, `CORNER LEFT 3h` and `CORNER RIGHT 3h`; with two pairs in a name the four of `TOP LEFT`, `TOP RIGHT`, `BOTTOM LEFT`, `BOTTOM RIGHT`). They stay separate parts. On the page of one of them the picture has a **TOGETHER n** button (and the facts a `TOGETHER` row with **View together** and links to the others): the 3D view then shows all of them in one scene, each in a colour of its own with a legend (`FRONT`, `BACK`, the open one in bold), at the places their own STL files give them (the origins are respected, as when parts are added to a document in the app; the scene as a whole is centred), with the same orbit, zoom and view modes. Parts over 100 MB are left out. The word pairs are one list, `pairWords` in `catalog.logic.ts`.

## 2026-11-05 - Catalog: a 3D preview on a part's page (0.11.75, 0.11.76)

### Added
- **FE** (`src/library/preview/quick-look.ts`, `catalog-dialog.ts`): a **DRAWING | 3D** switch on the picture of a part's page (remembered, `rasterfaster.catalogFigView`). **3D** shows the part in the preview of the file list's Quick Look (isometric to start with; drag to orbit, scroll to zoom; Solid, Outline, Wireframe and the hidden-line modes), filling the picture; it follows ← → and the thumbnails, and takes the width of the resize bar. Parts over 100 MB are not previewed. Quick Look has an `embedded` mode for this (no frame, header or resize corner); the line drawing is not made while 3D is shown. (0.11.76: the mode buttons sit under the switch, not over it, and the size is not repeated over the caption.)

## 2026-11-05 - FIND IN FUSION: a label for the cache and for your own files (0.11.74)

### Added
- **FE** (`part-finder.ts`, `fusion-finder.ts`, `catalog-dialog.ts`), **BE** (`fusionfind.py`): every hit has a label by its name: a blue **☁ CACHE** (the copy of a cloud design that Fusion keeps on this Mac) or a green **▤ LOCAL** (one of your own .f3d files in the local Fusion folder), with a tooltip saying what that means; the summary says how many of each (`7 Fusion designs: 4 local, 3 in the cache`), and within the exact names your own files are listed before the cache.

## 2026-11-05 - Catalog: the resize bar runs the whole length of the facts (0.11.73)

### Fixed
- **FE** (`catalog-dialog.ts`): on a part's page the resize bar was only as tall as the window, so it stopped where a long facts column (a Fusion result, many doubles) went on below; the three columns now sit in one box that is as tall as the longest of them, and the drawing column stays no taller than the window.

## 2026-11-05 - Catalog: the subfolders in the breadcrumb (0.11.72)

### Added
- **FE** (`catalog-dialog.ts`): the breadcrumb trail on a part's page also shows the subfolders of the folder shown, as blue `▸ name` chips right after the highlighted crumb (the folder the trail goes on into is already a crumb; up to eight, then `+N`; the rest are in the list or strip below). A click goes into that folder.

## 2026-11-05 - Catalog: FIND IN FUSION (0.11.71)

### Added
- **BE** (`backend/fusionfind.py`, `main.py`, `requirements.txt`, `rasterfaster.spec`, `tests/test_fusionfind.py`): the search of `scripts/f3dsearch.py` as an API. `GET /api/fusion/find?path=` says in which Fusion designs the part is a component or body: the name an STL exported from Fusion carries (`<design>_RF11 - work v199_<component>`) is turned into what to look for (the deepest component first, `(1)` and `copy` left off) and searched in the index (the newest version of each design with a match; where in the design it sits when the hierarchy file exists; exact names first). `GET /api/fusion/status` (the folder, designs indexed, files new or changed since), `POST /api/fusion/index` (reads the new and changed files in the background: the Fusion cache, the folders given to `f3dsearch.py index` and the Fusion folder, `RF_FUSION`, default `~/Documents/FUSION360`) and `POST /api/fusion/reveal`. `zstandard` is now in `requirements.txt` and the packaged app.
- **FE** (`src/library/core/part-finder.ts`, `src/app/fusion-finder.ts`, `app.config.ts`, `catalog-dialog.ts`): a **FIND IN FUSION** button on a part's page (the library offers a plug-in point, `RF_PART_FINDERS`; the app provides the Fusion one). It searches at once with the index as it is and lists the design files that have the part: the file, its folder, the names that matched with where they sit in the design, `EXACT NAME` for a component of exactly that name, **Reveal** in the Finder. When Fusion files are new or changed since the last index it says so, with a button to read them (with progress) and search again; with an empty index it reads them first.

## 2026-11-05 - Same shape: other triangulations and other file sizes (0.11.69, 0.11.70)

### Fixed
- **BE** (0.11.70): **Check this part** also compares with every file that a library-wide same-shape check has measured, whatever its file size, so a part with twice the triangles is found once that check has run.
- **BE** (`backend/rf_library/duplicates.py`, `tests/test_api.py`): two parts that were exported with a different triangulation (8,688 and 8,810 triangles, 424 and 430 KB: `work-SWITCHING POWER SUPPLY`) were not found by the same-shape check, which only compared files of the same size and counted triangles. The shape is now measured with what does not depend on the triangulation: the box (0.05 mm), the volume (0.1 %), the surface area (0.15 %) and the centre of mass (0.05 mm). The library-wide check measures every file up to 60 MB whatever its size (15 s for 6,400 files the first time, 0.2 s after: the measurements are remembered, now under `measures` in `shape-hashes.json`, so the earlier ones are made again); **Check this part** measures the files whose size is within 30 % of the part's (about a second). The exact check still compares files of the same size by their content.
- **FE** (`catalog-dialog.ts`): the copies of a same-shape group have different sizes, so the heading no longer says `EACH` for them and every row shows its own file size.

## 2026-11-05 - Catalog: the arrow keys follow the folder panel's order (0.11.68)

### Fixed
- **FE** (`catalog-dialog.ts`): on a part's page ← and → (and the previous / next buttons at the bottom) went through the catalog's overall list, sorted across all folders and by the chosen sort, so in a folder they jumped around and did not follow the thumbnails or the list. They now walk through the files of the part's own folder in the order the folder panel shows (by name), stop at the first and the last, and show the catalog number of the neighbour in the buttons.

## 2026-11-05 - Catalog: after a Move to Trash the page goes to the next thumbnail (0.11.67)

### Changed
- **FE** (`catalog-dialog.ts`): when the open part is moved to the Trash from its page, the page moves on to the next thumbnail (or row) of the folder panel, else the one before it, else the next part of the whole list (it always took the next of the whole list, which is often in another folder).

## 2026-11-05 - Catalog: Check this part on a part's page (0.11.66)

### Added
- **BE** (`backend/rf_library/duplicates.py`, `router.py`, `tests/test_api.py`): `GET /api/catalog/matches?path=` tells what in the library is the same as one part: `identical` (exactly its content) and `sameShape` (its shape: a re-export, or the same part at another place). Only the files of the same size are read, so it is quick and needs no scan of the library; what is read is remembered in the same caches as the checks.
- **FE** (`catalog-dialog.ts`, `library.service.ts`): a **DOUBLES** row on a part's page with a **Check this part** button (and **Check again**); it says `NONE FOUND` or how many identical and same-shape files there are, and they appear in the `IDENTICAL` and `SAME SHAPE` rows below (together with what the two library-wide checks have found), each with its link and **Keep this, trash the others**. The result follows renames, moves and trashes.

## 2026-11-05 - Catalog: Enter confirms a Move to Trash (0.11.65)

### Changed
- **FE** (`catalog-dialog.ts`): in the question before a Move to Trash, **Enter** says yes (the button reads `MOVE TO TRASH [ENTER]`; Esc still cancels).

## 2026-11-05 - Catalog: Check for same shape (0.11.64)

### Added
- **BE** (`backend/rf_library/duplicates.py`, `router.py`, `tests/test_api.py`): a second check, `mode=shape` on `POST /api/catalog/duplicates/scan` and `GET /api/catalog/duplicates`: files with the same shape, which the exact check cannot see: a part exported again (another header, another order of the triangles, ASCII or binary) or the same part at another place of an assembly. Each file is measured (number of triangles, the size of its box, volume, surface area, where its centre lies in the box: nothing that depends on position or order) and files of the same size whose measurements agree (0.01 mm, 0.01 %) are grouped. Files over 60 MB are left out; measurements are remembered in `.catalog-cache/shape-hashes.json`.
- **FE** (`catalog-dialog.ts`, `library.service.ts`): **Check for same shape** next to Check for doubles, with its own **SAME SHAPE** chip and group list (the same per-copy Open, Rename…, Move…, Move to Trash; nothing preselected). On a part's page a **SAME SHAPE** row lists such files, and **Keep this, trash the others (same shape)** is there when you choose it. A part moved 80 mm sideways in an assembly layout (the numbered `CORNER LEFT 3h (1)` copies of `11.25.RENOO_TIMER`) is the typical find.

## 2026-11-05 - Catalog: the open part stays in view in the strip (0.11.63)

### Fixed
- **FE** (`src/library/catalog/catalog-dialog.ts`): in the strip of a part's page, clicking a tile made the strip jump back to its start, so the part you had just opened scrolled out of view. The strip now stays where it is when the part is already in view, scrolls it into view (with one tile of context before it) when it is not (previous / next, a click in the list of doubles), and starts at the beginning in another folder. The open tile is highlighted (blue frame, `OPEN` before its size); the list keeps the open row in view too.

## 2026-11-05 - Catalog: a breadcrumb trail on a part's page (0.11.62)

### Added
- **FE** (`src/library/catalog/catalog-dialog.ts`, `catalog.logic.ts`): the folder panel of a part's page has a breadcrumb trail (`LIBRARY › MOUNTS › 1 RELAIS MODULE`) instead of the plain folder name. Click a crumb to show that folder (its folders and files, as a list or a strip) without leaving the page; the folder shown is highlighted, and the crumbs below it stay (dimmed) so you can go back down. Click a folder in the panel to go below; going into another branch replaces the trail. A click on a file opens its page, and the trail starts again from that file's folder. The panel lists the files of the folder shown including the open part (marked) and the folders in it with their number of parts.

## 2026-11-05 - Catalog: a doubles tool, old and unused filters, folder actions (0.11.60, 0.11.61)

### Added
- **BE** (`backend/rf_library/duplicates.py`, `router.py`, `ops.py`, `tests/test_api.py`): `POST /api/catalog/duplicates/scan` looks for identical files in the background (the same size first, then a SHA-1 of the content; hashes are remembered by path, size and modified time in `.catalog-cache/hashes.json`, so the next check only reads what changed; empty files are left out) and `GET /api/catalog/duplicates` gives the state and the groups. `GET /api/catalog/used` lists the library paths that documents (and their versions) use.
- **FE** (`src/library/catalog/catalog-dialog.ts`, `catalog.logic.ts`, `library.service.ts`): a **CLEAN UP** row in the catalog. **_OLD** and **UNUSED** are filters (old-looking names such as `_old`, `backup`, `copy`, `(1)`; parts no document or version uses). **CHECK FOR DOUBLES** is a button you press: it runs the check, shows its progress, and then the **DOUBLES** chip shows the groups of identical files as a list. Every copy has its folder, date and size and its own **Open**, **Rename…**, **Move…** and **Move to Trash**; nothing is marked, preferred or decided for you. **Check again** whenever you like; the result follows your renames, moves and trashes without a new check (and says OUT OF DATE after a Duplicate). Find, folder and the filters narrow the groups. On a part's page an **IDENTICAL** row lists the files that are the same, and **Keep this, trash the others** is there when you choose it.
- **FE**: **folder actions**. With Manage on and a folder chosen in the FOLDER chips, **Rename…**, **Move…** and **Move to Trash** act on that folder (the usual question first, which names the documents); a part's page has the same for its own folder under `THIS FOLDER`. Moving a folder into itself is not offered, and the page, the group list and the folder filter follow the new path.

### Changed
- **FE** (0.11.61): the question before trashing a folder says `1 part` for a single part, not `1 parts`.
- **FE**: the question before a Move to Trash names the documents once (it listed a document's saved versions one by one).

## 2026-11-05 - Catalog: the facts column of a part's page can be resized (0.11.58, 0.11.59)

### Added
- **FE** (`src/library/catalog/catalog-dialog.ts`): on a part's page a bar between the drawing and the facts column can be dragged (double-click for the default 380 px; no keyboard keys: ← → browse the parts, 0.11.59); the width is remembered (`rasterfaster.catalogSpecWidth`). The column keeps at least 260 px and the drawing at least 320 px.

## 2026-11-05 - Parts archive is now Parts catalog (0.11.57)

### Changed
- **FE** (`catalog-dialog.ts`, `app.html`, `tree-panel.ts`), README, `docs/library-catalog-plan.md`: the dialog is called **PARTS CATALOG** (heading, accessible label, the tooltip of the Catalog button and the comments); the word "archive" is no longer used for it. Earlier entries of this changelog keep the name they had.

## 2026-11-05 - Catalog: the management buttons set apart (0.11.56)

### Changed
- **FE** (`catalog-dialog.ts`): on a part's page the management buttons (Rename…, Duplicate, Move…, Move to Trash) are in their own dashed amber box labelled `MANAGE · CHANGES THE LIBRARY`, with amber buttons (Move to Trash stays red), apart from the three plain buttons (Add to document, Find in browser, Reveal in Finder).

## 2026-11-05 - Catalog: rename, duplicate, move, new folder (0.11.55)

### Added
- **FE** (`src/library/catalog/catalog-dialog.ts`, `catalog.logic.ts`): with Manage on, a part's page has **Rename…** (the .stl is added when left out; documents that use the file follow), **Duplicate** (the copy opens) and **Move…**; the bar for ticked parts has **Move…**. Move opens a folder list with a box to filter it; typing a path that does not exist (`new/folder`) offers **Create … and move here** (Enter does it). All of it uses the existing library endpoints (backups, documents follow); the catalog and the file list read the library again afterwards, and a note says what happened (and how many parts in documents were updated). The drawing of a renamed or moved part is made again.

## 2026-11-05 - Catalog: selection and Move to Trash (0.11.54)

### Added
- **FE** (`src/library/catalog/catalog-dialog.ts`, `catalog.logic.ts`, `app.html`): with Manage on, the cards of the parts archive have a tick box (Shift ticks a range, ⌘-click on a card ticks it, ⌘A ticks everything shown); a bar at the bottom shows `N SELECTED` with **Select all shown**, **Clear** and **Move to Trash** (also ⌘⌫). A part's page has **Move to Trash** too. Before anything moves, a dry run asks which documents use the files and the confirmation names them; the same Trash as the file list is used (one batch, one Put Back), the catalog and the file list update, and the bottom bar offers **Undo**. The Manage switch is in the catalog's header as well; with Manage off the tick boxes and buttons are gone.

## 2026-11-05 - Manage switch for the library (0.11.53)

### Added
- **FE** (`src/library/core/manage.service.ts`, `manage-toggle.ts`, `library.config.ts`, `app.html`, `app.ts`): the **Manage** switch in the header of the file panel (on by default, remembered as `rasterfaster.manage`). It belongs to the library only: with Manage off the file list is read-only (no Rename, Duplicate, New Folder, Move to Trash or Delete, no drag-and-drop moves, no top-level New Folder button; the shortcuts ⌘⌫, ⌥⌘⌫, Enter and F2 do nothing); browsing, Add to Document, Reveal in Finder, Copy Path, the Trash dialog and Open in Catalog stay. Documents, the parts list and exports are not affected. A host can make the library read-only for good with `provideRfLibrary({ readOnly: true })`: the switch is then off and not shown.

## 2026-11-05 - Open in Catalog (0.11.51, 0.11.52)

### Added
- **FE** (`src/library/tree/tree-panel.ts`, `app.ts`, `app.html`): the context menu of a file in the file list has **Open in Catalog**: the parts archive opens on that file's page.

### Fixed
- **FE** (`thumbnail.service.ts`, `catalog-dialog.ts`; 0.11.52): a part's page showed `…` for SIZE and VOLUME until its thumbnail had been drawn; the big drawing measures the part too, and the page uses that.

## 2026-11-05 - Hidden-line drawings of curved parts (0.11.49, 0.11.50)

### Fixed
- **FE** (`src/library/preview/svg-view.ts`, `thumbnail.logic.ts`): the thumbnails and the large view of the parts archive (and the SVG view of a document) drew the contour lines of curved parts (cones, cylinders, bolts) as dashes and dots. The contour of a smooth surface lies at its middle depth, while the wall one pixel inside it is nearer to the camera by millimetres, so the line was judged hidden depending on the pixel it fell in. Contour lines are now tested against the farthest surface within one pixel around them. The drawing version is 6: cached drawings are redrawn.
- **FE** (`silhouette.ts`, `thumbnail.service.ts`; 0.11.50): the contour of a finely faceted cone or cylinder broke off where neighbouring facets bend less than 0.5° (such edges counted as flat triangulation). The thumbnails use 0.05° (`drawingFlatDegrees`); the 3D view keeps 0.5°. The drawing version is 7.

## 2026-11-04 - Parts archive: a strip of drawings for the folder's files (0.11.45 to 0.11.48)

### Added
- **FE** (`src/library/catalog/catalog-dialog.ts`): on a part's page, the other files of the folder can be shown as a **LIST** (as before) or a **STRIP** (switch in the heading, remembered as `rasterfaster.catalogFolderView`): a row of tiles with the drawing, name and size, scrolled sideways. The **‹** and **›** arrows at its ends move one page (as many whole tiles as fit) with a smooth scroll, like a row of films; an arrow shows only when there is more in that direction. The drawings of the tiles in view and the next page are made first.

### Fixed
- **FE** (`catalog-dialog.ts`; 0.11.48): the size line of a strip tile sits directly under its name, and the list and the strip of the folder's files have the same fixed height (260 px; the list scrolls inside it), so nothing jumps when you switch between them.
- **FE** (`catalog-dialog.ts`; 0.11.47): the tiles of the strip are 228 px high, not 248: the name has room for two lines (shortened with … after that) and the size line follows it, instead of three lines of empty space.
- **FE** (`catalog-dialog.ts`; 0.11.46): in the strip view the panel's own modifier class collided with the strip's class and laid the whole panel out as a row.

## 2026-11-04 - Parts archive: the files of the folder on a part's page (0.11.44)

### Added
- **FE** (`src/library/catalog/catalog-dialog.ts`, `catalog.logic.ts`): below the drawing, a part's page lists the other files in the same folder (not those in folders below it), by name with their file size; a click opens that file's page. The list ignores the catalog's filters, and a part opened that way that the filter has left out shows `—` for its number.

## 2026-11-04 - Parts archive: thumbnails on whole pixels (0.11.42, 0.11.43)

### Changed
- **FE** (`catalog-dialog.ts`, `thumbnail.logic.ts`): the cards of the catalog use whole, even pixel widths and fixed line heights, and the drawings have an even size in CSS pixels, so a drawing is centred on a whole pixel and its 1-pixel lines are not smeared over two rows (a half-pixel position made thin lines look jagged). The drawing version is 5 (0.11.43; 4 had briefly been used by a build with thicker lines that was taken back): cached drawings are redrawn.

## 2026-11-04 - Parts archive: a page for every part (0.11.39, 0.11.40)

### Added
- **FE** (`src/library/catalog/catalog-dialog.ts`, `thumbnail.service.ts`, `app.ts`, `app.html`): a click (or Enter) on a card opens the part's page inside the catalog: a large drawing (made on the spot, 560 px, not cached), the facts about the file (file, folder, size in mm, volume, file size, modified, how many documents use it, path) and **Add to document**, **Find in browser** (the catalog closes and the file list shows the file) and **Reveal in Finder**. **← / →** (and the buttons at the bottom) go to the previous and next part of the current list; Esc goes back to the list where you were. The address is `#part=<path>`, so a reload (or a copied link) comes back to the part. On a card, **+ ADD** (on hover) adds the part straight away.
- **FE** (`thumbnail.logic.ts`): parts over 100 MB are never drawn (the card says `TOO LARGE`); between 20 and 100 MB they still wait for **Draw anyway**.

### Fixed
- **FE** (`catalog-dialog.ts`; 0.11.40): the address `#part=…` was cleared on startup, before the catalog had loaded, so a reload did not come back to the part.

### Changed
- **FE**: a double-click on a card no longer adds the part (a click opens its page).

## 2026-11-04 - Parts archive: thumbnails, and it stays open on reload (0.11.34 to 0.11.38)

### Added
- **BE** (`backend/rf_library/router.py`, `tests/test_api.py`): the thumbnail cache. `PUT` and `GET /api/catalog/thumb?path=` store and serve one SVG drawing per part in the hidden folder `RASTERFASTER_APP/.catalog-cache/` (with a small .json beside it: the file's modified time, its width/depth/height and volume); `GET /api/catalog` says per part whether a current drawing exists (`drawn`, `dims`, `volume`; a changed file needs a new one). An SVG with scripts or event handlers is refused, and the served drawing carries a sandbox CSP.
- **FE** (`src/library/catalog/thumbnail.service.ts`, `thumbnail.logic.ts`): the cards of the parts archive show an isometric hidden-lines drawing (white lines on dark), drawn in the browser, one part at a time, only for the cards in view (the newest scroll position first), then kept in the cache for the next visit. A card shows `PENDING` until its drawing is ready; the card's size line shows the part's real size in mm (`80 × 60 × 4 mm`). Parts over 20 MB are not drawn by themselves: the card says `LARGE FILE` and has **Draw anyway**.

### Fixed
- **FE** (`thumbnail.service.ts`; 0.11.38): the drawing's frame is fitted to the part's box as the camera sees it, not to its bounding sphere, so flat parts fill the picture; the picture is 200 px wide.
- **FE** (`thumbnail.logic.ts`, `thumbnail.service.ts`, `catalog-dialog.ts`), **BE** (`router.py`; 0.11.37): the thumbnails had jagged lines because a 640-unit drawing was scaled down to the card. They are now made for the screen: a fixed size in CSS pixels (2 drawing units per pixel, lines exactly one pixel wide), shown unscaled. Drawings carry a version; those of the first look are drawn again.
- **FE** (`thumbnail.logic.ts`), **BE** (`router.py`; 0.11.36): the drawing of a very dense part (a 22 MB STL) was refused as too big. Coordinates are now rounded to one decimal and the limit is 6 MB.

### Changed
- **FE** (`src/library/preview/svg-view.ts`): moved from the app into the library (the drawing code is shared), exported from `@rasterfaster/library`.
- **FE** (`app.ts`, `app.html`; 0.11.35): the Catalog stays open when the page is reloaded (kept per browser tab in session storage).

## 2026-11-04 - Parts archive: a catalog of the whole library (0.11.33)

### Added
- **BE** (`backend/rf_library/router.py`, `tests/test_api.py`): `GET /api/catalog` lists every .stl of the library (name, path, top-level folder, modified, size) in natural path order.
- **FE** (`src/library/catalog/`, `app.html`, `app.ts`, `app.scss`): a **Catalog** button next to the Trash opens the **parts archive**, a near full-screen dialog with a numbered card per part (`NO.001`, folder code, name, size and date). Filter by folder (chips with counts), **Find** by name or folder (same syntax as the file list: "phrase", -exclude; `/` focuses it), sort by name, date or size (remembered, `rasterfaster.catalogSort`). Only the cards in view are drawn, so all ~6,500 parts scroll smoothly. Click selects, arrow keys move, double-click, Enter or **Add to document** adds the part. Pictures, the detail page and library management follow in later versions (`docs/library-catalog-plan.md`).

## 2026-11-04 - Library code separated from the app (0.11.32)

### Changed
- **BE** (`backend/rf_library/`: `router.py`, `ops.py`, `searchterms.py`; `main.py`, `rasterfaster.spec`): the library API (list, search, file, rename, move, duplicate, new folder, Trash, reveal) is its own package, mounted by `main.py` with the paths passed in; `library_ops.py` and `searchterms.py` moved into it. Same routes and behaviour.
- **FE** (`src/library/`, `tsconfig.json`, `scripts/check-boundaries.mjs`): the library files (library service, file tree, delete and Trash dialogs, Quick Look, renderer, silhouette, filter terms, Esc helper) moved to `src/library/` behind `public-api.ts`, imported as `@rasterfaster/library`; the API base comes from `RF_LIBRARY_CONFIG` (default `/api`). `npm run check:boundaries` keeps the dependency one way. No change in the app's behaviour.
- Plan for the parts catalog: `docs/library-catalog-plan.md`.

## 2026-11-04 - Fusion add-in: Save As Mesh command for a keyboard shortcut (0.11.31)

### Added
- **Fusion add-in**: a **Save As Mesh** command in the Add-Ins panel (own icon) that starts Fusion's built-in Save As Mesh (`FusionSaveAsSTLCommand`) for the selected body or component. Fusion's API cannot set keyboard shortcuts, so the shortcut (⇧⌥⌘S) is assigned once to this command in Fusion, the same way as for Save Local Copy.

## 2026-11-04 - Drafts for waiting renders, Quick draft render (0.11.31)

### Added
- **FE** (`render-dialog.ts`): a **Quick draft render** button (320 px, 4 samples: a second or two).
- **BE** (`main.py`), **FE** (`images-panel.ts`, `render.service.ts`): a render that is queued gets its draft picture (or draft video) at once, beside the render that runs, so the gallery has a thumbnail while it waits; the draft is a quick draft render (320 px, 4 samples, it was 480 px and 8). The queue tells the page which drafts are ready.

### Changed
- **FE** (`images-panel.ts`): the badge on a draft thumbnail reads **draft**.

## 2026-11-03 - Cancel a quick render, mirrors in X-Ray (0.11.30)

### Added
- **FE** (`render-dialog.ts`), **BE** (`main.py`): a **Cancel** button on the render overlay of the quick picture and the quick videos. It drops the request and `POST /api/quick-render/cancel?token=…` kills that render's Blender process, so a render with a heavy FX can be stopped, a setting changed and Quick render pressed again.

### Fixed
- **BE** (`blenderexport.py`): the X-Ray FX keeps parts with the mirror finish as mirrors (they reflect the glowing parts) instead of making every part see-through.

## 2026-11-03 - Views stay as saved while animations run (0.11.29)

### Changed
- **FE** (`stl-viewer.ts`, `document.store.ts`, `views-panel.ts`): a saved view is only ever changed by save or replace. The Views panel follows the live camera: moving the view by hand, or running an animation, marks the view as **changed**; stopping the animation keeps it marked and saves nothing into the preset. Clicking the name goes back to the saved view (it reads **Restore** on hover); the mark waits 1.2 s while the camera glides to a chosen view.

## 2026-11-03 - The Render dialog marks the active view (0.11.28)

### Changed
- **FE** (`render-dialog.ts`, `document.store.ts`, `views-panel.ts`): the **Views** column of the Render dialog marks the same view as the Views panel: blue for the view the camera is on, amber for the view it came from when it has moved on (the marks now come from the store, shared by both).

## 2026-11-03 - Views in the Render dialog, Full HD videos (0.11.27)

### Added
- **FE** (`render-dialog.ts`, `render.service.ts`, `document-panel.ts`): the **Render dialog** has a **Views** column at its left side: it lists the document's saved views; clicking one sends the 3D view there and renders a quick render from that camera.
- **FE** (`render.service.ts`): **1920 × 1080 (Full HD)** in the video size menu (the Draft quality stays at 960 px at most).

## 2026-11-03 - Two-row progress toast, video size in the badge (0.11.26)

### Changed
- **FE** (`app.html`, `app.scss`): the progress toast has two rows (what is rendering, and the percentage, time and time left), so nothing at the end of the line is cut off with an ellipsis any more.
- **FE** (`images-panel.ts`): the badge of a **video** in the Gallery shows a video icon and the name of its size (nHD, qHD, HD, FHD; the width in px for a quick draft video), as pictures do, instead of the word Video; the cards of running and waiting videos too.

## 2026-11-03 - A steady progress toast, "changed" saves (0.11.25)

### Changed
- **FE** (`app.html`, `app.scss`): the **progress toast** of a render no longer jumps: it has a fixed width, the numbers (frame, sample, percentage, time, time left) have room reserved, and a long name is cut off with an ellipsis, so the text and the Cancel button stay where they are while the values change.
- **FE** (`views-panel.ts`): the **changed** tag of the Views panel is a button: it turns into **save** on hover and saves the view as you see it now (the same as the replace button next to it).

## 2026-11-03 - Video progress, draft videos, own video size (0.11.24)

### Added
- **FE** + **BE** (`main.py`, `images-panel.ts`): a turntable video also gets a **preliminary draft** in the Gallery: a quick draft video (320 px, one turn in at most 5 s) made just before the real render starts and shown looping on the card, with the spinner and the time left (`GET /api/render-jobs/{id}/preview.mp4`).
- **FE** (`render-dialog.ts`, `render.service.ts`): the turntable video has its **own size** (480 × 270 up to 1280 × 720, default 960), apart from the size of a picture; videos no longer follow the picture size menu (and no 1920+ sizes).

### Fixed
- **BE** (`blenderexport.py`, `main.py`) + **FE**: the progress of a **video** stayed at about 1 % for the whole render: Blender 5 no longer prints the frame number (`Fra:12`) the progress was read from, so the render was taken to be on its first frame for ever. The frames are now counted from the sample counter (`ProgressReader`), the API says the frame, the sample and how long a frame takes (every new frame and every 2 seconds), and the toast and Gallery card show "frame 12 of 300, sample 31/48 (4.6 s a frame)", one decimal of the percentage and a time left measured from the real frame times.
- **FE** (`images-panel.ts`): Gallery thumbnails kept their 16:9 box and overlapped; they now show in full, in the shape of their picture, at least 150 px wide, and the grid scrolls.

## 2026-11-03 - FX styles respect Transparent (0.11.23)

### Fixed
- **BE** (`blenderexport.py`): the FX styles that put their own paper behind the picture (X-ray, Outline, Sketch, Blueprint, Isometric, Hidden lines, Watercolour) now leave the background transparent when **Transparent** is on, instead of always painting the paper.

## 2026-11-03 - Draft cards in the Gallery, zoom, Views "changed" mark (0.11.22)

### Added
- **FE** + **BE** (`images-panel.ts`, `main.py`): a render that runs or waits shows in the **Gallery** at once: a card with a small **preliminary draft** picture (made just before a full-size picture starts: 480 px, 8 samples, the same camera and settings; `GET /api/render-jobs/{id}/preview.png`), a spinner over it and "about 1:13 left"; a waiting render shows a spinner and "queued · 2". The card has the shape of the picture and turns into the finished picture when the render is done.
- **FE** (`images-panel.ts`): the Gallery's image viewer **zooms**: scroll or pinch (around the pointer, up to x16), drag to move, double-click for actual size and back, and a Fit / 100% / - / + bar.
- **FE** (`views-panel.ts`, `document.store.ts`): the Views panel keeps the view the camera came from marked when the camera has moved on from it: an amber bar, a dashed **changed** tag and an amber replace button, so you can see which view to update.

### Changed
- **FE** (`images-panel.ts`): Gallery thumbnails are at least 150 px wide and keep the shape of their picture; the grid scrolls vertically when they do not fit.

### Fixed
- **BE** (`blenderexport.py`): a render with a **transparent** background seen from below the ground came out empty (the studio floor, a shadow catcher, hid everything above it); the floor is left out when the camera is under the ground.

## 2026-11-03 - The render's floor at the height of the app's ground (0.11.21)

### Fixed
- **BE** (`blenderexport.py`): the studio floor of the Blender scene sat under the lowest part of the document, so with a part below z = 0 (a 4 mm mirror plate, for example) the other parts seemed to float. It now sits where the app puts its grid and ground, a hair below z = 0, so a render shows the parts at the same height as the view does.

## 2026-11-03 - Data in ~/Documents/RASTERFASTER_APP (0.11.20)

### Changed
- **BE** (`appconfig.py`) + **FE** (`document-panel.ts`): the documents, with their images, videos, versions and notes, are kept in `~/Documents/RASTERFASTER_APP` (from source and in the packaged app; `RF_DOCS` still overrides it). It used to be the repo's `documents/` folder (and `~/Library/Application Support/Rasterfaster/documents` in the packaged app). Existing data has to be moved there once; the document panel says where files are saved.

## 2026-11-03 - Smaller render sizes (0.11.19)

### Added
- **FE** (`render.service.ts`): four smaller sizes in the size menu of the Render dialog: 480 × 270, 640 × 360 (nHD), 960 × 540 (qHD) and 1280 × 720 (HD), for quick turntable videos and small pictures (the turntable follows the menu; Draft stays at 960 px at most).

## 2026-11-03 - Calmer PEI and softbox, no fish-eye perspective (0.11.18)

### Fixed
- **FE** (`stl-viewer.ts`): zooming out with the perspective camera no longer widens its lens into a fish-eye (an extreme perspective, parts near the camera huge): the camera moves back instead and the lens stays at its natural angle (as far out as the old zoom limit). Switching from a zoomed-in orthographic view to perspective no longer puts the camera right next to the parts.
- **BE** (`blenderexport.py`): black **PEI** and **satin** parts turned grey on a mirror under *Reflects: Softbox*. The PEI grain is now a duller, quieter powder coat (less glitter), and the Softbox panels are 0.3 times as bright: still a clear softbox in mirrors, metal and glass, without the grey sheen on glossy plastic.

### Added
- **FE** (`stl-viewer.ts`): the view cube's right-click menu (Shaded with light) has *Light: point at object*, *Light: point at the objects' centre* and *Light: shine from where I look*, to reach a light that is out of the picture.

## 2026-11-03 - Hidden lines, fog, watercolour and a smarter Thermal (0.11.17)

### Added
- **FE** + **BE** (`blenderexport.py`, `main.py`, `render.service.ts`): more **FX** styles. **Hidden lines**: the "Hidden lines removed" look of the design view as a render (faces in the background colour, only visible edges, in the colour of their part, edges beyond 25 degrees). **Depth fog**: the air in front of the nearest part is clear, then a mist thickens towards the farthest part and the background. **Low fog**: a layer of patchy mist on the ground, up to half the height of the parts. **Watercolour**, **Watercolour intense** (deep colours, bigger patches, more pigment contrast) and **Watercolour with ink** (the intense one with sparse black marker lines, thick and thin like a pen, laid over the smeared colour so they stay sharp).

### Changed
- **FE** + **BE**: **Thermal** is hottest at the part chosen in the Focus menu; with none chosen, at the part the lamp points at (or a point, or the middle of the scene); the whole part is at its hottest and the colour cools with 3D distance from it. The Focus menu is usable with Thermal even when depth of field is off.
- **FE** (`images-panel.ts`): the Gallery notes call the style **FX** (for example "FX Thermal").

## 2026-11-03 - More FX styles and a cut-away section (0.11.16)

### Added
- **FE** + **BE** (`render.service.ts`, `render-dialog.ts`, `blenderexport.py`, `main.py`): four more **FX** styles. **Wireframe** (light parts with the triangles of the mesh drawn on them), **Thermal** (false colours by distance from the camera, warm near, cold far), **Clay rough** (hand-modelled clay: lumps, thumb prints and grain, mottled grey) and **Clay rough colour** (the same, in the colours of the parts).
- **FE** + **BE**: **Cut-away**, a section view: a plane cuts through all the parts and one side is removed, the cut shows in orange (`fx=cutaway`, `cut=<axis>:<percent>:<side>`, for example `z:50:0`). With FX Cut-away the Render dialog's Lighting row has *Cut across X/Y/Z*, a *Cut at %* slider and *Other side*; saved with the document (`render.cut`) and shown in the Gallery notes.

## 2026-11-03 - FX styles and mirror reflections in the 3D view (0.11.15)

### Added
- **FE** + **BE** (`app.html`, `render-dialog.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): **FX**, a style for renders: None, **Cartoon** (flat colour bands, dark outlines), **Outline** (white parts, black lines), **Sketch** (hand-drawn lines on cream paper), **Clay** (one matte grey), **Blueprint** (white lines on blue), **Isometric** (no perspective, flat colours, thin outlines), **X-ray** (see-through parts with glowing edges) and **Low poly** (reduced meshes, flat facets). A dropdown in the toolbar (Render mode, before the Render button) and in the Render dialog's Lighting row; saved with the document (`render.fx`), sent as `fx=` to `render.png`, `render.mp4`, `export.blend` and `render-jobs`, shown in the Gallery notes. Lines come from Freestyle, bands from the compositor. It styles renders, not the 3D view.
- **FE** (`document-scene.ts`): **mirror reflections in the 3D view** (Render mode, Mirror finish): flat mirrors (plates, however they lie) get a real planar reflection on both faces; other mirror shapes get a live low-resolution reflection of their surroundings.

## 2026-11-02 - Look around removed (0.11.14)

### Removed
- **FE** (`stl-viewer.ts`): **Look around from here** (the eye button of 0.11.13) is gone again: placing the camera inside a scene is 3D animation work, which Rasterfaster is not meant for.

## 2026-11-02 - Look around from here (0.11.13)

### Added
- **FE** (`stl-viewer.ts`): **Look around from here**, the eye button next to Fit all in the view's top right: the camera stays where it is and a drag turns the view about it; the scroll walks forward and back (sideways scroll steps sideways, ⌥-scroll zooms). It switches to perspective. Renders and videos use the exact camera position, so you can stand inside the scene (between two mirrors, for an infinite reflection).

## 2026-11-02 - Turntable direction, cube arrows, light menu, saving fix (0.11.12)

### Added
- **FE** + **BE** (`stl-viewer.ts`, `render-dialog.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): the turntable's **Direction**, CCW or CW (seen from above): in the play button's menu and in the Render dialog; for the live preview, quick and draft videos and queued turntables (`direction=ccw|cw`), shown in the Gallery notes.
- **FE** (`stl-viewer.ts`): arrows round the **view cube**: triangles step to the next face (up, down, left, right), the two curved arrows turn the view 45° about the vertical axis (Z stays up).
- **FE** (`stl-viewer.ts`): the **centre cross** (hover, click to centre the view) also in Design mode.
- **FE** (`stl-viewer.ts`): the **light**: it lights up when the pointer is over it; its menu has *Point at the objects' centre* and shows what the light points at; *Point at object* outlines the part under the pointer.
- **FE** (`color-palette.ts`, `pla-colors.ts`): a **PCB** section in the Color menu (solder masks, bare board, pads); Black is the first PLA colour.
- **FE** + **BE** (`document.store.ts`, `main.py`): Design and Render mode each keep their own **camera mode** (orthographic, perspective, perspective with ortho faces), saved in the document (`cameraModes`).
- **FE** (`document.store.ts`): ⌘-click with only some parts of a group selected adds or removes single parts.

### Fixed
- **FE** (`document.store.ts`): reloading the page while a save was pending wiped the document's **groups and views** (the last save on closing the tab left them out). It now sends everything.

## 2026-11-02 - Picture frame, Transform panel, Reflects None (0.11.11)

### Added
- **FE** (`app.html`, `stl-viewer.ts`, `render.service.ts`): in Render mode the toolbar has the **shape of the picture** menu (the same setting as in the Render dialog), a **Frame** checkbox (a dashed frame over the view: what the render contains, plus a thin cross on the middle of the objects, which you can click to make it the centre of the view) and a **Box** checkbox (an outline round all the objects). A **Render** button (F12, fn + F12 on a Mac) opens the Render dialog.
- **FE** + **BE**: **Reflects: None** (shiny parts reflect nothing); the depth of field can **focus on the centre of the objects** (`focus=_centre`).
- **FE** (`views-panel.ts`): the Views panel always lists slots 1 – 9; the empty ones are placeholders, the first one saves the current view.
- **FE** (`stl-viewer.ts`): Rotate, Move and Scale are one collapsible **Transform** panel.

### Changed
- **FE** + **BE** (`stl-viewer.ts`, `blenderexport.py`): the render is exactly what the frame shows, for every shape (the picture is as high as the frame; the width follows the shape; a perspective view keeps its camera and narrows the angle). A turntable in another shape fits the circle the parts can reach.

## 2026-11-02 - Reflections, fitted shapes, Quick draft video (0.11.10)

### Added
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `stl-viewer.ts`, `document-scene.ts`, `blenderexport.py`, `main.py`): **Reflects** menu in the Render dialog's Lighting row: what metal, mirror and glass reflect: *Studio dark* (as before, the default), *Softbox* (bright panels), *Daylight* (a sky) or *Neutral grey*. The background and the lighting of matte parts stay as they are. The 3D view shows the same preset on shiny parts. Saved with the document (`render.reflections`), shown in the Gallery notes; API: `reflections=0..3` on `render.png`, `render.mp4`, `export.blend` and `render-jobs`.
- **FE**: **Quick draft video** next to Quick video: 320 px, 2 samples, 12 frames per second, for testing the motion in seconds instead of a minute.

### Changed
- **BE** (`blenderexport.py`): another shape than 16:9 (1:1, 4:5, 9:16) now zooms and centres the camera so the parts fill the picture (the viewing direction stays); Crop and turntables are framed as before.
- **FE** (`stl-viewer.ts`): the live preview's *Goes round: the view* circles the centre of the view as you set it, also while a part is tracked.

## 2026-11-02 - Goes round and Looks at (0.11.9)

### Changed
- **FE** + **BE** (`render-dialog.ts`, `stl-viewer.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): the turntable's camera has two separate settings. **Goes round** (Camera circles): *all objects* (the new default: the middle of the box round all the parts), *the view* (the point the view looks at, as before) or *the tracked part*. **Looks at** (Camera circles and Objects turn): *as the view does* (the camera keeps its angle), *all objects* or *the tracked part*, which the camera keeps in the middle of the picture like a drone filming its subject; with Objects turn the camera stays where the view is and turns to look at the part as it turns with the others. Picking a part to track sets *Looks at* to it. Saved with the document (`render.trackPivot`, `render.lookAt`); API: `trackPivot=all|view|part`, `lookAt=part|all|view` and `track` on `render.mp4` and `render-jobs`. The live preview follows both settings, also while it plays.

## 2026-11-02 - Drone-style tracking (0.11.8)

### Added
- **FE** + **BE** (`render-dialog.ts`, `stl-viewer.ts`, `blenderexport.py`, `main.py`): while a turntable with **Camera circles** tracks a part, the camera now goes round the **middle of the view** at its own height and distance and keeps looking at the part, like a drone (the new default); *Goes round: the part* (the *Goes round* menu of the Turntable row, or *Go round the view, look at the part* in the play button's menu) keeps the earlier behaviour of circling the part itself. Saved with the document (`render.trackPivot`); API: `trackPivot=view|part` on `render.mp4` and `render-jobs`. The live preview follows the same setting.

## 2026-11-02 - Turntable videos, Gallery, tracking (0.11.7)

### Added
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): **turntable videos**. The Render dialog's **Turntable video** row renders an MP4 of one turn in the background (through the queue): **Camera circles** (the camera goes once round the scene at its height) or **Objects turn** (the parts turn in front of the camera; both go round the same way), **One turn takes** 3, 5, 10 or 30 seconds, and a quality: **Draft** (960 px, 12 samples, 24 frames per second: a few minutes), Standard (48 samples) or Fine (96); a rough time estimate is shown (`GET /api/render-estimate`). The turn is at a constant speed (a driver on the frame number, not keyframes), so the video loops. API: `turntable=orbit|spin`, `seconds`, `fps` on `POST …/render-jobs`; `GET /api/render-jobs/{id}/video.mp4`.
- **FE** + **BE**: **Quick video**, a small turntable (640 px, 8 samples, at most 5 seconds) made at once and shown in the dialog like the quick render (`GET /api/documents/{id}/render.mp4`), with *Save quick video to gallery*.
- **FE**: the play button above the view cube has a menu with a **live turntable preview** in the 3D view (Camera circles or Objects turn, one turn takes 3 to 30 s): you can steer meanwhile, **Space** pauses and goes on, **Esc** ends it; the view's progress message lists **Up next** (the queue) with ✕ per waiting render.
- **FE** + **BE**: **Track an object** for Camera circles: the camera goes round a chosen part and keeps it in the middle (*Track* menu and *Pick…* in the Turntable row, or *Track an object…* in the play button's menu; while picking, the part under the pointer gets the outline of a selected part; `render.trackId`, `track` on the render calls).
- **FE** + **BE**: the image library is now the **Gallery** and holds videos too (turntable videos arrive by themselves, with thumbnails and a looping player); **Add file…** (or drop files on the panel) puts a PNG or an MP4 of your own in it.

### Fixed
- **FE**: *One turn takes*, the motion and the quality are remembered one by one; the Gallery's right-click menu stays inside the window; the play button menu's hints are no longer raw template text.

## 2026-11-02 - Picture shapes and a transparent background (0.11.6)

### Added
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): a **Shape** menu in the Render dialog (16:9 wide, 1:1 square, 4:5 portrait, 9:16 tall): the size menu gives the width, the height follows the shape, and the picture shows the same width of the scene as the 16:9 one. A **Transparent** checkbox removes the background (a PNG with alpha; the ground stays invisible but its soft shadows show). Saved with the document (`render.aspect`, `render.transparent`) and with each picture of the image library; API: `aspect` (`16:9`, `1:1`, `4:5`, `9:16`) and `transparent` on `render.png`, `render-jobs` and `export.blend`.

## 2026-11-02 - A picture keeps its view, a steadier Render dialog (0.11.5)

### Added
- **FE** + **BE** (`render.service.ts`, `images-panel.ts`, `main.py`): a picture of the image library keeps the **view** it was made from (camera, display mode, Design / Render mode, light, ground and grid options, as a saved view would) in its settings (`savedView`; `savedView` query parameter on `POST …/render-jobs`). **Go to view** in the image viewer (and *Go to its view* in the right-click menu) brings it back to carry on working, **Save as view** (*Save its view in the Views panel*) adds it to the Views panel.

### Changed
- **FE** (`render-dialog.ts`): the Render dialog is wider (up to 1180 px), its button labels stay on one line and *Save quick render to library* and *Download* are always there (greyed out until the picture exists), so nothing jumps when the render arrives.

## 2026-11-02 - Floating panels stay in view (0.11.4)

### Fixed
- **FE** (`views-panel.ts`, `images-panel.ts`): the Views and Images panels stay inside the 3D view when it gets narrower (the file browser opens, the window shrinks) and return to their own place when there is room again.

## 2026-11-02 - Render queue and the Textured PEI finish (0.11.3)

### Added
- **BE** + **FE** (`main.py`, `render.service.ts`, `app.html`): a **render queue**. A full-size render started while another runs waits its turn (first in, first out, at most 10 together with the running one; `RASTERFASTER_RENDER_QUEUE_MAX` changes it; the API says 409 when it is full). The progress message shows "N waiting", **Cancel** stops the running render (the next starts), **Cancel all** stops it and empties the queue; the buttons stay usable while a render runs (also *Render HD ▾* in the image viewer). The queue lives in memory. API: `DELETE /api/render-jobs` (all), `DELETE /api/render-jobs/{id}` also takes a waiting job out; job messages carry `waiting`, `position` and `queueMax`; the newest three finished renders are kept in memory (all of them are in the image library).
- **BE** + **FE** (`blenderexport.py`, `object-menu.ts`, `model-render.ts`): the **Textured PEI** finish (*PEI* in the Finish row): a matte part with the sparkly powder-coat grain of a textured print plate in renders and the `.blend` (a Voronoi grain on the part's own coordinates, about 0.2 mm cells, each tilting the normal a bit so some flash in the lamp's light); the 3D view shows it as a dull matte surface. The colour is the part's render colour.

## 2026-11-02 - Smoother mirrors, render quality (0.11.2)

### Added
- **FE** (`render-dialog.ts`, `render.service.ts`): a **Quality** menu next to the size menu of the Render dialog: Standard (96 samples), Fine (256) and Best (512); remembered; also used by *Render HD* in the image viewer and its right-click menu.

### Changed
- **BE** (`blenderexport.py`): parts with the Metal, Mirror or Transparent finish are smooth-shaded by angle (35°) in renders and the `.blend`, so their reflections are no longer patches of flat triangles; Cycles follows 8 glossy and 12 transmission bounces (4 and 12 before).

## 2026-11-02 - Light through glass, light type menu, one display mode in Render mode (0.11.1)

### Added
- **FE** (`stl-viewer.ts`): **Type of light** in the right-click menu of the light (Spot, Direct, Soft, Diffuse, Flood), the same setting as the Lamp menu of the Render dialog.

### Changed
- **FE** (`app.ts`, `app.html`): Render mode shows only the **Shaded with light** display mode (still on ⌥6); Design mode comes back with the display mode it had.

### Fixed
- **BE** (`blenderexport.py`): parts with the **Transparent** finish let the light of the lamps through in renders (Cycles blocked it), so a glass light diffuser lights a closed box.
- **FE** (`model-render.ts`): a transparent part casts no shadow in the Shaded with light view.

## 2026-11-02 - Design and Render mode (0.11.0)

### Added
- **FE** + **BE** (`document.store.ts`, `app.ts`, `stl-viewer.ts`, `object-menu.ts`, `model-render.ts`, `blenderexport.py`, `main.py`): **Design | Render** mode, switched with the toolbar buttons or **Tab** (which no longer moves the focus anywhere in the app). Each part has an optional `render` field with its own colour, finish and visibility in Render mode. In Render mode the Color menu sets the render colour (with *Reset to the design colour* and *Copy the design colour*), a *Finish* row sets Satin, Metal, Transparent or Mirror, and *Hide in Render mode* leaves a part out; the 3D view and the part list show render colours, the studio background and ground, finishes (with reflections in the solid and shaded views) and hide hidden parts (not clickable, skipped by Select all).
- **BE**: quick renders, full-size renders and the `.blend` use the render colours, finishes (metal, mirror, transmission) and hidden parts; the 3MF, SVG and BOM keep the design colours. Saved views remember the mode.
- **README**: a section on groups, saved views, the image library and Design / Render mode.

## 2026-11-02 - Image library: settings, cycling, menu, resize, render again (0.10.70)

### Added
- **FE** + **BE** (`images-panel.ts`, `images.service.ts`, `main.py`): the render settings are kept with every picture (camera, depth of field and its focus part, ambient, lamp type and strength, background, ground, crop, and the camera and light of the render) and shown as chips in the viewer; API: `X-Render-Settings` header on `render.png`, `settings` on `POST …/images`, and `settings` in the image notes.
- **FE**: **Render HD ▾** in the image viewer renders the picture again at full size with its camera, light and settings (the document as it is now); the viewer cycles through the pictures (‹ ›, ← →, with a counter); a right-click menu on a picture (view, download, rename, render HD again, delete); the Images panel resizes like the object panel (edges and corners, double-click the title bar to reset); the badge shows the resolution name (HD, QHD, 4K UHD …).
- **FE**: **⇧1 … ⇧9** replace that saved view by the current one; the view the camera is on is highlighted in the Views panel; **⟳ Replace this view** answers with a short message; the Render dialog button reads **Save quick render to library**.

## 2026-11-02 - Image library (0.10.69)

### Added
- **FE** + **BE** (`images-panel.ts`, `images.service.ts`, `images.py`, `main.py`): an **image library** per document, in a floating, movable, collapsible **Images** panel (**I** key or the Images button). Finished full-size renders are kept by themselves; **Save to library** in the Render dialog keeps a quick render. Every picture carries the document version it was made from (`v13`, `v13*` when the working copy was ahead), shown as a badge. Click a picture to view it large, download, rename (double-click the name) or delete it; **Clean up** deletes the pictures of versions older than the current one, or the quick renders, in one go. API: `GET/POST /api/documents/{id}/images`, `GET …/images/{imageId}.png`, `PUT/GET …/{imageId}/thumb.jpg` (the browser makes the thumbnails), `PATCH`, `DELETE …/images/{imageId}` and `DELETE …/images?beforeVersion=&kind=`. The pictures live in `<document id>.images/` next to the document and go with it when it is deleted.
- **FE**: the Views and Images panels have a collapsible "Keys and mouse" help text; the "render is ready" message has a close button; **⟳ Replace this view** answers with a short message.

## 2026-11-02 - Saved views (0.10.68)

### Added
- **FE** + **BE** (`views-panel.ts`, `document.store.ts`, `stl-viewer.ts`, `main.py`): **saved views**. A floating, movable and collapsible **Views** panel saves the camera (position, zoom, projection), display mode, light direction and ground / grid options under a name; click a view to go there (the camera glides), double-click renames it in place, ⟳ replaces it by what you see now, ✕ deletes it. Keys **1 – 9** go to the first nine. Views belong to the document (versions, document file, undo).

## 2026-11-02 - Pick one part of a group in the list (0.10.67)

### Changed
- **FE** (`document-panel.ts`, `document.store.ts`): in the part list a click, ⌘-click or Shift-click on a group member selects that part alone; only the group's row selects the whole group. A right-click on a part that is not selected opens the menu for that part alone.

## 2026-11-02 - Groups (0.10.66)

### Added
- **FE** + **BE** (`document.store.ts`, `document-panel.ts`, `object-menu.ts`, `document-scene.ts`, `main.py`): **groups**. ⌘G (or **Group** in the part menu) gathers the selected parts, ⌘⇧G (or **Ungroup**) dissolves it; one undo step each. A group is selected, moved, turned, scaled and coloured as one. The part list shows a group row (count, ▾ fold, double-click renames) above its indented members. Groups are saved with the document, its versions and the document file; one level only; a group left with fewer than two parts is dissolved; pasted parts are not grouped.
- **FE**: to act on one part of a group, click it again or Option-click it; right-clicking a part that is not selected opens the menu for that part alone (Option + right-click in the list does so with the group selected).

## 2026-11-02 - Quick render reuses its picture, Find in browser opens the panel (0.10.65)

### Added
- **FE** (`render-dialog.ts`, `render.service.ts`): opening the render dialog shows the last quick picture again when nothing changed (view, light, parts, render settings); the Quick render button always renders again.
- **FE** (`render-dialog.ts`): a note "needs a perspective view" next to Depth of field when the quick render was made from an orthographic view.

### Changed
- **FE** (`app.ts`): **Find in browser** opens the file panel when it is hidden.

### Fixed
- **FE** (`stl-viewer.ts`): switching from the orthographic to the perspective camera refreshes the camera frame first.

## 2026-11-02 - Version in the 3MF filename, dimensions in the preview, no black copies (0.10.64)

### Added
- **FE** (`document-panel.ts`): the assembly 3MF is named with the latest saved version, e.g. `STROZZI_DY_PLAYERS-assembly_v19.3mf`.
- **FE** (`quick-look.ts`): the preview shows the STL dimensions above the footer.

### Fixed
- **FE** (`document.store.ts`): a new part similar in name to a black part gets one of the 8 base colours instead of copying black.

## 2026-11-02 - Do not render, lamp types, background and ground colours, render steps (0.10.63)

### Added
- **FE** + **BE** (`object-menu.ts`, `blenderexport.py`, `main.py`): **Do not render** in the part menu (below Do not export): the part stays in the Blender scene, to focus the render or aim the lamp on, but is not drawn: no picture, shadows or reflections (document field `noRender`).
- **FE** + **BE** (`render-dialog.ts`, `blenderexport.py`, `main.py`): a **Lamp** type menu in the Lighting row (Spot, Direct, Soft, Diffuse, Flood: how soft the shadows are), and **Background** and **Ground** colour buttons (the generic colour flyout, with *Studio default*).
- **FE** + **BE** (`app.html`, `render.service.ts`, `main.py`): the render toasts show every step of a full-size render (preparing, loading, rendering, denoising and saving) as a segmented bar with one overall percentage and time left; the "ready" toast keeps the bar with the time of each step.
- **FE** (`render-dialog.ts`): a size menu next to Render HD placed before the button, the dialog can be opened while a full-size render runs, and a placeholder keeps its height the same.

### Changed
- **FE** (`stl-viewer.ts`): pressing the view cube no longer recentres the view on the selection.

## 2026-11-02 - Render sizes, richer render toasts (0.10.62)

### Added
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `main.py`): a size menu next to **Render HD**: Full HD (default), QHD, QHD+, 4K UHD, 5K and 8K UHD (the API accepts widths up to 7680).
- **FE** + **BE** (`app.html`, `main.py`): the "render is ready" toast shows a thumbnail of the picture, its resolution, samples and render time; the progress and ready toasts name the size (Full HD, 4K UHD …).

### Changed
- **FE** (`render.service.ts`): a document without saved render settings starts with the lamp at 100%.

## 2026-11-02 - Lighting row with a lamp slider, automatic exposure for ambient light (0.10.61)

### Added
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): the Render dialog has a **Lighting** row with the Ambient menu and a **Lamp** slider (6 % to 400 %, 100 % two thirds of the way, double-click to reset; API `lamp=0…60`, document field `render.lamp`) for the strength of the lamp pointed at the parts.
- **BE** (`blenderexport.py`): with an Ambient preset a tiny test render sets the exposure so the brightest areas are not burnt out.
- **FE** (`render-dialog.ts`): while a new quick render is made the old picture dims and a spinner shows over it.

### Changed
- **FE** (`render-dialog.ts`): the Focus, Selected and Blur controls stay in place, greyed out, while Depth of field is off, so the dialog does not jump.

## 2026-11-02 - Scale tool, ambient light presets (0.10.60)

### Added
- **FE** + **BE** (`document-scene.ts`, `stl-viewer.ts`, `document.store.ts`, `export3mf.py`, `main.py`): **S** shows the **scale tool**: square handles on the X, Y and Z axes, on the planes between two axes and in the middle, plus orange square handles on the eight corners of the selection that scale evenly along all three axes. Scaling is about the middle of the footprint with the lowest level fixed; 1% steps (Option: 0.1%); Enter keeps, Esc undoes. A **Scale** panel below the Move panel has − / + per axis and for all three (Step 50, 25, 10, 5 or 1 %), the scale per axis and a ↺. The scale is stored per part in the document (`scale`, along the part's own axes, before the rotation) and used by the 3MF, SVG, glTF / Blender and STL exports; copy and paste keep it.
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): an **Ambient** menu in the Render dialog with five presets (Soft glow, Overcast, Softbox, Daylight, Bright studio): a big soft light above the scene and a lighter world, so shadows are no longer black (API `ambient=0…5`, document field `render.ambient`).

## 2026-11-02 - Depth of field relative to the size of the scene, Ground colours, Crop, render dialog layout (0.10.59)

### Added
- **FE** (`stl-viewer.ts`, new `color-palette.ts`): the **Ground** fly-out of the view cube menu has *None / Grid / Solid*; *Solid* opens a fly-out with the app's colours and the PLA colours (shared `ColorPalette` component).
- **FE** + **BE** (`render-dialog.ts`, `blenderexport.py`, `main.py`): a **Crop** checkbox makes the render only as wide as the parts (same height); spinner and tick on the render buttons, HD named in the download button.

### Changed
- **BE** (`blenderexport.py`): the **depth of field** blur is relative to the size of the objects: the lens opening comes from the real extent of the parts in the picture instead of their centres, so small stacks are no longer blurred heavily, including the focused part.
- **FE** + **BE**: the Home view is a little lower.

## 2026-11-02 - Depth of field in renders, PLA colours, document view saved, rotation and Home refinements (0.10.58)

### Added
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `blenderexport.py`, `main.py`): a **Depth of field** checkbox in the Render dialog puts a real depth of field into the Blender scene (quick preview, full-size render and the Blender button; API `dof=true`). A **Focus** menu (or the *Selected* button) chooses the sharp part, by default the nearest part that is in the picture (API `focus=<item id>`); a **Blur** menu has five presets, *Subtle, Soft, Medium, Strong, Extreme* (API `strength=1…5`): the lens opening is worked out so the part farthest from the focus is blurred by 0.3%, 0.6%, 1.2% (Medium: unsharp but still recognizable), 2.5% or 5% of the picture width. The settings are remembered in local storage and per document in the file (`render.depthOfField`, `render.focusId`, `render.dofStrength`).
- **FE** + **BE** (`stl-viewer.ts`, `document.store.ts`, `main.py`): the **view** of a document (camera position, target, zoom, projection) is kept in the document file (`view`) and in local storage, so a reload shows it as it was left. Only the user's own camera moves are saved (not the automatic fit on opening); it is not an undo step and does not light the version diamond.
- **FE** (`object-menu.ts`, new `pla-colors.ts`): the Color flyout of the object menu has a separate **PLA** section with the 30 colours of Bambu Lab PLA Basic next to the app's own colours (which new parts still get in turn).
- **FE** (`app.ts`): **F12** opens the Render dialog.
- **FE** (`document-scene.ts`): the rotate tool draws the **X, Y and Z axes** (red, green, blue bars with an arrow head) through the pivot.

### Changed
- **FE** (`stl-viewer.ts`): **Fit all** fills the view much more closely: it projects the real parts through the camera, centres their outline and zooms to about 95% of the view, from the angle the user has set.
- **FE** + **BE**: the **Home view** is lower (about 20° above the horizon instead of 30°), also the default camera of the Blender export without a view.
- **FE** (`document-scene.ts`): **Option** (fine steps) now also works for rotating: on the rings of the rotate tool, on the − / + buttons of the rotate panel, with ⌥X / ⌥Y / ⌥Z and ⌥⇧← / ⌥⇧→ (1° or 0.1°, like the fine step for moving).
- **FE**: the *Move to…* hint in the object menu says ⇧M.

### Fixed
- **FE** (`document-scene.ts`): a part with *Center on grid* on could not be moved with Option (fine steps): it was put back on the cell middle after every move. Option moves now leave the cell middle until the next ordinary move.
- **FE** (`document-scene.ts`): grabbing a ring of the rotate tool made the selection jump to the 20 mm grid before it turned; the tool now rotates without snapping to the grid.

## 2026-11-01 - Render dialog, full-size render in the background, Fit all (0.10.57)

### Added
- **FE** + **BE** (`render-dialog.ts`, `render.service.ts`, `main.py`, `blenderexport.py`): a **Render** button in the Export row: a quick Cycles picture (800 px, 24 samples, a few seconds) of how Blender renders the scene, with the camera of the 3D view, the document colours and the light of the document (`GET /api/documents/{id}/render.png`). **Render HD** starts a 1920 px, 96 sample render in the background (`POST /api/documents/{id}/render-jobs`, one at a time; `GET /api/render-jobs/{id}`, `…/image.png`, `DELETE` to cancel; about a minute and a half for a small scene). The Render button shows a spinner and is disabled while it runs, a progress toast shows the percentage, the time so far, an estimate of the time left and a **Cancel** button, and when it is done a message *Render of … is ready: click to view* opens the picture. The page hears about it over the WebSocket `/api/ws` (new dependency `websockets`; `"ws": true` in the dev proxy, which needs a restart of the dev server) and polls `GET /api/render-jobs/latest` when no WebSocket is open.
- **FE** (`stl-viewer.ts`): a **Fit all** button (a cube in a frame) left of Home in the document view: every object in view from the angle you have set, where Home turns the view to the isometric angle.

### Changed
- **BE** (`blenderexport.py`): the Blender export uses the light saved in the document as its key light (a sun of strength 6; the other lights are turned down to 35%) even when the call brings no `light`; a light aimed at a part finds the part in the scene (the parts carry their item id). The studio floor no longer casts shadows, so a light below the ground reaches the parts.

### Fixed
- **FE** (`model-render.ts`): the Reload button of the file list did nothing in the *Shaded with light* view ("Maximum call stack size exceeded": the smooth copy of an STL geometry was the geometry itself and disposed itself in a loop). The smooth copy is now made from a clone.

## 2026-11-01 - Shaded view with a movable light, saved light, coloured Blender export (0.10.56)

### Added
- **FE** (`model-render.ts`, `stl-viewer.ts`): a new view mode **Shaded with light** (⌥6): glossy parts with smooth curved walls, lit by a key light that casts soft shadows on the parts and on the build plate. The light source is drawn as a wire model like Blender's sun (ring with rays, beam with an arrow head). Drag the ring to swing the light, also below the ground grid; letting go over a part points the light at it. **Right-click the ring** for a menu: *Point at object* (the light follows the part under the pointer, a click keeps it, Esc cancels) and *Reset the light*.
- **BE** + **FE** (`main.py`, `document.store.ts`): the light is saved in the document file (`light`: `direction`, and `target` or `targetId` of a part it follows; also in the `.rasterfaster` export). Without a light the file has no `light` field.
- **BE** (`blenderexport.py`): in the Shaded view the Blender export gets the app's light as its key light (a sun shining from the light's direction at its target; `?light=dx,dy,dz;tx,ty,tz`), also from **Zip all**.
- **FE** (`trash-dialog.ts`): **Put Back All** before *Empty Trash…* in the Trash dialog: everything goes back, the oldest first; a place that is taken gets `(restored)` in the name; items missing from the Trash stay.

### Changed
- **BE** (`blenderexport.py`, `main.py`): the Blender export keeps the **colours of the document** instead of making every part black (`?colours=false` gives the single Black PLA material again); the coloured parts get the same satin finish and clear coat.
- **FE** (`document-scene.ts`): the Move panel's zero is the nearest position inside the work area when the part's STL position lies outside it, so its ↺ really gets all axes to 0.

## 2026-11-01 - Set origin, Enter confirms the tools (0.10.55)

### Added
- **FE** (`document-scene.ts`, `stl-viewer.ts`, `app.html`): a **⌖ Set origin** button at the top right of the Rotate and Move panels. Handles appear on the corners and the middle of the selected parts; the one clicked becomes the origin point of those parts. The Move panel measures from it (its ↺ moves it to 0) and a selection turns about the origin of the part chosen last when it has one. *Use STL origin* in the banner clears it.
- **BE** (`main.py`): documents keep an optional `origin` per item (the point in the part's own STL coordinates); an item without one is written without the field. A part added from the library again starts with the STL's own origin; copy and paste keep it.
- **FE**: **Enter** in the move tool or the rotate tool keeps the result and leaves the tool (Esc still undoes it).

## 2026-11-01 - Rotate tool, move tool, Move panel (0.10.54)

### Added
- **FE** (`document-scene.ts`, `stl-viewer.ts`): the **rotate tool** (key **R**): rings about X, Y and Z with X / Y / Z letters at the middle of the selection, a grey pivot dot, dim colours that light up on hover; dragging a ring or a letter turns the selection as one rigid body, snapped to the Step of the rotate panel (remembered). Only shown after R (or after − / + in the panel); choosing other parts closes it. **Esc** undoes every rotation of the session.
- **FE**: the **move tool** (key **M**): arrows with X / Y / Z letters at the lower left corner of the selection; dragging an arrow or its letter moves the selection along that axis, on the grid (20 mm in X and Y, the height levels in Z) or, with **Option**, in the fine step (1 mm or 0.1 mm). Esc closes it and puts the parts back. In the move tool the corners of the selection show too: click one, then a corner of another part (**Move to…**, also **⇧M**); the banner's Cancel button now cancels like Esc.
- **FE** (`stl-viewer.ts`): a **Move panel** under the Rotate panel: − / + by a Step (100, 20, 10, 5, 1, 0.1 mm, remembered), the offset of each axis from where the STL file puts the part, and a ↺ per axis. The Rotate panel got a ↺ per axis too (back to the rotation of the STL file) and shows the turn per axis; both panels have a ↺ in the title row that resets all three axes.
- **FE**: the Step of the rotate panel is remembered in local storage.

### Changed
- **FE**: the rotate panel is titled **Rotate**; rotating a single part now turns it about the middle of its box too (a visible pivot), so a part is no longer re-centred afterwards.
- **FE**: **Move to…** moved from M to **⇧M** (M is the move tool).
- **FE**: a plain click on the canvas no longer makes the view glide to the selection; grabbing a ring or an arrow of the tools leaves the view where it is.

### Fixed
- **FE** (`document-scene.ts`): rotating a group of parts scattered them; the group now turns as one rigid body about its pivot.
- **FE** (`tree-panel.ts`): a file ⌘-clicked out of a selection in the file list looked still selected (its cursor row had the selection colour); it now shows as an outline.

## 2026-11-01 - Added STLs keep their exported place, also outside the work area (0.10.53)

### Fixed
- **FE** (`document-scene.ts`): adding STLs saved from Fusion put them all next to each other. Their exported positions (x about 1776-2076 mm) lie outside the work area (±1000 mm), so every part was treated as out of range. The set now moves as a whole by one common offset until it fits, so the parts keep their places relative to each other; a part whose exact spot is already taken by the same file still goes to the first free spot along +X.

## 2026-11-01 - Shorter reload spinner (0.10.52)

### Changed
- **FE** (`app.ts`): the spinner of the file list's reload button shows for at least 1 second instead of 2.

## 2026-11-01 - Fusion add-in: the Save dialog uses the name of the active document (0.10.51)

### Changed
- **Fusion add-in**: the Save Local Copy dialog opens larger (720 × 460 px, `DIALOG_WIDTH` / `DIALOG_HEIGHT`), with a minimum size of half that.

### Fixed
- **Fusion add-in**: with several documents open, the Save Local Copy dialog could show the file name of another document (`RF16_STROZZI_v340` for `RF5 Various models`). The add-in told documents apart by the entityToken of their root component, which is the same string in every document, so one document's remembered file and fingerprint applied to all. Documents are now told apart by the document itself.

## 2026-11-01 - Parts keep their STL position, similar names share a colour, taller work area (0.10.51)

### Changed
- **FE** (`document-scene.ts`): a part added from the file list goes to the position saved in its STL (the lowest corner of the mesh, as Fusion keeps it on import) instead of the first free spot along X. It still goes to a free spot when that position is outside the work area or another copy of the same file already sits exactly there.
- **FE** (`document.store.ts`): the work area is 2500 mm high (Z −200…2500 mm, was 1000 mm).

### Added
- **FE** (new `name-similarity.ts`, `document.store.ts`): parts with similar names get the same colour when they are added (at least 85% of the name the same, after dropping the extension, `(2)` copy numbers and trailing digits): `BOLT_S2` and `BOLT_S20`, or `RF7 CONNECTOR OUT (2)` and `RF7 CONNECTOR OUT`, share a colour; `…MID` and `…OUT` do not.

## 2026-11-01 - Zip all: the whole export set in one file (0.10.50)

### Added
- **FE** (`document-panel.ts`, new `zip.ts`): a **Zip all** button in the Export row downloads `<name>-v<N>.zip` (no `-v<N>` before a first version is saved) with the document file (`.rasterfaster.json`), the SVG view in the selected display mode (`-view-<mode>.svg`), the SVG drawing, the Blender file and the assembly 3MF. The zip is written in the browser (stored, no compression) with a small writer and a spec.

## 2026-11-01 - Solid with outline view mode (0.10.49)

### Added
- **FE** (`model-render.ts`, `app.ts`, `quick-look.ts`, `stl-viewer.ts`): a new view mode **Solid with outline**: the shaded parts with their visible sharp edges (and silhouette edges, when on) drawn in dark lines on top; edges behind a part stay hidden. It sits after Solid in the toolbar and the quick look. Muted parts get the faint ghost of Solid. The SVG view of it is the shaded picture, like Solid.

### Changed
- **FE**: the view-mode keys are now ⌥1–⌥5: Wireframe, Hidden lines removed and Hidden lines dashed moved to ⌥3, ⌥4 and ⌥5.

## 2026-10-31 - The preview stays open after Move to Trash (0.10.48)

### Changed
- **FE** (`tree-panel.ts`): when the file preview is open and a file is moved to the Trash, the preview now stays open on the file that takes its place instead of closing. It still closes when the next row is a folder or nothing is left, and after *Delete immediately*.

## 2026-10-30 - A click on the canvas no longer moves the view (0.10.47)

### Fixed
- **FE** (`stl-viewer.ts`): with *Rotate around selection* on, pressing on empty space in the document view made the view glide to centre the selection, which was confusing on a plain click. The glide now starts only once the pointer has been dragged a few pixels; a click leaves the view alone.

## 2026-10-29 - Local copies are named with Fusion's version number (0.10.46)

### Changed
- **Fusion add-in**: *Add version* names the file `<name>_v<N>.f3d` with N the document's own Fusion version number (`dataFile.versionNumber`) instead of the add-in's own counter. A file with that name is replaced (the Save dialog says so); a document never saved in the cloud has no number and is saved as `<name>.f3d`.
- **Fusion add-in**: the hierarchy file (`.meta/*.tree.json`) has a new `fusionVersion` field.

## 2026-10-29 - The Color flyout stays open on the way to it (0.10.45)

### Fixed
- **FE** (`object-menu.ts`): the Color flyout of the object menu closed as soon as the pointer left the Color row, so the swatches were hard to reach. It now closes 350 ms after the pointer has left the row (and not at all while the pointer is on the flyout).

## 2026-10-28 - Do not export button (0.10.44)

### Added
- **FE** (`document-panel.ts`): a **⊘ N** button above the part list (next to ◐ and ⚠) when parts are marked Do not export; clicking it selects them. The rows keep their ⊘ icon at the right of the name.

### Changed
- **FE** (`document-panel.ts`): the Document file buttons and the ◐ ⊘ ⚠ summary buttons each have their own row; the summary row is right-aligned and only shown when there is something to show.
- **FE** (`document-panel.ts`): the empty-document hint no longer mentions the removed Add button (⌘↓ or double-click).

## 2026-10-28 - Step mode for Option moves, dimmed parts button, reload also re-reads the document's STLs (0.10.43)

### Added
- **FE** (`document.store.ts`, `document-scene.ts`, `app.html`, `app.scss`): a green **Move 1 mm ⌥M / Move 0.1 mm ⌥M** step-mode button in the toolbar (click it or press **⌥M** to switch; remembered) decides what holding Option does when moving a part (arrow keys, drag, Shift+↑↓): steps of 1 mm or of 0.1 mm. (⌃ and ⌘ with Option are taken by the Mac and Chrome.) Positions are rounded to 0.001 mm so 0.1 steps leave no float noise.
- **FE** (`document-panel.ts`): a **◐ N** button above the part list (next to the ⚠ one) when parts are dimmed; clicking it selects them.
- **FE** (`app.ts`, `app.html`, `app.scss`): the reload button also re-reads the STLs of the document's parts (`DocumentScene.reloadGeometries`), and a spinner overlay covers the file list while it reloads.

### Changed
- **FE** (`document-panel.ts`): the panel's fold button gives the keyboard focus back (`releaseFocus`).

### Removed
- **FE** (`app.html`, `app.ts`): the toolbar's **+ Add to document** button (files are added with ⌘↓, the context menu's Add to Document or a double-click).

## 2026-10-28 - An overwritten STL shows up again, reload spinner for 2 seconds (0.10.42)

### Fixed
- **BE** (`main.py`): `GET /api/file` sends `Cache-Control: no-cache`, so the browser checks the ETag every time instead of reusing a heuristically cached copy of an STL that was overwritten on disk.
- **FE** (`library.service.ts`, `app.config.ts`): STL loads use fetch's `no-cache` (`provideHttpClient(withFetch())`), so a stale browser copy is never shown.

### Changed
- **FE** (`app.ts`): the reload button's spinner shows for at least 2 seconds, so a quick reload is still visible.

## 2026-10-28 - Delete Immediately, Esc cancels New Folder, Esc closes dialogs only (0.10.41)

### Added
- **BE** (`library_ops.py`, `main.py`, `tests/test_library_ops.py`): `POST /api/library/delete-batch?dryRun=` deletes library `.stl` files and folders for good (no Trash; same checks as the Trash move; a dry run lists them and the documents that use them; logged, remembered originals of renamed files are dropped). `POST /api/library/remove-empty-folder` removes an empty folder (refuses anything with content, the library root or anything outside the library).
- **FE** (`delete-dialog.ts`, `tree-panel.ts`, `library.service.ts`, `app.ts`): **⌥⌘⌫** in the file list deletes the selection immediately after a small modal question (what, how many document parts use it, a folder goes with its content): **Enter** deletes, **Esc** (or a click outside) cancels. ⌘⌫ still moves to the Trash.

### Changed
- **FE** (`tree-panel.ts`): **Esc right after New Folder** (while the new folder is still being named) removes the new folder again; Enter or clicking away keeps it.
- **FE** (`escape-close.ts`, `versions-dialog.ts`, `trash-dialog.ts`, `bom-dialog.ts`, `object-menu.ts`): **Esc closes the open dialog or menu and nothing else**: the listener sits on the document in the capture phase, so the 3D view no longer deselects the part (it did when the keyboard focus was outside the dialog).

## 2026-10-28 - SVG of the 3D view, ground grid switch, translucent dimmed parts in Blender (0.10.40)

### Added
- **FE** (`svg-view.ts`, `stl-viewer.ts`, `document-scene.ts`, `document-panel.ts`, `document.store.ts`): **SVG view** (Export row) saves the 3D view as it is now as an SVG, following the selected display mode: **hidden lines removed** and **dashed** (vector; the visible parts of the sharp edges and of the contour lines of smooth walls are found by testing every pixel along an edge against a depth picture of the solids rendered with the same camera, hidden ones dashed grey), **wireframe** (every triangle edge once) and **solid** (the shaded picture embedded in the SVG). The ground grid is included when it is on. File name `<document>-view-<solid|wire|hidden|dashed>.svg`; dimmed parts are left out.
- **FE** (`stl-viewer.ts`): the view cube menu has **Ground grid** (on / off, remembered; it hides the whole grid, the 3D lattice with it).
- **BE** (`blenderexport.py`, `tests/test_blenderexport.py`): dimmed (muted) parts are **translucent** in the Blender / glTF export (own material copy, `alphaMode` BLEND, 18 % opaque; with colours: a translucent copy of the part's colour). Checked with a real Blender build.
- **BE** (`main.py`, `tests/test_api.py`): the newest version can be deleted too (the document goes back to the version before it, or to "no version").

### Changed
- **FE** (`document-panel.ts`): the Undo, Redo, Delete and Duplicate buttons are gone (⌘Z, ⇧⌘Z, Delete and ⌘C / ⌘V do the same; the ⌘D duplicate is removed); BOM sits in the Export row; the save state moved into the header bar with the version diamond (dark outline: no version, green: same as the newest version, amber: changes since), the same diamond is in the version button; the panel has a minimum height (everything fits, the list shows 3 parts) and folds with ⌥D; the document panel is right aligned in a wider default (240 px).
- **FE** (`object-menu.ts`): the object menu stays inside the window whatever its size (measured), keeps its hints on one line, has Find in browser and Show in assembly at the bottom behind a divider, and no longer has "Use selected file" (Relink file… covers it).

## 2026-10-28 - Delete versions, relink suggestions, document panel header and layout (0.10.39)

### Added
- **BE** (`versions.py`, `main.py`, `tests/test_api.py`): `DELETE /api/documents/{id}/versions/{n}` removes one saved version (404 unknown, 409 for the newest: the working copy is compared with it and numbers are never reused) and `DELETE /api/documents/{id}/versions` removes every version but the newest (answers what is left).
- **FE** (`versions-dialog.ts`, `document.store.ts`, `document.api.ts`): the Versions dialog has **Delete** per version and **Delete all previous versions…**, both with an inline confirmation; deleting the version being viewed returns to the working copy.
- **FE** (`app.ts`, `app.html`, `app.scss`): relink mode lists **similar files** from the library (ranked by shared words and prefix), a click relinks at once.
- **FE** (`document-panel.ts`): a **⚠ n** summary above the list when parts have a warning (missing file, or the geometry of an imported 3MF); click selects them. A header bar (grip + fold chevron) collapses the panel to a bar with the document name, part count and warnings (remembered).

### Changed
- **FE** (`document-panel.ts`): layout: the key / mouse hints are behind a collapsible "Keys and mouse"; the parts list takes the free height (110 px … 60 % of the window). A panel against the right edge stays there when the view changes size (file panel collapsed or opened; `ResizeObserver`).

## 2026-10-28 - Relink mode, a missing file no longer blanks the view (0.10.38)

### Added
- **FE** (`app.ts`, `app.html`, `app.scss`, `document.store.ts`, `object-menu.ts`, `document-panel.ts`, `tree-panel.ts`): **relink mode**: **Relink file…** (object menu), the **⇄** button in the parts list (parts with a missing file or 3MF geometry) and the **Relink…** button of the "is not in the library" notice put the file browser into relink mode: a bar above the list names the parts, the list is pre-filtered with the old file's name, and the chosen file (select + "Use <file>", Enter, double-click, ⌘↓ or the Add button) is assigned; a checkbox relinks every part that uses the same file. Esc / Cancel / another document leave the mode. The object menu also has **Use selected file** (the file the list's cursor is on). `DocumentStore.relink` is one undo step; a part's name follows the new file only when it was the old file's name (test in `document.store.spec.ts`).

### Fixed
- **FE** (`document-scene.ts`, `stl-viewer.ts`): a part whose file could not be loaded kept the view from being fitted to the document (it waited for every part), so the other parts were drawn but out of sight. Failed parts now count as settled, are not re-requested on every redraw, and are tried again when the set of missing files changes.
- **FE** (`document-panel.ts`): the parts list scrolls the selected part to its middle (smoothly) only when the selection comes from elsewhere (3D view, rectangle, Show in assembly), not on a click in the list, and has no extra scroll room below the last row.

## 2026-10-28 - 3MF import, Export STL, selection rectangle, movable document panel (0.10.37)

### Added
- **BE** (`import3mf.py`, `main.py`, `export3mf.py`, `tests/test_import3mf.py`, `tests/test_export3mf.py`): `POST /api/documents/import-3mf?name=&plate=` (the raw 3MF as the body) makes a new document "<name> (imported)" from a 3MF made by this app or by Bambu Studio (objects with `p:path` components, `Metadata/model_settings.config`). Each object is linked to a library file by: the library path our exports now carry (`partnumber` of the object), then its name / `source_file` as a file name (several folders: decided by the mesh shape), then the mesh shape (the size of a binary STL gives its triangle count, so only files of that size are read). Position (the rotated bounding box's corner, back on the 20 mm grid), rotation (from the transform) are recovered; scaled or mirrored parts (Bambu primitives, modifiers) are skipped and reported. Parts with no library file keep the 3MF's own geometry as `embedded:<sha1>.stl` in `documents/_embedded/` (never in the library): shown in the document, exported with it, `GET /api/file` and `/api/library/missing` know the scheme (`resolve_part`).
- **FE** (`document-panel.ts`, `document.api.ts`, `document.store.ts`): **Import 3MF…** button with a report (how many parts were linked, ambiguous names, skipped parts, parts that use the 3MF's own geometry); those parts get a ⚠ in the parts list; Find in browser says they are not library files.
- **FE** (`object-menu.ts`, `document-scene.ts`, `document.store.ts`): object menu: **Export STL (as placed)** (rotation and position applied; several parts: one file) and **Export STL (original)** (one part's own geometry, to recover a file from a 3MF), **Show in assembly** (selects and zooms to the parts; `stl-viewer.ts` `showInAssembly`).
- **FE** (`document-scene.ts`, `marquee.spec.ts`): **Shift-drag on empty space** draws a dashed rectangle; on release the parts inside or touched by it (any triangle, on screen) are selected (⌘ adds; Esc cancels).
- **FE** (`document-panel.ts`, `view-cube.ts`): the document panel can be moved (grip bar) and resized (edges, corners; resize corner drawn), remembered; on release it snaps to the right edge and never covers the view cube (double-click the grip: default place). The list scrolls the selected part to its middle, smoothly; the picker returns the keyboard focus to the view (so ⌘C in one document, ⌘V in another works).
- **FE** (`document-panel.ts`): the document name can be renamed with the ✎ button or by clicking it (Enter saves, Esc cancels, an empty name is ignored).

### Changed
- **FE** (`document-panel.ts`): the Import report scrolls inside its own box.

## 2026-10-28 - Colour flyout, view shortcuts, focus handling, dev stack script (0.10.36)

### Added
- **FE** (`object-menu.ts`, `document.store.ts`): the object menu has a **Color ▸** row with a flyout of the 8 part colours (`itemColors`, now exported); one undo step ("Colour parts") for the whole selection; `DocumentStore.setColor`.
- **FE** (`stl-viewer.ts`): **Space** toggles the fly-around (document mode; ignored on buttons, text fields and menus); the key is in the button's tooltip / aria-label and in the cube menu entry.
- **FE** (`app.ts`, `app.html`, `app.scss`): **⌥1 … ⌥4** choose Solid / Wireframe / Hidden lines removed / Hidden lines dashed; the keys are shown on the buttons.
- **FE** (`stl-viewer.ts`): **⌘0 … ⌘6** change the view like Bambu Studio: home, top, bottom, front, rear, left, right (the mapping beyond ⌘0 / ⌘1 is from memory, not checked against the Bambu documentation).
- **FE** (`release-focus.ts`): `releaseFocus` directive (with a `ViewFocus` service): a button (on click) or dropdown (on change) with it gives the keyboard focus to the 3D view, so Space and the arrow keys keep working. Used on Home, fly-around, reset zoom, Rotate −/+, Step, Reset and the view-mode buttons.
- **Tool** (`scripts/dev_stack.py`): starts the API (:8100) and the Angular dev server (:4200) in one terminal with prefixed logs, restart / stop / mute keys (as in bauklank-micros); logs in `tmp/` (ignored).

### Changed
- **FE** (`tree-panel.ts`, `app.ts`, `app.html`): **Add to document** is enabled only when a file is selected in the browser (one or several); it adds the file the browser cursor is on.
- **FE** (`document-scene.ts`): after adding a part (⌘↓ or the button) the keyboard focus goes from the file list to the canvas.
- **FE** (`document-scene.ts`, `document.store.ts`, `object-menu.ts`): right-clicking empty canvas opens a menu with **Paste ⌘V**.

## 2026-10-27 - Canvas context menu with Paste; adding a part focuses the canvas (0.10.35)

### Added
- **FE** (`document-scene.ts`, `document.store.ts`, `object-menu.ts`): right-clicking an empty spot in the document canvas opens a menu with **Paste ⌘V** (disabled, "nothing copied", when the clipboard is empty). `DocumentStore.openCanvasMenu` opens the existing object menu with no parts.

### Changed
- **FE** (`document-scene.ts`): after a part is added (⌘↓ or **Add to document**), the file list loses the keyboard focus and the canvas gets it, so the arrow keys move the new part at once.

## 2026-10-27 - Find in browser puts the file in the middle of the list (0.10.34)

### Changed
- **FE** (`tree-panel.ts`): the file that Find in browser selects was scrolled only as far as needed to be visible (`block: 'nearest'`), which left it at the bottom edge of the list. It is now scrolled to the **middle** of the list (`block: 'center'`), once its row exists (its folders may still be loading; the request remembers the path in `centreOn` and the existing "keep the focused row in view" effect does it when the row appears), and also when the file is already focused but the list was scrolled away (the request scrolls explicitly: `scrollToFocused()`). Ordinary scrolling (arrow keys, selecting) is unchanged ('nearest'). A file near the end of a long list could not be put in the middle, because there were no rows below it to scroll over, so the list has **room to scroll past its last row** (a spacer of half the list's height, as in code editors). Tested in the browser with 60 files in a collapsed folder: the file sits at 0.50 of the list height after the first find, when asked again after scrolling to the top, and for files near the end and near the top of the list (before: 0.69, the end of the list).

## 2026-10-27 - Find in browser works with an API that is older than the front end (0.10.33)

### Fixed
- **FE** (`tree-panel.ts`, `app.ts`): with the new front end (0.10.32) in front of a running API that was started before `/api/library/missing` existed, the endpoint answered 405, the error was swallowed and **Find in browser did nothing** for a part whose file is in the Trash (and the parts list showed no ⚠). Now both fall back to what the older API can tell: Find in browser takes the files that the list does not show as missing, looks in the Trash (`GET /api/library/trash` has been there since 0.8.0) and still says `“x.stl” is in the Trash, inside “folder”` with the **Open Trash** button; the parts list marks the parts whose file is in the Trash. Only a file that is gone for another reason is not marked without the endpoint. Tested in the browser with the endpoint made unreachable. The front end reloads itself, the API does not: the running API on port 8100 was restarted (runtime restart endpoint) and now answers the endpoint; rule saved: restart the API after every backend change.

## 2026-10-27 - missing files: a marker in the parts list and a clearer Find in browser (0.10.32)

### Added
- **BE** (`main.py`, `tests/test_library_ops.py`): `POST /api/library/missing {paths}` answers `{missing: [...]}` with those of the library paths that are not files in the library (in the Trash, renamed or deleted outside the app, a folder, outside the library; duplicates dropped).
- **FE** (`app.ts`, `library.service.ts`, `document.store.ts`, `document-panel.ts`): parts whose file is not in the library get a yellow **⚠** in the parts list; its tooltip says where the file went: in the Trash (and in which trashed folder, "open the Trash and Put Back, and this part works again") or "not in the library (moved or deleted outside the app?)". The app asks the server for the distinct paths of the document's parts (`DocumentStore.missingPaths`) when the set of paths changes (moving a part does not count), when the number of Trash items changes and after every rename, move, trash, Put Back or Delete Immediately (`libraryTick`), debounced by 300 ms. `LibraryService` keeps the Trash items (`trashItems`, filled by `refreshTrash`) and `trashedFrom(path)` finds the item that holds a path (the file, or a folder above it; "Foo" does not match "Foo 2/...").
- **FE** (`tree-panel.ts`, `app.html`): **Find in browser** on a part whose file is missing no longer says only "is not in the library": it asks the server which files are missing, looks in the Trash and says `“d.stl” is in the Trash, inside “Other”: put it back to find it here.` (several: `N files are in the Trash ...` or `N files are not in the library (K of them in the Trash)`), with an **Open Trash** button in the notice (`openTrash` output, the app opens the Trash dialog); that notice stays 12 s and goes away when the list is re-read after a Put Back. Tested in the browser on a throwaway library: trash a folder that two parts use (the confirm bar, both parts get the ⚠ and the tooltip), Find in browser (the notice and the button), Open Trash, Put Back (the signs and the notice go), Find again (the file is found and selected). 52 frontend and 122 backend tests; the new ones: the endpoint (files, folders, outside, duplicates, trashed) and `trashedFrom`. **The installed app needs a rebuild: the endpoint is in the backend.**

## 2026-10-27 - Find in browser (0.10.31)

### Added
- **FE** (`object-menu.ts`, `document.store.ts`, `app.ts`, `app.html`, `tree-panel.ts`, `document.store.spec.ts`): **Find in browser** in the part context menu (3D view and parts list; hint "show the file in the file list"). It locates the part's file in the file list and selects it: the app clears an active filter first (the file may not match it; after a moment, because the list resets with the filter), the tree opens every folder above the file and loads them, selects the file (the file also becomes the selected file of the browser, like after a click), gives the list the keyboard focus (the row is blue) and scrolls to it (the existing "keep the focused row in view" effect, which runs again when the folder listings arrive). With several parts selected it selects all their files (each once) and focuses and scrolls to the first; a quick look is closed. The selection is held while the folders load (the logic of the cleared filter, now `holdSelection`), and a file that is not in the library any more gives the notice "“x.stl” is not in the library". The request is `DocumentStore.browserRequest` (`paths`, `seq`: asking again for the same file counts). Tested in the browser on a throwaway library with an `Archive` folder of 60 files: a part from far down the list found while the folder was collapsed (opened, selected, list scrolled from 0 to 501 px, row in view, list focused), with a filter that matched nothing (cleared, found), and with two parts selected (both files selected, focus on the first). 50 frontend tests.

## 2026-10-27 - Shift-click selects a range in the parts list (0.10.30)

### Added
- **FE** (`document-panel.ts`, `document.store.ts`, `tree-selection.ts`, `tree-selection.spec.ts`): the parts list in the document panel takes **Shift-click** like the file list and the Finder: from the last part clicked without Shift (the anchor; else the part whose numbers are shown) to the clicked part, in list order, replacing the selection; the anchor stays, so a second Shift-click changes the end of the range, also upwards; **⌘⇧-click** adds the range to the selection. The clicked part is last in the selection, which is the one shown in the position fields (`rangeEndingAt`, `DocumentStore.selectMany`). The tooltips of the rows and the hint under a multiple selection mention it. Tested in the browser with five parts: range down, shrink, range up, ⌘-click, ⌘⇧-click; unit test for the range rule (48 frontend tests).

## 2026-10-27 - after clearing the filter the selected row is blue (0.10.29)

### Changed
- **FE** (`app.ts`, `app.html`, `tree-panel.ts`): a selected row is blue only while the list has the keyboard focus (`.tree:focus`) and grey otherwise, and after clearing the filter with the ✕ button or Esc the focus was still on the button or the filter box, so the kept selection looked "pre-selected". Now `clearFilter()` gives the focus to the list (`focusTree()`, public) when there was filter text, so the selected row is blue and the arrow keys and ⏎ act on it at once. Deleting the text by hand still leaves the focus in the filter box (stealing it would break typing a new filter). The New Folder path that clears the filter no longer goes through `clearFilter()` (the new folder's rename field must keep the focus). Checked in the browser that the list is the active element after ✕ and after Esc; the colour itself could not be seen there (the test tab has no window focus, so `:focus` never matches): it follows from the existing rule `.tree:focus .focus { background: #2f6fed }`.

## 2026-10-27 - clearing the filter keeps the selected branch open (0.10.28)

### Changed
- **FE** (`tree-panel.ts`): clearing the filter used to forget the focus and the selection and show the whole library with its folders collapsed, so the file you had just picked in the filtered list was gone from view. Now, when the filter is cleared (✕, Esc, or by deleting the text) while something is selected, the tree keeps the selection and the focus, opens every folder above the selected paths (and a selected folder itself) and brings the rows into view; the selection is not pruned while the folders it is in are still being listed (`keepAfterClear`, at most 4 s). The file that is open in the app counts too: the list's own selection is reset by every change of the filter text, so when the text is deleted a character at a time, or the filter no longer matches the file, the open file gets its focus and selection back and its branch is opened. A change from one filter text to another still resets the list as before. Tested in the browser on a throwaway library: select a file in the filtered list and clear with ✕; select a folder and clear with Esc; delete the text character by character; a filter without a match and then clear.

## 2026-10-27 - info about the selected part at the bottom right (0.10.27)

### Added
- **FE** (`stl-viewer.ts`, `document-scene.ts`, `app.html`, `app.scss`): a second info line at the bottom right of the 3D view, in the same font, size, opacity and baseline as the document line at the bottom left (class `info`, `info right`): the size of the selection's box (after rotation, 1 decimal), the volume of the selected parts in cm³ and the name, e.g. `15.3 × 15.3 × 44.0 mm · 2.4 cm³ · BOLT_S8`; with several parts selected `35.3 × 15.3 × 44.0 mm · 4.9 cm³ · 2 selected` (the box of the group, the sum of the volumes). The name comes last and the line is cut with an ellipsis at 48 % of the width, so a long name does not run into the left line; nothing is shown without a selection. It follows the selection, moves, rotations and the part numbers (volume) as they load (`DocumentScene.selectionBounds()`, `selectionInfo`). Tested in the browser on a throwaway library: no selection, one, a part with a very long name, two selected, and the computed font, size, bottom and opacity are the same as the left line.

## 2026-10-27 - Center on grid centres Z as well (0.10.26)

### Changed
- **FE** (`document.store.ts`, `document-scene.ts`, `object-menu.ts`, `document.store.spec.ts`): **Center on grid** now centres a part on the grid in **all three axes**. X and Y as before (the centre of the part in the middle of the nearest 20 × 20 cell); Z, which was left alone, now puts the part's **centre** on the nearest height level of the current Grid mode (`cellCenteredPosition(position, size, zMode)`; the store gets the mode from the scene like `sizeOf`). A bolt on its side gets its axis on a level (a 15.3 mm bolt in Baseplate mode: its centre on level 6, so z = -1.65); a standing bolt (44 mm, centre 22) stays at z = 0. A centered part keeps its Z centre when it is moved: rotating it centres it again (its size changes), ⇧↑ / ⇧↓ (when every selected part is centered) and ⇧-drag step the *centre* from level to level, instead of the lowest point, so they no longer fight the centring; Alt (1 mm steps) leaves the centre; horizontal moves still hop from cell middle to cell middle and leave Z. Move to ground / Move to base are explicit and still set the height. Pasting a centered part centres it too. The menu hint says "… and Z level". Tested: unit tests for the new position (upright and lying bolt, the three grid modes, centring twice changes nothing, one undo step) and in the browser on a throwaway library with the real BOLT_S8: upright (2.345, 2.349, 0), lying (2.345, -12, -1.651), ⇧↑ twice (z 2.349, 6.349: the centre at 10 and 14), back down (-1.651), ← (x -17.655, still centred).

## 2026-10-27 - filter on several words (0.10.25)

### Added
- **BE** (`searchterms.py`, `main.py`, `tests/test_searchterms.py`), **FE** (`filter-terms.ts`, `filter-terms.spec.ts`, `app.ts`, `app.html`, `app.scss`, `tree-panel.ts`, `library.service.ts`): the filter takes **several terms**. Before, the whole text was one substring (`PANEL S2` found only names with exactly "panel s2"). Now spaces separate terms and a file or folder name matches when it contains **any** of them (so `PANEL S2` finds `BOLT FEET S2.stl`, `USB-C PANEL MOUNT_RF2 v636_WS2812B ...` and `... Amperemeter Panel.stl`); the **any / all** button in the filter box switches to *all terms* (remembered in the browser); `"two words"` in quotes is one term; `-word` leaves out names that contain it (`-"a phrase"` too); a lone `-` while typing counts for nothing, and a query with only exclusions finds nothing. `GET /api/search?q=...&mode=any|all` (default any; another value is a 422). Every term that counts is highlighted in the list (overlapping ones as one). No regex checkbox: these four rules cover the use, and a regex could be added later as `/pattern/`. The backend and frontend share the rules by copy (`searchterms.py` / `filter-terms.ts`), each with tests (5 backend, 4 frontend); tested in the browser on a throwaway library with the three example names: any, all, exclusion, phrase, lone minus. **The installed app needs a rebuild: the search is in the backend.**

## 2026-10-27 - Copy Path copies the full path (0.10.24)

### Changed
- **FE** (`tree-panel.ts`, `library.service.ts`), **BE** (`main.py`, `tests/test_library_ops.py`): the file and folder context menu has **Copy Path**, which puts the **full path on this machine** as text on the clipboard (`/Users/you/Documents/3D/RASTERFASTER/Folder/a.stl`), and **Copy Relative Path** (the path inside the library, `Folder/a.stl`). Before, Copy Path copied only the relative path, and only for one item. With several items selected the menu says Copy Paths / Copy Relative Paths and puts one path per line on the clipboard; a notice says "Path copied" / "N paths copied". The full path is the library folder plus the path: new endpoint `GET /api/library/root` (`{"root": ...}`, read once and kept by the file list). Tested in the browser on a throwaway library with the text that the menu writes captured: a file, the relative variant, a folder, and two selected items. **The installed app needs a rebuild: the new endpoint is part of the backend.**

## 2026-10-27 - a top-level folder from the header, and New Folder while a filter is active (0.10.23)

### Added
- **FE** (`app.html`, `app.ts`, `app.scss`, `tree-panel.ts`): a button in the header row of the file list (folder with a plus, next to the reload button) makes a **new folder at the top level** of the library and opens it for naming; before, a top-level folder could only be made from the context menu on the empty area under the rows, which is hard to hit when the list is long (the menu on a folder or file makes one inside / next to it).

### Fixed
- **FE** (`tree-panel.ts`, `app.html`): **New Folder with a filter active** made the folder but it did not show: the rows are the search results then and "untitled folder" matches nothing. Now the filter is cleared first (the tree emits `showAll`, the app clears the filter), like the Finder shows the new folder in its window; every folder above the new one opens, the new folder is focused and in rename mode. A failure shows the server's message ("Could not make a folder: ...") instead of a bare note. Tested in the browser on a throwaway library: the header button, and a folder made from the menu of `Folder` while the filter was `s`.

## 2026-10-27 - the close question stays a message box (0.10.22)

### Changed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): a custom dialog for the close question, with the buttons **Don't Save | Cancel | Save** in Fusion's order (a Fusion palette: a web page in a floating window), was tried and **dropped**: in Fusion 2704 the page loaded and exchanged its first message with the add-in, but the dialog did not work well in use. The close question is the message box again, as in 0.10.21: **Cancel | No | Yes** (the order and the labels of `ui.messageBox` cannot be changed), with the same flow: Yes cancels the close, opens the Save Local Copy dialog and closes the document again afterwards, No lets Fusion close it, Cancel keeps it open. Nothing else changed; the palette code, its page and its tests are removed.

## 2026-10-27 - the "Save as" line of the Save dialog has two rows (0.10.21)

### Fixed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): the "Save as" line was one row and cut off long text (`BILOfi Additional_v4.f3d (latest on disk: v3)   1 o`); it has two rows now, so the note "N older to VERSIONS" is readable.
- Not possible: a blue default button. Fusion's `Command` offers only the text of the buttons (`okButtonText`, `cancelButtonText`) and their visibility (`isOKButtonVisible`), no style or default-button property; a custom HTML palette would be needed, and would lose the native look. The close flow was confirmed to work in Fusion (the question with Yes / No / Cancel, the Save dialog, closing again afterwards).

## 2026-10-27 - the close reminder cancels the close, shows the real Save dialog and closes again (0.10.20)

### Changed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): the command log (0.10.19) showed that closing a document runs the command `CloseDocumentCommand`, and `ui.commandStarting` can cancel a command (`isCanceled`). Now, when that command starts for a document with changes without an up-to-date local copy, a question appears with three buttons: **Yes** cancels the close and, a moment later (a custom event, `rasterfaster_localf3d_open_dialog`), opens the real **Save Local Copy dialog** for the document, where the settings can be checked in peace; when the copy has been written the document is closed again (`CloseDocumentCommand` is executed once more; this time the copy is up to date, so there is no question and Fusion's own "Unsaved changes" dialog follows as usual); **Cancel** in the Save dialog leaves the document open; **No** lets Fusion close it (and the `documentClosing` hook does not ask again within a minute); **Cancel** in the question keeps the document open. This gives a working Cancel, which the `documentClosing` event could not (it can only cancel a save). The `documentClosing` hook stays for the other ways a document is closed (quitting Fusion, say), with the old question: Yes saves at once with the remembered settings. Nothing waits for input in a handler. Not seen in Fusion yet: whether the Save dialog opens after the cancelled close, and that the document is closed again afterwards.

## 2026-10-27 - the close reminder no longer waits for a dialog (0.10.19)

### Fixed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): 0.10.18 opened the Save Local Copy dialog from the `documentClosing` handler and waited in a loop until it was finished. During that event Fusion ignores clicks and keys in any window other than a message box (every click beeped, Escape did nothing), so the add-in waited for ever and Fusion had to be force-quit. The waiting loop, the hidden "closing" state and the changes in the Save dialog for it are removed. The reminder is back to a question (a message box, which does work inside the event): Yes saves at once with the remembered settings of the Save dialog, never over another file; the question now shows the file name, the folder and how many older files will move to VERSIONS, and says to press No and use Save Local Copy first when the name or options must change. Nothing in the add-in waits for input in a handler any more; the only wait left is the fixed 1.5 s of the "Saved" notice.

### Added
- **Tool**: a diagnostic, off by default: with `"log_commands": true` in `localf3d.json` every command that starts is written to `commands.log` next to the add-in (`ui.commandStarting`). `commandStarting` can cancel a command (`isCanceled`), so if closing a document is a command, the add-in could cancel it, show the real Save Local Copy dialog in peace and close the document afterwards, with a working Cancel. The id of that command is what is needed.
- **Docs** (`fusion-addin/DEVELOPING.md`): the lesson, in a section on events (never wait for input in an event handler: during `documentClosing` only a message box takes input).

## 2026-10-27 - Yes in the close reminder opens the Save Local Copy dialog (0.10.18)

### Changed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`; replaced in 0.10.19, it hung Fusion): *Yes* in the question that appears when a document is closed with changes that have no local copy now opened the **Save Local Copy dialog** (file name, versioning, VERSIONS, reminder) for the closing document, so the settings can be checked; OK saves and then the document closes. Because the document is already closing, the handler starts the command and keeps Fusion's events going (`adsk.doEvents()` in a loop) until the dialog is finished, and the save runs at once (`save_now`: progress dialog, no custom event: the document would be gone by then). Cancel in that dialog closes the document without a copy (the API cannot keep it open). If the dialog does not appear within 3 seconds, the copy is saved at once with the remembered settings, as before. The Save dialog and its preview act on the closing document (`current_design`, `current_document`). Not seen in Fusion yet: whether Fusion lets a command dialog run during `documentClosing`.

## 2026-10-27 - a reminder to save a local copy when a document is closed (0.10.17)

### Added
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): the add-in listens to Fusion's `documentClosing` event (it fires at the very start of a document being closed, probably also for each open document when Fusion is quit). When the closing document has changes without an up-to-date local copy, a question appears: *Save a local copy before it closes?* (Yes: saved now, with the file name, versioning and VERSIONS settings of the Save dialog, but never over another file: a taken name gets the next version; No: it closes). "Changes" are judged by the revision ids of all components (`Component.revisionId`), kept when a document is saved to or opened from a local file: Fusion's own modified flag is true for any document that is not saved in the cloud, so it alone would nag after every save; a cloud document that was never saved locally uses Fusion's modified flag; an empty document never asks. The Save Local Copy dialog has a checkbox **Remind me to save a local copy when closing** (on by default, remembered). Calls checked in Fusion with a probe (adding and removing the handler, the fingerprint, the content check); the question itself has not been seen yet.
- Limit: there is no *Cancel*. The API lets an add-in cancel only a document **save** (`isOperationCancelled` is "only supported for the documentSaving event"), not a close, so the add-in cannot keep the document open. If the local copy fails, the message says that the document will close without one.
- Refactor: the save (export, hierarchy file, moving older versions, remembering the file) is one function, `perform_save`, used by the Save dialog and by the close reminder. 31 tool tests (the decision when closing loses work).

## 2026-10-27 - search by the hierarchy's names, compare versions, the unversioned original moves too (0.10.16)

### Added
- **Tool** (`scripts/f3dsearch.py`): a design that has a hierarchy file is searched by its component and body names only (clean: no sketch names, expressions or other strings of the binary); designs without one are searched as before; `search --raw` always includes every string of the `.f3d`. `list` marks designs with a hierarchy.
- **Tool** (`scripts/f3dsearch.py`): `diff DESIGN` compares the two newest versions that have a hierarchy file, `diff FROM TO` two named files (`diff RF14_v6 RF14_v7`): components and bodies **added**, **removed** and **moved** (the same name, now in another component), with the totals; `--limit N` lines per section. Tested on synthetic trees (added, removed, moved, no difference) and the command on two and on one version.

### Fixed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): with *Move older versions to VERSIONS* ticked, the first versioned save of a design (`BILOfix_v1.f3d`) now also moves the unversioned original (`BILOfix.f3d`, and its hierarchy file) into VERSIONS; before, the file without a version stayed and the folder held two files of one design. The "Save as" line counts it. A design whose name only starts the same (`BILOfix Additional`) is left alone, and a name that is taken in VERSIONS gets ` (2)`.
- `diff` says that a version that was moved to VERSIONS is only indexed when that folder is given to `index`.

## 2026-10-27 - the hierarchy of every saved design, as a sidecar in .meta (0.10.15)

### Added
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): Save Local Copy writes the hierarchy of the design (components, sub-components and the bodies in each; mesh bodies marked) as `.meta/<file name>.tree.json` next to the `.f3d` (`RF14_v6.f3d` has `.meta/RF14_v6.tree.json`): one sidecar per saved file, so every version has its own; when an older version moves to VERSIONS its sidecar moves to `VERSIONS/.meta/`. The notice says how many components and bodies it holds. **Open Local File** writes the sidecar too when the file has none (or an older one): opening gives the whole tree for free. A failure writing the sidecar never fails the save. The tree comes from Fusion's API (`component.occurrences`, `bRepBodies`, `meshBodies`), so it is the real structure.
- **Tool** (`scripts/f3dsearch.py`): `index` reads the sidecars (a change of only the sidecar does not make it read the big `.f3d` again); `search` prints where a name is (`NERO   in 14.2.NERO_BIANCO_CONTROL (+1 more places)`); new `tree DESIGN [--bodies] [--depth N] [--limit N]` prints the hierarchy as a tree, taken from the newest version that has a sidecar, and says how to get one when none has. 26 tool tests (the tree walk on fake components, the sidecar and its move, places, search output, the tree command).
- Existing files have no sidecar until they are saved again with the add-in or opened with Open Local File. `.meta` starts with a dot: iCloud Drive probably does not sync such folders to another Mac (not checked); `META_DIR` in the add-in and `metaDirName` in `f3dsearch.py` are the places to change.

## 2026-10-27 - move older versions to a VERSIONS folder (0.10.14)

### Added
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): the Save Local Copy dialog has a checkbox **Move older versions to VERSIONS** (at the bottom, remembered, only enabled with *Add version*). When the new `<name>_v<N>.f3d` has been written, the other versions of that design in the folder (`<name>_v<N>.f3d` and `<name> v<N>.f3d`; from 0.10.16 also the unversioned `<name>.f3d`) move into `<folder>/VERSIONS/` (nothing there is overwritten: a taken name gets ` (2)`); the move happens only after the new file is safely on disk and the notice says how many moved. The version number counts the files in VERSIONS too, so numbering never restarts; the "Save as" line says how many older versions will move; a design opened from VERSIONS saves next to that folder.
- **Tool** (`scripts/f3dsearch.py`): `index` skips a subfolder called `VERSIONS` and forgets what was in it, so searches only see the latest versions. To search the old versions give that folder itself: `f3dsearch.py index ~/Documents/FUSION360/VERSIONS` (it is not remembered: the next plain `index` drops it again). Tests for the move, the numbering and the skipped folder (21 tool tests).

## 2026-10-26 - the progress dialog opens as soon as you press Save (0.10.13)

### Fixed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): the progress dialog only appeared when the file was already written, because the export started inside the click handler before Fusion had drawn the dialog (`adsk.doEvents` was not enough). Now the handler shows the dialog and returns; a short thread waits 0.4 s and fires a custom event (`app.fireCustomEvent`, the one API call that may be made from another thread), and the export runs in that event's handler, on Fusion's main thread. Checked in Fusion with a probe: an event fired from a thread after 0.4 s was handled on the main thread. The dialog during a real save has not been seen yet. The event is registered in `run` and removed in `stop`.
- **Docs** (`fusion-addin/DEVELOPING.md`): a section on the trick (show a dialog, then start a long job from a custom event).

## 2026-10-26 - no OK to click after a save; the document gets the file's name (0.10.12)

### Changed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): after Save Local Copy the progress dialog turns into a notice ("Saved RF14_v4.f3d, 283 MB in 5 s, folder"), stays for 2.5 s and closes by itself, instead of a message box with an OK button; the line is also written to Fusion's Text Commands window (`app.log`). The API has no toast class (the only notification setting is for Autodesk 360), so the progress dialog is used as one.
- **Tool**: a document that is not saved in the cloud (opened with Open Local File) gets the name of its file as its Fusion document name, on opening and after each Save Local Copy (`RF14_v3` becomes `RF14_v4` in the tab). Fusion only lets an add-in set the name of a document that has never been saved in the cloud, so a document that lives in the cloud keeps its cloud name (its save dialog above still counts up in the add-in: the default name follows the last file saved). Not yet seen in Fusion.

## 2026-10-26 - Save Local Copy shows a dialog while it writes (0.10.11)

### Changed
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`): while the export runs a progress dialog shows the file name, "Fusion does not respond until the file is saved" and how long the last save took (kept in `localf3d.json`); when it is done a message shows the file, its folder, size and time. The bar itself stays empty: the export blocks Fusion's main thread, so a dialog cannot be updated meanwhile (Fusion refuses a bar with minimum = maximum, and the API has no progress callback for an export). `ProgressDialog.show`, `adsk.doEvents` and `hide` were checked in Fusion with a throwaway dialog; the dialog during a real save has not been seen yet.

## 2026-10-26 - f3dsearch shows each design once (0.10.10)

### Changed
- **Tool** (`scripts/f3dsearch.py`, `scripts/test_f3dsearch.py`): files that are versions or copies of one design are grouped (`RF14_v3`, `RF14 v4`, `RF14` and the Fusion cache's `_RF14` are the design `rf14`; a version is a number, so v10 is newer than v2; without versions the most recently changed file wins). `search` shows, per design, only the newest version that has a match, and a note says how many older versions with a match were hidden, and, when older versions have matching names the shown one lacks (a component that was removed), how many and an example. If the newest version has no match at all, the newest one that has is shown and the note says so. `--all-versions` lists every file; `list` shows the newest version per design with `(+N older)` (also `--all-versions`). Tested on synthetic indexes and on the real files: `RF14_v3` has 7 NERO BIANCO names, and the note shows that `12.15.NERO_BIANCO_REMOTE` exists only in the older RF14 versions.
- Known limit: a design is grouped by its file name, so the cache's `_RF6 (models o.a` (the name is cut at the dot) is not grouped with the export `RF6 (models o.a. REV ALARM)`.

## 2026-10-26 - version bump to test removing and adding the Fusion add-in again (0.10.9)

### Changed
- **Tool**: version 0.10.9, to see whether removing the add-in from Scripts and Add-Ins (unlink icon) and adding it again with + shows the new version in the Version column without restarting Fusion. No other change.

## 2026-10-26 - version bump to test the Fusion add-in reload (0.10.8)

### Changed
- **Tool**: version 0.10.8, to see whether switching the add-in off and on in Fusion's Scripts and Add-Ins reloads the manifest (the Version column and the Save Local Copy dialog's "Add-in" line). No other change. Result of the first test with 0.10.7: Fusion showed the new version only after a restart of Fusion. With 0.10.8: switching the add-in off and on did not update the Version column.

## 2026-10-26 - the Fusion add-in has the app's version (0.10.7)

### Added
- **Tool** (`frontend/3d-tool/scripts/version-metadata.mjs`, `fusion-addin/AddInRasterfasterLocalF3D/`): the add-in's manifest `version` follows the Rasterfaster app's: `npm run bump:version -- X.Y.Z` writes it next to `package.json`, `build-info.ts` and the service worker's `appData`, so Fusion's Scripts and Add-Ins list shows the same number. The Save Local Copy dialog shows the version on an "Add-in" line (a quick way to see that Fusion loaded the latest file).

## 2026-10-26 - icons for the Fusion add-in commands (0.10.7)

### Added
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/resources/`, `fusion-addin/make_icons.py`): icons for Save Local Copy, Open Local File and Local Folder. Fusion only draws a promoted command as a button in the toolbar when it has an icon; without one the commands stayed hidden in the Add-Ins dropdown (and the dropdown has no "Pin to Toolbar" menu). The PNGs (16, 32, 64 px and @2x) are drawn by `make_icons.py` (Pillow). Fusion's acceptance of the icon folders was checked with a throwaway command; the buttons themselves have not been looked at in Fusion yet.
- **Docs** (`fusion-addin/README.md`, `fusion-addin/DEVELOPING.md`): a command needs an icon to show as a toolbar button; with the icons (and after a restart of Fusion) the commands are also found by the S command search.

## 2026-10-26 - versions in Save Local Copy (0.10.6)

### Added
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`, `fusion-addin/test_addin.py`): the Save Local Copy dialog has an **Add version (v<N>)** checkbox (on by default, remembered in `localf3d.json`) and a live **Save as** line. With it ticked the file is `<name>_v<N>.f3d`, where N is one above the highest `<name>_v<N>.f3d` (or `<name> v<N>.f3d`) already in the folder, so every save is a new file and nothing is overwritten; `RF14_v2` and `RF14 v4` both count as versions of `RF14`. Without it the name is used as it is and an existing file is replaced after a question. Tested with stand-ins for Fusion's modules (naming, versions on disk, preview text); the dialog itself has not been run in Fusion yet.

## 2026-10-26 - a Fusion 360 add-in for local .f3d files (0.10.5)

### Added
- **Tool** (`fusion-addin/AddInRasterfasterLocalF3D/`, added in Fusion with + from its folder; a copy or link in Fusion's AddIns folder made Fusion list it twice): a Fusion 360 add-in for working with local `.f3d` files instead of the cloud (Personal Use allows 10 active cloud documents). Three buttons in the Add-Ins panel: **Save Local Copy** (exports the open design as `<name>.f3d`, without Fusion's ` v4` version suffix, into the local folder; a hidden temporary file is moved over the old copy so a failed export never damages it; a document opened from a file saves back to that file), **Open Local File** (imports a `.f3d` as a new, unsaved document, never in the cloud unless you save it there) and **Local Folder** (default `~/Documents/FUSION360`, kept in `localf3d.json`). The API calls were checked against Fusion 2704.1.53 with a read-only script; the add-in itself has not been run in Fusion yet.

## 2026-10-26 - f3dsearch: find components inside Fusion 360 files (0.10.4)

### Added
- **Tool** (`scripts/f3dsearch.py`, `scripts/requirements-f3dsearch.txt`, `scripts/test_f3dsearch.py`): a command-line tool that searches the component and body names inside Fusion 360 designs (`.f3d`) without opening Fusion. An `.f3d` is a zip whose entries are zstd-compressed (method 93, which Python's `zipfile` cannot read); the names are UTF-16 text in the design's `BulkStream.dat` (`Design1/` in older files, `FusionDesignSegmentType1/` in newer ones). `index` reads the Fusion cache (`~/Library/Application Support/Autodesk/Autodesk Fusion 360/<id>/W.login/F`) and any folders of exported `.f3d` files you give it (remembered), only files that are new or changed; `search WORD...` lists the components whose name has every word, per design; `list` shows what is indexed. The index is `~/Library/Application Support/Rasterfaster/f3d-index.json`. On this Mac: 12 cached designs, 6.5 GB read in about 15 s, a search takes 0.03 s. Tested with synthetic files (zstd and stored entries, both stream names, a name split between two read chunks, incremental indexing). The names are extracted as text, not read by a real parser of Fusion's format, and a cached design can be older than the cloud version.

## 2026-10-26 - build-app.sh installs by default (0.10.3)

### Changed
- `scripts/build-app.sh` copies the app to /Applications by default; `--no-install` only builds it (`--install` is still accepted). README and handoff updated.

## 2026-10-26 - M for Move to… (0.10.3)

### Added
- **FE** (`document-scene.ts`, `object-menu.ts`, `document-panel.ts`): **M** starts Move to… for the selected parts (a corner onto a corner of another part), like the part menu item, which now shows the key. It does nothing when there is no other part to move onto. Works on the stage and from the object list.

## 2026-10-26 - V from the object list, V shown in the part menu (0.10.2)

### Fixed
- **FE** (`document-panel.ts`): V (dim / show normally) and the other stage shortcuts did nothing after a click in the object list in the right panel, because its rows could not take keyboard focus. The list is now focusable; the stage's own key handler (on an ancestor of the panel) does the rest.

### Changed
- **FE** (`object-menu.ts`): the Dim / Show normally item in the part menu shows its key, **V**, at the right edge like the other shortcuts.

## 2026-10-26 - Shift+↓ on a part that sits a hair above a level (0.10.1)

### Fixed
- **FE** (`z-levels.ts`, `z-levels.spec.ts`): Shift+↑/↓ (and PageUp/PageDown) jump to the next Z level, but a part at 38.005 mm (an imported part a few thousandths off the grid) was "one step" from level 38, a move of 0.005 mm that rounds to nothing, so Shift+↓ seemed dead while Shift+⌥+↓ (1 mm) worked. A height within 0.02 mm of a level now counts as on it, so the step goes to the next level (38.005 down is 34, up is 42).

## 2026-10-26 - organise the library: drag and drop, New Folder, Duplicate (0.10.0)

### Added
- **BE** (`library_ops.py`, `main.py`, `tests/test_library_ops.py`): `POST /api/library/move {paths, targetDir}` (`?dryRun=true`) moves files and directories into one directory with the same rules as rename (a file's first move is backed up, the registry follows, documents and versions are rewritten, a bad or colliding item stops the whole batch, a folder cannot go into itself); `POST /api/library/new-folder {parent, name}`; `POST /api/library/duplicate {path}` (`name copy.stl`, `name copy 2.stl`..., not in the registry); `POST /api/library/reveal {path}` (`open -R`, macOS only). Rename and move now share one code path (`relocate`); the log gets `move-file`, `move-directory`, `new-folder`, `duplicate-file`.
- **FE** (`tree-panel.ts`, `library.service.ts`, `app.ts`, `app.html`): drag the selection onto a folder (highlighted; a closed folder opens after 0.7 s) or onto a file (its folder) or the empty area (the library root) to move it; the documents follow and a message says what changed. The context menu gets **New Folder** (also on the empty area; the new folder opens in rename mode), **Duplicate**, **Reveal in Finder** and **Copy Path**, with separators. Tested in the browser on a throwaway library: drag onto a folder (original backed up, file moved), Duplicate, drop on the root, New Folder from the empty area.
- Not built yet from phase 2b: a **Move to…** folder picker (drag and drop covers moving for now).

## 2026-10-26 - add several files at once (0.9.1)

### Added
- **FE** (`tree-panel.ts`, `document-scene.ts`, `document.store.ts`, `stl-viewer.ts`, `app.ts`, `app.html`): with several files selected in the file list, **⌘↓**, the **＋ Add N files to document** button and the new **Add N Files to Document** item in the file context menu add all of them as parts in one go (next free slot along +X each, colours cycle, all new parts selected, one undo step). The context menu also has **Add to Document** (⌘↓) for a single file; it is greyed out on a folder. Folders in a selection are skipped.
- **FE** (`object-menu.ts`): the Dim item in the part menu shows its shortcut, **V**.

## 2026-10-26 - selecting several items in the file list (0.9.0)

### Added
- **FE** (`tree-panel.ts`, `tree-selection.ts`, `tree-selection.spec.ts`, `app.ts`, `app.html`, `library.service.ts`): a Finder-style selection in the file list: ⌘-click toggles a row, Shift-click selects the range from the anchor, Shift+↑/↓ extends, ⌘A selects all visible rows, Esc goes back to the focused row (and closes the context menu first); a plain click or plain arrows select one row. Multi-selected rows are highlighted, right-click inside the selection keeps it, and the context menu says "Move N Items to Trash" with Rename greyed out; Rename (Enter/F2) and the slow-click rename need exactly one row. Move to Trash (⌘⌫, menu) acts on the selection: a folder and selected things inside it count as the folder; one confirm when documents use any of it, one Undo for the whole batch ("Moved 3 items to the Trash" puts all back). The selection follows renames and is pruned when rows disappear. The rules (range, toggle, nested folders, pruning) are pure functions with a spec.
- **BE** (`library_ops.py`, `main.py`, `tests/test_library_ops.py`): `POST /api/library/trash-batch {paths}` (`?dryRun=true`): collapses nested paths and duplicates, checks every item first (a bad item moves nothing), moves the rest under one `batchId` (stored in the log entries and the Trash items) and returns `{batchId, results, failed}`; the dry run sums the documents that use the items. Tested in the browser on a throwaway library: ⌘-click, Shift-click, Shift+arrows, ⌘A, Esc, the confirm for used files (with plural wording), moving two items and undoing both, the menu on a selection, and a folder plus its child (only the folder is moved).

## 2026-10-26 - the Trash: delete like the Finder (0.8.0)

### Added
- **BE** (`library_ops.py`, `main.py`, `tests/test_library_ops.py`): `POST /api/library/trash` (`?dryRun=true` reports the documents that use the item), `GET /api/library/trash`, `POST /api/library/trash/{id}/put-back[?onConflict=rename]`, `DELETE /api/library/trash/{id}` (Delete Immediately), `DELETE /api/library/trash` (Empty Trash). Items move to `<backup>/_TRASH/<id>/<name>` with an index entry (original path, kind, time, size and the registry entries of renamed files, which come back with Put Back); Put Back makes missing folders again and answers 409 when the old place is taken (`onConflict=rename` restores as `name (restored).stl`); documents are not rewritten, so their parts work again after Put Back; every step is logged.
- **FE** (`tree-panel.ts`, `trash-dialog.ts`, `library.service.ts`, `app.ts`, `app.html`, `app.scss`): **Move to Trash** in the row's context menu and on **⌘⌫** (no question unless documents use the item), an **Undo** bar after each move, a **🗑 Trash** button under the file list with the item count, and a Trash dialog (Put Back, Put back as "(restored)", Delete Immediately, Empty Trash with a second question). Tested in the browser on a throwaway library: unused file goes straight to the Trash with Undo, a used file asks first, a directory, Put Back into a taken place, Delete Immediately; 103 backend tests.

## 2026-10-26 - a slow second click renames, like the Finder (0.7.4)

### Added
- **FE** (`tree-panel.ts`): clicking a row that is already selected (the list had keyboard focus, plain click, more than 500 ms after the previous click on it) starts the rename after 400 ms, unless a double-click, another click or a key press comes first; a double-click still adds the file to the document. For a folder the first click still selects and opens or closes it, a slow second click on its name renames it without toggling it, and its arrow always toggles. Checked in the browser: select-only click does not edit, a slow second click edits (file and folder, the folder stays open), a double-click on a selected file adds it and does not edit.

## 2026-10-26 - the folder stays open after a rename in the filtered list (0.7.3)

### Fixed
- **FE** (`tree-panel.ts`): with a filter active, a rename refreshed the search results and every refresh forgot which folders were open (and the focused row), so the folder of the renamed file collapsed. The open folders and the focus are now only forgotten when the filter text itself changes; refreshing the results of the same filter keeps them. Checked on a throwaway library with the filter `GOOD`: the folder stayed expanded and listed the new name.

## 2026-10-26 - Enter renames, like the Finder (0.7.2)

### Changed
- **FE** (`tree-panel.ts`, `quick-look.ts`): Enter on a focused row in the file list starts the rename (file or directory); Enter again without typing, or Esc, cancels; Enter after typing saves. Enter no longer adds the file to the document (⌘↓, the button and a double-click still do). F2 still works. The context menu shows the key as ↵; the quick look footer no longer mentions Enter.

## 2026-10-26 - rename: stale rows no longer fail with "not found" (0.7.1)

### Fixed
- **FE** (`tree-panel.ts`): renaming a row whose name was out of date failed with "not found". The server side was fine (the same rename as a dry run on the real library succeeds); the list had sent a path that no longer existed. The list was only partly refreshed after a rename (`reload()` re-read the root and the folders opened while browsing, not the folders opened while a filter was active), and the listings below a renamed directory kept the old directory's name. Now `reload()` re-reads every folder that was listed, a rename drops the listings of the old directory name and lists the open folders under their new names, and the filter's open folders follow a rename too.
- **FE** (`tree-panel.ts`): before the rename field opens, the folder the row is in is listed; if the file is no longer there (renamed or moved outside the tool), the list is refreshed and a note says so. A 404 from the server is handled the same way, instead of leaving an error under the field. Checked by moving a file on disk behind the app's back and pressing F2 on its old row.

## 2026-10-26 - file management phase 1: rename with a first-time backup (0.7.0)

### Added
- **BE** (`library_ops.py`, `main.py`, `appconfig.py`, `tests/test_library_ops.py`, `tests/test_appconfig.py`): `POST /api/library/rename` (`?dryRun=true`). A first rename of a file copies the original to `<backup>/<library folder name>/<old relative path>` (size verified, never overwrites a backup, a failed backup aborts the rename); a registry in `<backup>/.rasterfaster/registry.json` follows the file, so later renames are not backed up again; directory renames copy nothing; all renames are logged (`log.json`, pending then done/failed). Document items and version snapshots that use the file (or sit below the directory) get the new path, and labels equal to the old file name follow it; a failed document update puts the file back. Name rules: not empty, no leading dot, no `/ \ :`, `.stl` kept, collisions give 409, nothing outside the library. Backup folder: `RF_BACKUP`, `backupRoot` in `config.json`, default `~/Documents/3D_BACKUP`.
- **FE** (`tree-panel.ts`, `library.service.ts`, `app.ts`, `app.html`, `document.store.ts`): right-click context menu on file list rows with **Rename…** (F2), in-place rename field with the reason shown on errors, the tree keeps open folders and focus, the selection and remembered file follow, open documents reload, and a notice says where the original was kept. Tested in the browser on a throwaway library: file rename (backup in the mirrored hierarchy), second rename (no new backup), collision, directory rename, and the documents' paths and labels.

### Fixed
- **FE** (`tree-panel.ts`): the tree's output was called `select`, which is also a DOM event name: selecting the text in the rename field fired it and put an event object into the app's selection. It is now `fileSelected`.

## 2026-10-26 - silhouette edges for curved walls, behind a setting (0.6.0)

### Added
- **FE** (`silhouette.ts`, `model-render.ts`, `document-scene.ts`, `quick-look.ts`, `stl-viewer.ts`, `silhouette.spec.ts`): in the hidden-line views cylinders, cones and tapered feet had no side lines: `EdgesGeometry(geometry, 25)` only draws edges where triangles bend by more than 25 degrees, and the facets of a curved wall bend by about 2.5 degrees. `buildSilhouetteGeometry` collects the smooth edges (0.5 to 25 degrees) with both triangle normals; a vertex shader draws one only while one triangle faces the camera and the other faces away (constant direction for the orthographic camera, per edge for the perspective one). Works for dimmed parts too (faint, in their draw order). The shared crease angle is `creaseDegrees` (25). The feature is isolated in `silhouette.ts` and behind the **Silhouette edges** item of the view cube's right-click menu (default on, stored as `rasterfaster.silhouetteEdges`), so the old look is one click away. Checked on `spacers_RF1 v236_20.stl` in the quick look (rings only with the setting off, rings plus side contour with it on), in the main view, and the menu toggle redraws at once; unit tests for the edge selection (cylinder: one smooth edge per segment, box: none).

## 2026-10-26 - muted parts hide their own back edges (0.5.3)

### Changed
- **FE** (`model-render.ts`): in the hidden-line views (Hidden lines removed / dashed) a muted (dimmed) part now hides its own back edges: it is drawn after everything else with a depth-only fill (no colour), so the fill only hides edges drawn later, that is its own back edges, and what lies behind the ghost stays visible. Each ghost gets its own draw order, so ghosts do not hide each other's edges (a later ghost's edges can still be hidden by an earlier ghost's fill). Hidden dashed mode shows the part's own hidden edges dashed. Checked in the browser on a throwaway document with a muted part and parts behind it (edge opacity raised for the check, document deleted afterwards).

## 2026-10-26 - README: the build and release flow

### Changed
- **README**: "Shipping a change (the flow)" under the Rasterfaster Server.app section (test, bump version and changelog, `scripts/build-app.sh --install`, restart the API, update the PWA, commit); the top of the README points to the app for using it and keeps the two dev processes for developing.

## 2026-10-26 - toolbar file name removed (0.5.2)

### Removed
- **FE** (`app.html`, `app.scss`): the selected library file's path in the toolbar (the `.name` span, "Select an .stl file"): the tree, quick look and the document list already show it.

## 2026-10-26 - only the Assembly 3MF is left (0.5.1)

### Removed
- **FE** (`document-panel.ts`): the **Print plate** and **Fusion** export buttons. The export row is now Assembly, Blender and SVG.
- **BE** (`export3mf.py`, `main.py`, `tests/test_export3mf.py`): the `print` and `fusion` layouts and their logic (`place_print`, the `layout` parameter of `GET /api/documents/{id}/export.3mf`, the plate-packing constants and their tests). The 3MF is now always the assembly, named `<name>-assembly.3mf`; `bed` still sets the plate size it is centred on.
- **README**: the "Known issues" note about the 3MF problem in Bambu Studio (the assembly 3MF imports fine) and the layout descriptions.

## 2026-10-26 - version in the document file name

### Changed
- **BE** (`main.py`, `tests/test_api.py`): the saved document file is named `<name>-v<n>.rasterfaster.json`, with `-edited` added when the working copy is ahead of the newest version (no suffix before the first version).

## 2026-10-26 - save a document as a file, restore it (0.5.0)

### Added
- **BE** (`main.py`, `versions.py`, `tests/test_api.py`): `GET /api/documents/{id}/export.rasterfaster` (one JSON file: the document and all its versions, `format: rasterfaster-document`) and `POST /api/documents/import[?onConflict=replace|copy]`: restores the document with its id and history; an existing id gives 409 unless `replace` (working copy and history replaced) or `copy` (new id). Invalid files (wrong format or version, bad id, duplicate version numbers) give 422.
- **FE** (`document-panel.ts`, `document.store.ts`, `document.api.ts`): "Document file" row with **Save file** and **Open file…** and an inline Replace / Import as copy / Cancel choice when the id exists. The restored document is opened; the two-window sync shows it in other windows. Tested against a throwaway API: delete a document with 2 versions and a working copy ahead of v2, import the file (same id, 3 parts, versions 2 and 1, changes since v2 kept), importing again asks, copy gives a second document, a damaged file is rejected, and replacing a document that was open in a second window updated that window. Version 0.5.0.

## 2026-10-26 - document versions v1, v2, ... (0.4.0)

### Added
- **BE** (`versions.py`, `main.py`, `tests/test_api.py`): immutable numbered snapshots of a document in `documents/<id>.versions/v<n>.json`. `POST /api/documents/{id}/versions` snapshots the working copy as the next version (no new one when nothing changed), `GET .../versions` lists them (newest first), `GET .../versions/{n}` reads one, `POST .../versions/{n}/promote` makes an old version the working copy and the new latest. Documents report `version` and `changedSinceVersion`; deleting a document deletes its versions.
- **FE** (`document.store.ts`, `document.api.ts`, `versions-dialog.ts`, `document-panel.ts`, `app.ts`, `app.html`, `app.scss`): a version pill next to the document name (`v3`, `v3 •` with changes since), ⌘S saves a new version, a versions dialog (view read-only, promote, back to the working copy) and a blue "Viewing vN (read-only)" bar; the store ignores edits and autosave while an older version is shown. Tested against a throwaway API: save v1, change, ⌘S gives v2, view v1 (read-only, name field disabled, working copy untouched on the server), promote gives v3 with v1's content. Version 0.4.0.

## 2026-10-26 - two windows on one document no longer overwrite each other (0.3.4)

### Added
- **BE** (`main.py`, `tests/test_api.py`): `PUT /api/documents/{id}?baseModified=<modified>` refuses with 409 (and the current document in `detail.current`) when the stored document is newer than the client's base; writes are serialised with a lock. `/api/health` now also returns `documents`, the newest modification time of any document. Without `baseModified` nothing changes.
- **FE** (`document.store.ts`, `document.api.ts`, `api-status.ts`, `app.ts`, `app.html`, `app.scss`): the store remembers the `modified` time it is based on and sends it with every save. When the health stamp changes, `checkRemote()` reloads the open document if another window saved it (notice "Updated from another window"), or, with unsaved local edits (or on a 409), shows a banner to load the other version or keep mine. Tested with two windows against a throwaway API: silent reload, conflict banner, keep mine (saved) and load theirs (saved state, other version shown). Version 0.3.4.

## 2026-10-26 - adding a part closes the quick look (0.3.3)

### Changed
- **FE** (`app.ts`, `tree-panel.ts`, `quick-look.ts`): every way of adding a part to the document (＋ Add to document, ⌘↓, Enter, double-click) closes the quick look popover; the "Added to document" flash is gone. Checked in the browser with a throwaway document (deleted afterwards).

## 2026-10-26 - quick look: always inside the window, solid view lit (0.3.2)

### Fixed
- **FE** (`quick-look.ts`): the quick look card is never larger than the free space in the window, however big the remembered size is (it keeps 12 px from the edges, shifts left on very small windows and follows window resizes); the remembered size itself is kept and applies again when the window is big enough. The corner handle therefore always stays reachable. Checked with a stored size of 3000x2500 and windows down to 480x360.
- **FE** (`quick-look.ts`): the solid view in the quick look was black because its scene had no lights. It now has an ambient light and a key light that follows the camera, so details show whichever way you orbit.

## 2026-10-26 - no more Preview mode (0.3.0, quick look size remembered in 0.3.1)

### Changed
- **FE** (`app.html`, `app.ts`, `quick-look.ts`): the Preview / Document switch is gone; the app is always the document. A file is looked at with the Space quick look, which now has its own view-mode switch (Solid, Wireframe, Hidden removed, Hidden dashed; stored as `rasterfaster.quickLookMode`) and can be resized by dragging its bottom-right corner (the size is remembered in local storage as `rasterfaster.quickLookSize`). Selecting a file in the tree no longer loads it into the 3D view. The old Preview code paths in `stl-viewer.ts` are unused and still there (to be removed later).

## 2026-10-26 - the API lives and dies with the PWA

### Changed
- **BE** (`app.py`, `requirements-app.txt`, `rasterfaster.spec`, `tests/test_appconfig.py`): Rasterfaster Server starts the API, opens the PWA and watches it: once the PWA window is closed (or the PWA quits) for 6 seconds the API stops, the PWA app is quit and the server app ends; it has no Dock icon in between. Without an installed PWA (or if it never opens) it keeps a Dock icon with Quit. `PwaWatch` holds the decision logic (tested with a fake clock); the window check uses Quartz (`pyobjc-framework-Quartz`).
- A launchd background service was tried and dropped: the backend should only run while the app is open.

## 2026-10-26 - Rasterfaster Server: the PWA is the UI

### Changed
- **BE** (`app.py`, `rasterfaster.spec`, `scripts/build-app.sh`, `tests/test_appconfig.py`): the packaged app is now **Rasterfaster Server.app**: it starts the API, shows a Dock icon (reopen opens the PWA, Quit stops the API) and opens the Rasterfaster PWA installed from the same address (found in `~/Applications/Chrome Apps.localized`), or the address in Chrome. The native pywebview window is removed (it ran in private mode, so localStorage was wiped on every start and no document showed): `pywebview` and its folder dialog are gone, `requirements-app.txt` now needs `pyobjc-framework-Cocoa` for the Dock icon; a missing library folder is set in `config.json` (see README).

## 2026-10-26 - Rasterfaster.app

### Added
- **BE** (`app.py`, `appconfig.py`, `main.py`, `rasterfaster.spec`, `requirements-app.txt`, `tests/test_appconfig.py`): a launcher that starts the API in a thread and shows the UI in a native pywebview window; `appconfig.resolve_paths` keeps the source layout when run normally and uses the bundle, `~/Library/Application Support/Rasterfaster` (documents, `config.json`) and a first-run seed of the existing documents when packaged. The restart endpoint works in the packaged app.
- `scripts/build-app.sh`: builds the Angular app, the icon (from the PWA icon) and `dist/Rasterfaster.app` with PyInstaller (`--install` copies it to /Applications). Tested: the built app serves the UI and API from its bundle, seeds and lists documents, loads the library, produces 3MF, SVG, glTF and .blend exports, restarts itself, and opens a 1440x900 window.

## 2026-10-26 - recover the document when the API comes back (0.2.6)

### Fixed
- **FE** (`document.store.ts` `recover()`, `api-status.ts` `checks`, `app.ts`): when the app was started while the API was down, the file list reloaded once the API came up but the document did not. On every successful API check the app now loads the document if none is loaded, or retries a failed save (unsaved edits are never overwritten by the stored version). Tested in the browser with the API simulated as down: a missing document loaded again, and a rename made while down was saved after reconnecting. Version 0.2.6.

## 2026-10-25 - Blender camera keeps the app's perspective (0.2.5)

### Fixed
- **FE** (`stl-viewer.ts` `viewParam`), **BE** (`blenderexport.py`, `tests/test_blenderexport.py`): a zoomed-in perspective view in the app has a narrow field of view (the camera zoom), but the export always used 35 degrees at the matching distance, so the Blender render looked much closer and more wide-angle than the app. The export now carries the view's effective vertical field of view (`view=...;persp;fov`) and the camera sits at the matching distance, so framing and perspective match; the lens in Blender is therefore not a fixed 35 mm any more but follows the view. Version 0.2.5.

## 2026-10-25 - Blender studio floor is see-through from below

### Changed
- **BE** (`blenderexport.py`): the studio floor in the .blend export is transparent when seen from below (backface mix with a transparent shader), so a camera below the floor plane sees the parts instead of a grey ground; it still catches shadows from above. Added a soft cool "Under fill" light so the underside of the parts is not black. Verified by exporting STROZZI with a camera below the floor and rendering it in Blender 5.0; a view from above still shows the floor and shadows.

## 2026-10-25 - Blender export: camera where the app's view is (0.2.4)

### Changed
- **BE** (`blenderexport.py`, `main.py`, `tests/test_blenderexport.py`): the Blender export no longer contains the fly-around animation or the "Camera path" line. Its camera ("App view camera") is a single static camera placed from `?view=dx,dy,dz;tx,ty,tz;height;persp|ortho` (orthographic or perspective, same visible height at the centre), or at the isometric Home view when no view is given. Bad `view` values give a 422.
- **FE** (`stl-viewer.ts` `viewParam`, `document-panel.ts`, `app.html`): the **Blender** button sends the 3D view's current camera, so the exported camera matches what you see. Version 0.2.4.

## 2026-10-25 - studio lighting in the .blend export

### Added
- **BE** (`blenderexport.py`, `main.py`): the `.blend` export now includes a studio setup: a dark matte floor under the parts, a dark gradient world, three area lights (warm key, cool fill, magenta rim), Cycles (96 samples, denoising) with AgX colour; the camera path line is hidden from renders. `?studio=false` gives the plain scene. Verified by exporting the STROZZI document through the API and rendering it headless in Blender 5.0.

## 2026-10-25 - Black PLA in the Blender export (0.2.3)

### Changed
- **BE** (`blenderexport.py`, `main.py`, `tests/test_blenderexport.py`): in the glTF / .blend export every part now uses one shared "Black PLA" material (near-black base colour, roughness 0.42, clearcoat 0.12 via `KHR_materials_clearcoat`) instead of the document colours. `?colours=true` on `export.glb` / `export.blend` keeps the document colours. Verified in Blender 5.0: one material, base colour, roughness and coat imported as set.

## 2026-10-25 - native .blend export (0.2.2)

### Added
- **BE** (`blenderexport.py`, `main.py`, `tests/test_blenderexport.py`): `GET /api/documents/{id}/export.blend` returns a real .blend, made by running Blender in the background on the glTF export (camera set as scene camera, frame range 0-6720, 1080p). Blender is found via `$BLENDER`, the PATH or the default install location; 503 when missing.

### Changed
- **FE** (`document-panel.ts`): the **Blender** button downloads the .blend (a .glb does not open in Blender by double-click). The glTF stays available from the API.

## 2026-10-25 - export buttons wrap (0.2.1)

### Fixed
- **FE** (`document-panel.ts`): the Blender and SVG export buttons were cut off at the right edge of the document panel; the export buttons now wrap onto a second line. Version 0.2.1.

## 2026-10-25 - Blender export (0.2.0)

### Added
- **BE** (`blenderexport.py`, `main.py`, `tests/test_blenderexport.py`): `GET /api/documents/{id}/export.glb` builds a glTF binary for Blender: one node per part with its colour, in document coordinates (Z up, metres), parts used several times sharing a mesh, "Do not export" parts left out. Unless `camera=false` it also holds a perspective camera animated (every 0.5 s, 280 s, closed loop) along the same path as the fly-around, framing the whole assembly, and the path as a line object. Verified by importing into Blender 5.0.
- **FE** (`document-panel.ts`): **Blender** export button.
- **FE** (`package.json`, `build-info.ts`, `ngsw-config.json`): version 0.2.0.

## 2026-10-25 - view cube labels

### Changed
- **FE** (`view-cube.ts`): the RIGHT label on the view cube is turned 90° counter-clockwise and the BACK label (which was upside down) is turned 180°.

## 2026-10-25 - API offline detection and versioning (0.1.0)

### Added
- **BE** (`main.py`, `tests/test_api.py`): `GET /api/health` liveness endpoint.
- **FE** (`api-status.ts`, `app.ts`, `app.html`, `app.scss`): offline detection, like uberflussigen: the API is polled every 5 s and on browser online/offline events; after two failures a red "Offline" banner shows, and when the API is back it hides and the file list reloads.
- **FE** (`scripts/version-metadata.mjs`, `scripts/bump-version.mjs`, `package.json`, `src/app/build-info.ts`, `ngsw-config.json`): versioning. `npm run bump:version -- X.Y.Z` updates package.json, `build-info.ts` and the service worker `appData.version`. The version (now 0.1.0) is shown in the panel header and on the "Update available" button.

## 2026-10-25 - fly-around loops

### Changed
- **FE** (`stl-viewer.ts`): the fly-around path is now a closed loop of 280 s (4 turns): each of its slow sine movements was nudged to a whole multiple of the loop frequency (at most about 5 % different in speed), so the end joins the start and the camera repeats seamlessly. The camera path line shows the whole closed loop.

## 2026-10-25 - view cube spacing

### Changed
- **FE** (`view-cube.ts`, `stl-viewer.ts`, `app.scss`): the view cube and the document panel below it sit 30 px lower, and the Home, fly-around and zoom reset buttons are 12 px further from it, so they no longer crowd the cube.

### Fixed
- **FE** (`stl-viewer.ts`): the fly-around zoom reset button was stretched across the view because its class name clashed with the rotate panel's Reset button.

## 2026-10-25 - fly-around zoom and camera outline

### Added
- **FE** (`stl-viewer.ts`): the fly-around keeps zooming (wheel / pinch): the zoom you add is a factor on top of the flight's own zoom. A new button next to the play/pause button (shown while flying) resets that factor.
- **FE** (`stl-viewer.ts`): with **Show camera path** on, a Blender-style camera outline (pyramid, frame, "up" triangle) is drawn at the camera's current point on the path.

### Changed
- **FE** (`stl-viewer.ts`): scrolling no longer stops the fly-around (dragging the view still does).

## 2026-10-25 - fly-around

### Added
- **FE** (`stl-viewer.ts`): **Show camera path** option in the view cube menu (saved in local storage) draws the fly-around path as an amber line around the assembly (next 140 s while flying, a preview from the current direction otherwise).
- **FE** (`stl-viewer.ts`): fly-around toggle (▶/⏸ button beside Home in document view, and an item in the view cube menu). The camera eases onto a wandering path around the assembly (azimuth sweep, elevation 12-72°, zoom relative to the fit for the current direction, drifting centre). Dragging or scrolling the view stops it. Works with both cameras.

## 2026-10-25 - BOM section for parts that are not exported

### Changed
- **FE** (`bom.ts`, `bom-dialog.ts`, `object-menu.ts`, `document-panel.ts`, `bom.spec.ts`): parts set to **Do not export** are now in the BOM, in a separate "Not exported" section below the main table (no total). The CSV has the same second section. The main list and its total still only count exported parts.

## 2026-10-25 - PWA

### Added
- **FE** (`public/manifest.webmanifest`, `public/icons/`, `public/apple-touch-icon.png`, `public/favicon.ico`, `ngsw-config.json`, `index.html`, `angular.json`, `app.config.ts`, `app.ts`, `app.html`, `app.scss`): installable PWA with manifest, icons (192, 512, maskable), theme colour and an Angular service worker (production only). An **Update** button appears when a new version is ready.
- **BE** (`main.py`, `tests/test_frontend.py`): the API serves the built frontend (SPA fallback) at `/`, with no-cache headers for the app shell and service worker files.

## 2026-10-25 - perspective camera

### Added
- **FE** (`stl-viewer.ts`, `document-scene.ts`): camera choice like Fusion 360, in the view cube's right-click menu under **Camera**: **Orthographic** (default), **Perspective**, and **Perspective with ortho faces** (perspective, but orthographic while the view looks straight at a cube face). Switching keeps the viewing direction and the apparent size at the view centre, so the model does not jump. Selecting, dragging, snapping handles (which keep their on-screen size), two-finger pan, pinch zoom, ⌘-click centering and rotating around the selection all work with both cameras. The choice is remembered in local storage.

## 2026-10-25 - page title

### Changed
- **FE** (`frontend/3d-tool/src/index.html`): the browser tab title is "Rasterfaster" (it was "3dTool").

## 2026-10-25 - part menu layout

### Changed
- **FE** (`object-menu.ts`): **Do not export** is the last item of the part context menu, below a divider (the order is now Copy / Cut / Paste, divider, Dim, Center on grid, Snap to grid…, Move to…, Move to ground, Move to base, divider, Do not export).

### Fixed
- **FE** (`object-menu.ts`): the part menu is kept inside the window (it moves up / left near the bottom / right edge and scrolls if the window is very short) instead of running off the bottom when opened low in the list.

## 2026-10-25 - Do not export

### Added
- **FE/BE** (`object-menu.ts`, `document.store.ts`, `bom.ts`, `backend/main.py`): part context menu item **Do not export** (toggle, ✓ when on) for mock models that are not printed. The flag is saved with the part (`noExport`); flagged parts get a ⊘ mark in the list and are left out of the 3MF exports (assembly, print plate, Fusion), the SVG drawing and the BOM (the BOM dialog notes how many parts were left out). The exporter does not even look for their STL files, so a mock without a file no longer blocks an export. An export where every part is flagged is refused with a clear message. Copy / paste keeps the flag.
- **BE** (`tests/test_export3mf.py`) and **FE** (`bom.spec.ts`, `clipboard.spec.ts`): tests for the flag in the exports, the BOM and the clipboard.

## 2026-10-25 - Home fits tighter

### Changed
- **FE** (`stl-viewer.ts`): Home (and the first fit of a document or model) zooms in closer. It now fits the box of the parts as seen from the current viewing direction, using the window's aspect ratio, instead of their bounding sphere: the model fills about 73 % of the limiting side of the view (`fitMargin` = 1.35) instead of about 55 %.

## 2026-10-25 - hide / show the file panel, Home button in the cube corner

### Added
- **FE** (`app.ts`, `app.html`, `app.scss`): the file panel can be hidden and shown with an icon button in the RASTERFASTER header or with **⌘B**; while it is hidden the same icon appears at the left end of the toolbar. The panel slides out and in (160 ms, the content keeps its width and is cropped instead of squeezed), the 3D view takes the freed width, the hidden panel is inert (no focus or tab stops inside) and the choice is remembered in local storage. The animation only runs for the toggle, so drag-resizing the panel stays instant.

### Changed
- **FE** (`stl-viewer.ts`, `app.scss`): the Home button is a small house icon in the top-left corner of the view cube's area (like Fusion 360) instead of a wide bar below the cube; the document panel moved up into the freed space.

## 2026-10-25 - black band at the bottom

### Fixed
- **FE** (`app.scss`): a black band showed below the app in Chrome (it survived reloads). The layout grid had an automatic row that only grew to its content, so the panel and the 3D view ended where the file list ended (found by measuring in real Chrome: root 963 px, main 562 px). The grid now has one explicit full-height row (`grid-template-rows: minmax(0, 1fr)`), and the invisible context-menu component (`app-object-menu`) no longer takes part in the grid (`display: contents`), where it had created a second, empty row.

## 2026-10-25 - resizable file panel, viewport fit

### Added
- **FE** (`app.ts`, `app.html`, `app.scss`): the file panel's right edge is a drag handle (like the sound library panel in Überflüssigen): drag to resize, double-click or Home for the default width (360 px), ← → with the handle focused (Shift: 100 px). The width stays between 240 px and 70 % of the window and is remembered in local storage. This replaces the browser's small native resize grip.

### Changed
- **FE** (`app.scss`): the app fills the viewport with `position: fixed; inset: 0` instead of `height: 100vh`, so it follows the viewport size the browser reports (100vh can go stale, e.g. around DevTools docking). Checked at 1912 × 989 and 1300 × 700.

## 2026-10-25 - one choke point for edits, drag cleanup

### Changed
- **FE** (`document.store.ts`): every change to a document now goes through one function, `mutate(label, change)`. It applies the change, skips it when nothing changed (no undo step, no save), writes the undo step and triggers the autosave. `patch`, `patchMany` and `commit` are gone or private, so an action can no longer change a document without being undoable and saved; `updateItems(label, changes)` is the helper for changing parts. All store actions, the scene (nudge, rotate, drag) and the position fields use it.
- **FE** (`document.store.ts`, `document-scene.ts`): a drag is a *gesture* (`beginGesture` / `endGesture` / `abortGesture`): every pointer move changes the document live, but only one undo step is written, when the gesture ends.

### Fixed
- **FE** (`document-scene.ts`): a drag that never got its pointerup no longer leaves the drag stuck. A cancelled pointer or **Esc** puts the part back where it was (no undo step); losing window focus or switching tabs ends the drag and keeps what was moved as one undo step. A gesture open for more than 30 s is closed by the next change.
- **FE** (`document-scene.ts`): Esc during a drag only cancels the drag, it no longer also deselects.

### Added
- **FE** (`document.store.spec.ts`): 8 unit tests for the history: one undo step per change, no-op changes, redo cleared by a new edit, gestures (live, one step, abort, nothing moved, a new gesture while one is open, a stale gesture).

## 2026-10-25 - copy / cut / paste

### Added
- **FE** (`clipboard.ts`, `document.store.ts`, `document-scene.ts`, `object-menu.ts`): ⌘C copies, ⌘X cuts and ⌘V pastes the selected parts; Copy / Cut / Paste are in the part context menu too. The clipboard holds content only (file, rotation, color, dimmed / centered flags, offsets from the group's lowest corner), never ids, and is kept in local storage so it survives reloads and works across documents and tabs. Paste lands at the view centre (lowest corner on the nearest grid intersection, heights and spacing kept, Center on grid parts re-centered), is one undo step and selects the pasted parts.
- **FE** (`clipboard.spec.ts`): unit tests for the copy / paste logic.

### Changed
- **FE** (`app.spec.ts`): removed the leftover "should render title" test from project creation.

### Fixed
- **FE** (`quick-look.ts`, `stl-viewer.ts`): after about 16 Space previews the 3D view turned white ("Too many active WebGL contexts"). The preview and the viewer now release their WebGL context when they are destroyed.

## 2026-10-25 - object actions, grid modes, view settings

### Added
- **FE** (`object-menu.ts`, `document.store.ts`): part context menu (right-click in the 3D view or the document list) with Dim (mute), Center on grid (toggle: keeps the footprint centered while dragged, nudged or rotated), Snap to grid… (pick a corner or side), Move to… (two-step corner-to-corner move) and Move to ground / Move to base (6 mm). Esc cancels the pick modes whatever has keyboard focus. Dimmed parts are barely visible, ignore clicks and can be brought back from the 3D view or the list; **V** dims or shows the selection.
- **FE** (`z-levels.ts`, `stl-viewer.ts`): height grid modes in the view cube's right-click menu (Grid mode): Fine (every 2 mm), Baseplate (2 mm, then 4 mm; default) and Coarse (every 4 mm), with unit tests. Shift+↑↓, PgUp / PgDn and Shift+drag follow the mode.
- **FE** (`stl-viewer.ts`, `view-cube.ts`): view cube right-click menu with **3D grid** (a lattice at every height level) and **Rotate around selection** (default on: rotating the view or dragging the cube pivots around the selected parts).
- **FE** (`app.ts`, `tree-panel.ts`): reload button for the file list (re-reads the root and the open folders, redoes the search) and the filter text is remembered.
- **FE** (`stl-viewer.ts`): trackpad like Fusion 360: two-finger scroll pans, pinch zooms towards the cursor; ⌘-click centers the view, double-click in the document list centers on that part.
- **FE** (`document.store.ts`, `document-scene.ts`): multi-select with ⌘-click and ⌘A, group move / rotate / duplicate / delete, 100 × 100 cell work area with a safety clamp and repair of corrupt positions.

### Fixed
- **FE** (`document-scene.ts`): a drag at a grazing camera angle could throw a part to Y = 6e16 and crash the grid; such moves are now ignored and the grid is capped.

## 2026-10-25 - initial import

### Added
- **BE** (`backend/main.py`): FastAPI app: library listing, search and STL streaming; document create / read / update / delete as JSON files in `documents/`; restart in place (`POST /api/runtime/restart`).
- **BE** (`backend/export3mf.py`, `backend/svgexport.py`): 3MF export (assembly, print plate and Fusion layouts) and SVG top / front / right drawing.
- **FE** (`frontend/3d-tool`): Angular app with the library tree (sort, filter with highlight, Finder-style keys, ⌘↓ adds, Space quick-look preview), STL viewer (solid / wireframe / hidden lines, view cube, 20 mm ground grid), document editor (grid snapping, rotate, undo / redo, BOM with CSV).
