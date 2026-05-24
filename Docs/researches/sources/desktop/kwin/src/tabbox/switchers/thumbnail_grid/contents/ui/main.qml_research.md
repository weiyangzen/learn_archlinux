# Research: sources/desktop/kwin/src/tabbox/switchers/thumbnail_grid/contents/ui/main.qml

Source group: `group-011448-4430585f4201`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/tabbox/switchers/thumbnail_grid/contents/ui/main.qml`

**Purpose**
- Implements a `KWin.TabBoxSwitcher` UI variant that shows Alt-Tab candidates in a centered thumbnail grid.
- Provides visual window previews (`KWin.WindowThumbnail`), captions, selection highlight, keyboard navigation, and per-window close action.

**Important Symbols / Configuration**
- `KWin.TabBoxSwitcher { id: tabBox }`: Root integration point with KWin’s tabbox model/state (`model`, `currentIndex`, `visible`, `screenGeometry`).
- `Instantiator { active: tabBox.visible }` + `PlasmaCore.Dialog`: Creates popup only while switcher is visible.
- Dialog placement:
  - Centered on `tabBox.screenGeometry`.
  - `flags: Qt.Popup | Qt.X11BypassWindowManagerHint`.
- Sizing constraints in `dialogMainItem`:
  - `maxWidth = 90%` of screen width, `maxHeight = 70%` of screen height.
  - Grid layout uses a custom greedy column selection (`gridColumns`, `columnCountRecursion`) to reduce empty slots while respecting height limits.
- `GridView`:
  - Model: `tabBox.model`, syncs `currentIndex` both ways.
  - Cell size derived from thumbnail dimensions plus `KSvg` hover frame margins.
  - `keyNavigationWraps: true`, `highlightMoveDuration: 0`.
- Delegate (`MouseArea`):
  - Click activates item via `tabBox.model.activate(index)`.
  - Thumbnail + app icon overlay + caption label.
  - Close button shown conditionally (`model.closeable`, close API availability, hover/focus/touch modes) and calls `tabBox.model.close(index)`.
- Empty-state UI:
  - `Kirigami.PlaceholderMessage` shown when `thumbnailGridView.count === 0`.
- Keyboard handling:
  - Manual arrow-key dispatch to `GridView.moveCurrentIndex*()`, then explicit current-index change signaling.

**Dependencies**
- Qt/QML: `QtQuick`, `QtQuick.Layouts`, `Keys`, `GridView`, `MouseArea`, `FocusScope`.
- KDE UI stack:
  - `org.kde.plasma.core` (`PlasmaCore.Dialog`),
  - `org.kde.ksvg` (`FrameSvgItem` highlight/margins),
  - `org.kde.plasma.components` (`Button`, `Label`),
  - `org.kde.kirigami` (units, icon, placeholder, tablet/touch settings).
- KWin QML API:
  - `KWin.TabBoxSwitcher`,
  - `KWin.WindowThumbnail`,
  - tabbox model methods (`activate`, optional `close`).

**Integration Role**
- This is the concrete switcher “view” for KWin tabbox’s thumbnail-grid mode.
- Consumes tabbox runtime state and model entries, and emits user actions back into KWin (activate/close/select).
- Uses Plasma/Kirigami theming and metrics so appearance/spacing aligns with KDE desktop UI.

**Risks / Edge Cases**
- `gridColumns` computes `residue = count % c`; if `count` or `c` is `0`, modulo/division behavior can become problematic in QML JS (potential NaN/invalid layout paths).
- Recursive column heuristic depends on several numeric assumptions; malformed sizes or extreme aspect ratios may produce suboptimal packing.
- Manual key handler calls `thumbnailGridView.currentIndexChanged(...)` explicitly; unusual signal invocation patterns may be fragile across Qt behavior changes.
- `Qt.X11BypassWindowManagerHint` is platform-specific; behavior can differ on Wayland/X11 backends.
- Thumbnail rendering may be GPU/scenegraph sensitive; file intentionally suppresses fatal behavior on scenegraph reset via empty `onSceneGraphError`.

**Study Notes**
- The key nontrivial logic is the greedy column recursion balancing empty slots vs. height constraints.
- `KSvg.FrameSvgItem` is used both for visible highlight and invisible margin probing; margins materially affect grid geometry.
- Close-button visibility logic combines pointer, focus, and touch-mode conditions; useful pattern for mixed desktop/tablet UX.

