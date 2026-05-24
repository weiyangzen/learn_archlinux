# Research: sources/desktop/qtbase/src/gui/doc/snippets/separations/screenwidget.cpp

Source group: `group-014318-40f80a3414aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/finalwidget.cpp`
- **Purpose:** Implements `FinalWidget`, a `QFrame` showing the composed output image plus label text; also prepares drag payload from the displayed pixmap.
- **Important symbols/config:** `hasImage`, `imageLabel`, `nameLabel`, `dragStartPosition`; drag threshold uses `QApplication::startDragDistance()`.
- **Dependencies:** Qt Widgets/DnD stack (`QLabel`, `QVBoxLayout`, `QDrag`, `QMimeData`, `QBuffer`, `QMouseEvent`).
- **Integration role:** Sink widget for `Viewer::createImage()` output; receives final composited `QPixmap` and exposes it for save/export.
- **Risks:** `mouseMoveEvent` constructs `QDrag` and mime data but does not call `exec()`, so drag may never start in this snippet form; `hasImage` gate prevents null-pixmap work.
- **Study notes:** Shows two image-transfer approaches (`image/png` bytes vs commented `setImageData`); hotspot is set to bottom-center of drag preview.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/finalwidget.h`
- **Purpose:** Declares `FinalWidget` UI/interaction contract.
- **Important symbols/config:** `setPixmap`, `pixmap`, overridden `mouseMoveEvent`/`mousePressEvent`; state fields (`hasImage`, `dragStartPosition`, label pointers).
- **Dependencies:** `QFrame`, `QImage`, `QPoint`, `QSize`, forward declarations for widget/event types.
- **Integration role:** Public interface consumed by `Viewer` for final image display and save path (`pixmap()`).
- **Risks:** Declares `createImage()` and `originalImage` but implementation does not use them in shown cpp (possible leftover/API drift).
- **Study notes:** Good example of minimal widget API for display + DnD behavior hooks.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/main.cpp`
- **Purpose:** Application entry point.
- **Important symbols/config:** Constructs `QApplication`, `Viewer`, calls `show()`, returns `app.exec()`.
- **Dependencies:** `QApplication`, local `viewer.h`.
- **Integration role:** Boots event loop and top-level window only.
- **Risks:** None beyond standard Qt GUI startup assumptions.
- **Study notes:** Canonical minimal Qt Widgets `main`.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/screenwidget.cpp`
- **Purpose:** Implements per-channel screen simulation widget (C/M/Y separation recoloring + invert toggle).
- **Important symbols/config:** `paintColor`, `maskColor` (`Cyan|Magenta|Yellow`), `inverted`; `createImage()` computes per-pixel transformed `newImage`; `setColor()` via `QColorDialog`; `invertImage()` toggles boolean and emits `imageChanged`.
- **Dependencies:** Qt Widgets (`QLabel`, `QPushButton`, `QGridLayout`, dialogs), image types (`QImage`, `QPixmap`, `QRgb` helpers).
- **Integration role:** Three instances in `Viewer` produce channel-specific images; `Viewer::createImage()` recombines them.
- **Risks:** Raw per-pixel loops are CPU-heavy for larger images (snippet scales to 256 so bounded); old toggle-button API remnants are commented, signaling porting history.
- **Study notes:** Uses subtractive-color math: converts chosen ink color to CMY ink fractions, then scales by source channel amount.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/screenwidget.h`
- **Purpose:** Declares `ScreenWidget` behavior/signals for a single separation panel.
- **Important symbols/config:** `enum Separation`, `setImage(QImage&)`, `QImage* image()`, signal `imageChanged`, slots `setColor`/`invertImage`.
- **Dependencies:** `QFrame`, `QColor`, `QImage`, `QSize`, UI forward declarations.
- **Integration role:** Event source to `Viewer` through `imageChanged`; data source via `image()` during recomposition.
- **Risks:** `image()` exposes mutable internal buffer pointer; caller coupling/lifetime assumptions must stay local.
- **Study notes:** Encapsulates transformation logic while exposing just enough for compositor stage.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/separations.qdoc`
- **Purpose:** QDoc metadata for the “Color Separations Example”.
- **Important symbols/config:** `\example painting/separations`, title, descriptive text, screenshot reference `separations-example.png`.
- **Dependencies:** Qt documentation toolchain (QDoc markup).
- **Integration role:** Documentation entry linking this snippet set to Qt examples docs.
- **Risks:** Doc-only; risk is drift if code behavior changes without doc updates.
- **Study notes:** Confirms pedagogical intent: per-pixel manipulation + image drag/drop features.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/viewer.cpp`
- **Purpose:** Main window/controller coordinating file I/O, brightness controls, three separation widgets, and final composition.
- **Important symbols/config:** Menus/actions (`Open`, `Save`, brightness presets), `menuMap<QAction*, Brightness>`, `scaledImage` fixed to `256x256` with `Qt::KeepAspectRatio`, recomposition in `createImage()`, PNG save in `saveImage()`.
- **Dependencies:** Broad Qt Widgets stack (`QMainWindow`, menus/actions, file dialogs, message boxes, layouts), local `ScreenWidget`/`FinalWidget`.
- **Integration role:** Central orchestrator: loads source image, pushes it to C/M/Y screens, listens to `imageChanged`, recomputes output, enables persistence/export.
- **Risks:** Fixed-size scaling may reduce fidelity; additive/subtractive math uses float-to-int truncation and clamps, so color behavior is illustrative rather than color-managed; warning dialogs rely on user interaction flow.
- **Study notes:** Good reference for signal-slot fan-in pattern (3 widgets -> single compositor) and action-to-enum mapping via `QMap`.

### `sources/desktop/qtbase/src/gui/doc/snippets/separations/viewer.h`
- **Purpose:** Declares `Viewer` public slots and private assembly/helpers.
- **Important symbols/config:** `enum Brightness { None, Quarter, Half, ThreeQuarters, Full }`; slots `chooseFile`, `setBrightness`, `createImage`, `saveImage`; state for menus/actions/widgets/image cache.
- **Dependencies:** `QMainWindow`, `QImage`, `QMap`, forward declarations of Qt/UI classes and local widgets.
- **Integration role:** Defines top-level module boundary for the example app.
- **Risks:** `openImageFile(QString &)` takes non-const ref though it is effectively input-only in usage; minor API clarity issue.
- **Study notes:** Header cleanly separates UI event handlers from construction helpers (`createMenus`, `createCentralWidget`).

