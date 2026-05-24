# Research: sources/desktop/qtbase/examples/widgets/tools/undoframework/icons/rectangle.png

Source group: `group-013689-52301221061c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/tools/undoframework/icons/cross.png`
- **Purpose**: Scene background texture for the undo-framework demo canvas (not an action icon).
- **Important symbols/configuration**:
  - Loaded via `QPixmap(":/icons/cross.png").scaled(30, 30)` and wrapped in `QBrush`.
  - PNG metadata observed: `100x101`, RGBA, non-interlaced; chunks include `IHDR`, `sBIT`, `IEND`.
- **Dependencies**:
  - Qt resource path registration in [undoframework.qrc](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/undoframework.qrc) and [CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/CMakeLists.txt).
  - Runtime use in [mainwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/mainwindow.cpp) line 24.
- **Integration role**: Provides visual contrast for `QGraphicsScene` content; helps item movement be visible while demonstrating undo/redo.
- **Risks**:
  - Non-square source (`100x101`) is scaled to `30x30`; potential subtle distortion.
  - Raster tiling/scaling can look soft on high-DPI displays.
- **Study notes**: Verify whether preserving aspect ratio or using device-pixel-ratio-aware assets improves clarity.

### FILE: `sources/desktop/qtbase/examples/widgets/tools/undoframework/icons/rectangle.png`
- **Purpose**: Toolbar/menu icon for “Add Box”.
- **Important symbols/configuration**:
  - Bound to `addBoxAction` via `QIcon(":/icons/rectangle.png")`.
  - PNG metadata: `32x32`, RGBA, non-interlaced; includes `pHYs` and `tIME`.
- **Dependencies**:
  - Resource registration in qrc/CMake resource lists.
  - Used in [mainwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/mainwindow.cpp) line 64.
- **Integration role**: UI affordance mapping user action to `AddCommand(DiagramItem::Box, ...)`.
- **Risks**:
  - Fixed raster size can blur when toolbar scales.
  - No theme adaptation (`QIcon::fromTheme` not used).
- **Study notes**: Compare with SVG/themed icon pipeline if modernizing the example.

### FILE: `sources/desktop/qtbase/examples/widgets/tools/undoframework/icons/redo.png`
- **Purpose**: Icon for redo action generated from `QUndoStack`.
- **Important symbols/configuration**:
  - Applied to `redoAction` after `createRedoAction(...)`.
  - PNG metadata: `32x32`, RGBA; includes `pHYs`, `tIME`.
- **Dependencies**:
  - `QAction` from `QUndoStack`, plus resource embedding.
  - Runtime use in [mainwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/mainwindow.cpp) line 78.
- **Integration role**: Reinforces undo-framework semantics in menu and toolbar.
- **Risks**:
  - Directionality may be culturally/locale-sensitive for RTL contexts.
  - If resource key changes, action remains functional but icon disappears.
- **Study notes**: Check consistency of icon direction vs platform conventions.

### FILE: `sources/desktop/qtbase/examples/widgets/tools/undoframework/icons/remove.png`
- **Purpose**: Icon for “Delete Item”.
- **Important symbols/configuration**:
  - Assigned to `deleteAction` (`Del` shortcut).
  - PNG metadata: `32x32`, RGBA; has `sBIT` and `tEXtSoftware` (`www.inkscape.org`) chunk.
- **Dependencies**:
  - Registered in qrc/CMake resource lists.
  - Used in [mainwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/mainwindow.cpp) line 59.
- **Integration role**: Visual signal for destructive command (`DeleteCommand` pushed to undo stack).
- **Risks**:
  - Embedded editor metadata can create minor binary churn across re-saves.
  - Destructive action icon may be ambiguous without text in compact UI contexts.
- **Study notes**: Keep filename/resource key stable; this icon is directly tied to command discoverability.

### FILE: `sources/desktop/qtbase/examples/widgets/tools/undoframework/icons/triangle.png`
- **Purpose**: Toolbar/menu icon for “Add Triangle”.
- **Important symbols/configuration**:
  - Bound to `addTriangleAction` via `QIcon(":/icons/triangle.png")`.
  - PNG metadata: `32x32`, RGBA; includes `pHYs`, `tIME`.
- **Dependencies**:
  - Resource embedding in qrc/CMake.
  - Runtime use in [mainwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/mainwindow.cpp) line 68.
- **Integration role**: Pairs with `AddCommand(DiagramItem::Triangle, ...)` for shape insertion workflow.
- **Risks**:
  - Raster icon may not match rendering sharpness of vector-drawn scene items.
  - Potential mismatch if `DiagramItem::Triangle` visual changes but icon does not.
- **Study notes**: Treat icon and `DiagramItem` geometry as a coupled UX pair during refactors.

### FILE: `sources/desktop/qtbase/examples/widgets/tools/undoframework/icons/undo.png`
- **Purpose**: Icon for undo action generated from `QUndoStack`.
- **Important symbols/configuration**:
  - Applied to `undoAction` after `createUndoAction(...)`.
  - PNG metadata: `32x32`, RGBA; includes `pHYs`, `tIME`.
- **Dependencies**:
  - `QUndoStack` action creation and resource embedding.
  - Runtime use in [mainwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/undoframework/mainwindow.cpp) line 74.
- **Integration role**: Core visual cue for reversing `MoveCommand`, `AddCommand`, and `DeleteCommand`.
- **Risks**:
  - Same raster/theming limitations as `redo.png`.
  - Platform icon expectations may differ from bundled asset style.
- **Study notes**: Validate undo/redo icon pair legibility at small toolbar sizes and high scaling factors.

