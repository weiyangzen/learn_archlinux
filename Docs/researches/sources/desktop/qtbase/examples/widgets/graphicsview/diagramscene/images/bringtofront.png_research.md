# Research: sources/desktop/qtbase/examples/widgets/graphicsview/diagramscene/images/bringtofront.png

Source group: `group-013631-fbc34ff9f724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `background1.png`
- **Purpose:** Blue grid background tile for the scene canvas.
- **Important symbols/config:** Loaded via `QPixmap(":/images/background1.png")`; selected in `MainWindow::backgroundButtonGroupClicked()` when label is `"Blue Grid"`.
- **Dependencies:** Qt resource path `:/images/...`; must be listed in `qt_add_resources` (`CMakeLists.txt`) / `diagramscene.qrc`.
- **Integration role:** Used both as preview icon (`createBackgroundCellWidget`) and actual `QGraphicsScene` background brush.
- **Risks:** String-label based routing (`"Blue Grid"`) is brittle for i18n/text changes.
- **Study notes:** `127x127`, `1-bit colormap`, very lightweight repeating texture.

## `background2.png`
- **Purpose:** White grid background tile.
- **Important symbols/config:** Chosen for `"White Grid"` in `backgroundButtonGroupClicked()`.
- **Dependencies:** Same resource-system registration and `QPixmap` loading path.
- **Integration role:** Background option + toolbox preview.
- **Risks:** Missing resource entry silently degrades UI visuals.
- **Study notes:** `127x127`, `1-bit colormap`; optimized for low memory.

## `background3.png`
- **Purpose:** Gray grid background tile.
- **Important symbols/config:** Chosen for `"Gray Grid"` in `backgroundButtonGroupClicked()`.
- **Dependencies:** Qt resources + background button group wiring.
- **Integration role:** Provides third grid style for diagram editing context.
- **Risks:** Behavior tied to display text rather than stable enum/id.
- **Study notes:** `127x127`, `1-bit colormap`.

## `background4.png`
- **Purpose:** “No Grid” background.
- **Important symbols/config:** Fallback branch (`else`) in `backgroundButtonGroupClicked()` uses this file.
- **Dependencies:** Resource inclusion and `QPixmap` brush assignment.
- **Integration role:** Default plain background option in toolbox grid.
- **Risks:** Since it is the `else` path, unrelated label mismatches can incorrectly map here.
- **Study notes:** `127x127`, `1-bit colormap` (minimal binary footprint).

## `bold.png`
- **Purpose:** Toolbar/menu icon for bold text formatting.
- **Important symbols/config:** Loaded in `createActions()` into `boldAction` (`Ctrl+B`).
- **Dependencies:** `QAction`, `QIcon`, font state handling in `handleFontChange()`.
- **Integration role:** UI affordance for toggling `QFont::Bold`.
- **Risks:** Very small icon (`11x13`) may appear blurry on high-DPI if no scaling assets.
- **Study notes:** RGBA PNG; includes Inkscape metadata.

## `bringtofront.png`
- **Purpose:** Icon for z-order “bring to front”.
- **Important symbols/config:** Used by `toFrontAction` in `createActions()`, bound to `bringToFront()`.
- **Dependencies:** `QAction` wiring + scene item z-value manipulation.
- **Integration role:** Visual cue for layering command in menu/toolbar.
- **Risks:** Action semantics rely on icon recognition; unclear icon can hurt discoverability.
- **Study notes:** `22x22` RGBA toolbar-sized asset.

## `delete.png`
- **Purpose:** Icon for delete action.
- **Important symbols/config:** Used by `deleteAction` (`Delete` key), connected to `deleteItem()`.
- **Dependencies:** Selection model in `QGraphicsScene`; arrow/item cleanup logic.
- **Integration role:** Primary destructive command indicator in Edit/Item UI.
- **Risks:** Misleading icon design can increase accidental deletes.
- **Study notes:** `22x22` RGBA; includes Adobe ImageReady metadata.

## `floodfill.png`
- **Purpose:** Base glyph for fill-color toolbutton.
- **Important symbols/config:** Used in `createColorToolButtonIcon(":/images/floodfill.png", color)` and in `itemColorChanged()`.
- **Dependencies:** `QToolButton` with color menu; dynamic recolor overlay helper.
- **Integration role:** Represents shape fill color selection.
- **Risks:** Colormap icon (`2-bit`) may limit visual quality under scaling/theme contrasts.
- **Study notes:** `42x43` indexed PNG, larger than toolbar icons to support recolor composition.

## `italic.png`
- **Purpose:** Icon for italic formatting toggle.
- **Important symbols/config:** `italicAction` in `createActions()` (`Ctrl+I`) -> `handleFontChange()`.
- **Dependencies:** Same text formatting pipeline as bold/underline.
- **Integration role:** Indicates `QFont::setItalic`.
- **Risks:** Tiny dimensions can reduce legibility on dense displays.
- **Study notes:** `11x13` RGBA; Inkscape-generated metadata present.

## `linecolor.png`
- **Purpose:** Base glyph for line/stroke color toolbutton.
- **Important symbols/config:** Passed to `createColorToolButtonIcon` in `lineColorChanged()` and toolbar setup.
- **Dependencies:** Line color action/menu and `scene->setLineColor(...)`.
- **Integration role:** User-visible control for connector/outline color.
- **Risks:** 1-bit colormap may produce harsher edges than RGBA variants.
- **Study notes:** `42x43` indexed PNG; designed for dynamic color swatch overlay.

## `linepointer.png`
- **Purpose:** Icon for “insert line” pointer mode.
- **Important symbols/config:** Applied to `linePointerButton`; mapped to `DiagramScene::InsertLine` via `pointerTypeGroup`.
- **Dependencies:** Button group IDs must match `DiagramScene::Mode` enum values.
- **Integration role:** Mode switch in pointer toolbar.
- **Risks:** If enum/button ID mapping changes, icon still renders but mode behavior breaks.
- **Study notes:** `27x27`, `1-bit` colormap.

## `pointer.png`
- **Purpose:** Icon for default move/select pointer mode.
- **Important symbols/config:** `pointerButton` icon; mapped to `DiagramScene::MoveItem` and checked by default.
- **Dependencies:** `pointerTypeGroup`, `pointerGroupClicked()`.
- **Integration role:** Primary interaction mode indicator.
- **Risks:** Visual ambiguity between pointer icons can cause mode confusion.
- **Study notes:** `15x24`, `2-bit` colormap, compact cursor-like asset.

## `sendtoback.png`
- **Purpose:** Icon for z-order “send to back”.
- **Important symbols/config:** Used by `sendBackAction` (`Ctrl+T`) wired to `sendToBack()`.
- **Dependencies:** Scene collision/z-value logic.
- **Integration role:** Complementary layering control to `bringtofront.png`.
- **Risks:** Front/back icons must remain visually distinct to avoid inverse operations.
- **Study notes:** `22x22` RGBA icon.

## `textpointer.png`
- **Purpose:** Text tool icon and base glyph for text color control.
- **Important symbols/config:** Used by insert-text toolbox button, `textButton`, and `createColorToolButtonIcon(..., color)` for font color.
- **Dependencies:** `InsertTextButton` path in `buttonGroupClicked()`, text color menu/action.
- **Integration role:** Bridges both mode selection (insert text) and text-color UI.
- **Risks:** Dual-use icon can overload meaning; UX may depend on context clarity.
- **Study notes:** `42x43` RGBA; larger source supports composited color indicator.

## `underline.png`
- **Purpose:** Icon for underline formatting toggle.
- **Important symbols/config:** `underlineAction` (`Ctrl+U`) in `createActions()` -> `handleFontChange()`.
- **Dependencies:** Font toolbar/action state synchronization in `itemSelected()`.
- **Integration role:** Indicates `QFont::setUnderline`.
- **Risks:** Small icon may be hard to parse at non-native scale factors.
- **Study notes:** `11x13` RGBA; Inkscape metadata present.

## Cross-file integration notes
- **Resource contract:** All 15 images are explicitly enumerated in both `diagramscene.qrc` and CMake `diagramscene_resource_files`; runtime paths use `:/images/<name>.png`.
- **Primary consumers:** `mainwindow.cpp` (`createActions`, `createToolbars`, `createToolBox`, `backgroundButtonGroupClicked`, color-change handlers).
- **System-level risk:** Any rename/removal requires synchronized updates in resource lists and all `:/images/...` callsites; otherwise icons/backgrounds fail at runtime without compile-time type safety.

