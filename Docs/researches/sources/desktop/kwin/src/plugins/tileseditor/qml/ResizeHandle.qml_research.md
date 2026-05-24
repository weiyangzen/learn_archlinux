# Research: sources/desktop/kwin/src/plugins/tileseditor/qml/ResizeHandle.qml

Source group: `group-011409-eb7cabf45cfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/tileseditor/qml/Main.qml`
- **Purpose:** Root UI for KWin’s tile layout editor overlay on one screen/desktop; manages activation/deactivation, background blur/dim, tile delegates, and preset-layout popup.
- **Important symbols/config:** `required property effect`, `required property targetScreen`, `active`, `rootTile = Workspace.rootTile(screen, currentDesktop)`, keybindings (`Esc` closes, `Alt+L` opens layout dialog), `tilesRepeater` over `KDescendantsProxyModel(rootTile.model)`.
- **Dependencies:** QtQuick, QtQuick.Layouts, Qt5Compat.GraphicalEffects (`FastBlur`), Kirigami, Plasma Components, KSvg, KItemModels, KWin QML APIs (`Workspace`, `WindowModel`, `WindowFilterModel`, `WindowThumbnail`, `Tile`).
- **Integration role:** Entry point composing `TileDelegate` instances and preset actions that mutate tile tree (`split`, `remove`, `relativeGeometry`, `padding`) and call effect lifecycle (`effect.deactivate(animationDuration)`).
- **Risks:** Direct loops removing all child tiles and immediate tree mutations can be brittle if model notifications/order changes; heavy blur radius (`64`) may be costly on weaker GPUs; focus/key handling split between root and popup can regress keyboard UX.
- **Study notes:** Preset layouts are implemented imperatively in popup button handlers; root always binds to *current desktop* and selected screen, so behavior depends on workspace context at runtime.

### `sources/desktop/kwin/src/plugins/tileseditor/qml/ResizeCorner.qml`
- **Purpose:** Corner drag handle for resizing a tile on two axes simultaneously.
- **Important symbols/config:** `required property tile`, `required property corner`; `visible` gate checks floating mode or boundary eligibility via `tile.relativeGeometry`; `HoverHandler` cursor mapping by corner; `DragHandler` calls `tile.resizeByPixels(delta, edge)` for paired edges.
- **Dependencies:** QtQuick pointer handlers, Kirigami theme/units, KWin `Tile` API.
- **Integration role:** Used by `TileDelegate` at four corners to provide fine-grained resize affordances.
- **Risks:** No explicit clamping here beyond tile API behavior; relies on `centroid.scenePosition` deltas, so coordinate-space assumptions must stay valid with transforms/scaling.
- **Study notes:** Visibility logic prevents showing handles on edges already at container boundaries (except floating tiles, where all corners stay available).

### `sources/desktop/kwin/src/plugins/tileseditor/qml/ResizeHandle.qml`
- **Purpose:** Edge drag handle for one-dimensional resize.
- **Important symbols/config:** `required property tile`, `required property edge`; derived `orientation`; `valid` allows resize only for floating tiles or when parent layout direction matches edge orientation; `visible` additionally requires `positionInLayout > 0` for non-floating.
- **Dependencies:** QtQuick, Kirigami, KWin `Tile` API.
- **Integration role:** Side handles in `TileDelegate`; enforces layout-direction-aware resizing constraints for tiled layouts.
- **Risks:** Constraint logic is local and declarative; if `Tile` semantics change (e.g., layoutDirection meanings), handle availability may silently become incorrect.
- **Study notes:** Uses delta-from-last-point updates (`oldPoint`), so resize is incremental and continuous rather than absolute.

### `sources/desktop/kwin/src/plugins/tileseditor/qml/TileDelegate.qml`
- **Purpose:** Visual/interactive delegate for a single tile node, including resize/move, split/delete controls, and floating-tile actions.
- **Important symbols/config:** `required property KWinComponents.Tile tile`; geometry bound to `tile.absoluteGeometryInScreen`; `z` raised on focus; `Connections.onTilesChanged` normalizes floating leaf back to parent layout direction when emptied.
- **Dependencies:** `ResizeHandle.qml`, `ResizeCorner.qml`, Plasma buttons, Kirigami units/theme, KWin tile operations (`split`, `remove`, `moveByPixels`, `resizeByPixels`).
- **Integration role:** Core per-tile interaction layer used by `Main.qml` repeater over descendants.
- **Risks:** Manual move clamping math depends on parent/child absolute geometry consistency; many direct mutation calls can create complex ordering/state edge cases when rapidly interacting.
- **Study notes:** Non-leaf tiles show child delegates; leaf tiles show split/delete UI. Floating tiles get extra affordances (drag body, extra handles, “Add Floating Tile”, tap-to-close editor on layout root).

### `sources/desktop/kwin/src/plugins/tileseditor/qml/layouts.svg`
- **Purpose:** Icon sheet defining selectable preset layout thumbnails for the load-layout popup.
- **Important symbols/config:** `<g id="2columns">`, `<g id="3columns">`, `<g id="2columnsVerticalSplit">`; each group contains frame and divider paths; uses `.ColorScheme-Text` with `fill="currentColor"` for theme-aware coloring.
- **Dependencies:** Loaded by `KSvg.SvgItem` in `Main.qml` via `imagePath: Qt.resolvedUrl("layouts.svg")`, selecting by `elementId`.
- **Integration role:** Pure asset backing `LayoutButton.image` aliases in popup.
- **Risks:** IDs are API-like contracts with QML (`image: "..."`); renaming breaks button visuals silently.
- **Study notes:** Single wide canvas (`960x200`) with translated groups; intentionally designed for element extraction rather than full-image display.

