# Research: sources/desktop/kwin/src/plugins/desktopchangeosd/package/contents/ui/main.qml

Source group: `group-011296-d709ac768347`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/desktopchangeosd/package/contents/ui/main.qml`

**Purpose**
- Entry-point QML for the desktop-change OSD plugin.
- Lazily loads `osd.qml` only when a desktop switch actually occurs.

**Important symbols/config**
- `Loader { id: mainItemLoader }`: defers instantiation cost until first use.
- `Connections { target: Workspace }` with `onCurrentDesktopChanged(previous, current, screen)`.
- On first event: `mainItemLoader.source = "osd.qml"`.
- Delegates runtime behavior to `mainItemLoader.item.show(previous, current, screen)`.

**Dependencies**
- `QtQuick`.
- `org.kde.kwin` (`Workspace` signal source).

**Integration role**
- Thin event bridge from KWin workspace desktop-change signal into the actual OSD window component.
- Keeps startup/runtime overhead low by avoiding eager OSD creation.

**Risks**
- Assumes loaded item exposes `show(previous, current, screen)`; mismatch would fail at runtime.
- No null-guard after source assignment besides initial check; relies on successful load.

**Study notes**
- This file is intentionally minimal; most logic and policy live in `osd.qml`.
- Good point to inspect signal frequency and lazy-load timing issues.

---

### `sources/desktop/kwin/src/plugins/desktopchangeosd/package/contents/ui/osd.qml`

**Purpose**
- Implements the visual desktop-switch OSD window, including desktop name, optional grid preview, directional path arrows, highlight animation, and auto-hide timer.

**Important symbols/config**
- Root: `PlasmaCore.Window` (`visible: false`, frameless/bypass-WM flags).
- Config read via `KWin.readConfig`:
  - `PopupHideDelay` -> `dialogItem.animationDuration` (default `1000`).
  - `TextOnly` -> toggles `dialogItem.showGrid`.
- Geometry/sizing:
  - Width/height derived from `mainItem` implicit sizes plus paddings.
  - Grid item size computed from current screen dimensions and grid rows/columns.
- State and behavior:
  - `dialogItem.previousIndex/currentIndex` from `Workspace.desktops.indexOf(...)`.
  - `Repeater model: Workspace.desktops`.
  - Active desktop frame opacity animated with `Behavior on opacity`.
  - `Timer` hides OSD after `animationDuration`.
- `show(previous, current, screen)`:
  - Early return if overview effect active or cross-screen condition while already visible.
  - Refreshes screen geometry from `Workspace.clientArea(KWin.FullScreenArea, screen, current)`.
  - Recomputes grid dimensions from `Workspace.desktopGridWidth/Height`.
  - Centers OSD on target screen and restarts hide timer.

**Dependencies**
- `QtQuick`, `QtQuick.Window`.
- KDE modules: `org.kde.plasma.core`, `org.kde.kirigami`, `org.kde.ksvg`, `org.kde.kwin`.
- Runtime globals/singletons: `Workspace`, `Options`, `KWin`.
- Theme assets: `widgets/pager` SVG frames and icon names (`go-up/down/next/previous`).

**Integration role**
- UI layer for KWin desktop navigation feedback.
- Reflects desktop-grid topology and movement direction, not just destination label.
- Reacts to runtime config changes (`Options.onConfigChanged`) without restart.

**Risks**
- Arrow-visibility logic is highly branchy and index/grid dependent; prone to edge-case regressions.
- Uses string comparison for boolean config (`"true"`/`"false"`), which is brittle to config format changes.
- `Workspace.desktops.indexOf(...)` may yield `-1` if objects are unexpected, which could distort path/state logic.
- Position/size timing relies on implicit sizes and immediate visibility updates; potential flicker on rapid switches.
- Guard condition suppresses display in some multi-screen transitions (`dialog.visible && screen != Workspace.activeScreen`), which may be surprising behavior depending on UX intent.

**Study notes**
- Key area for deeper verification: directional arrow conditions for non-trivial grid moves (row/column transitions).
- Config and runtime interaction points are concentrated in `loadConfig()`, `onConfigChanged`, and `show()`.
- If auditing behavior, test with:
  - `TextOnly=true/false`
  - different `desktopGridWidth/Height`
  - rapid repeated switches
  - multi-screen active/inactive screen changes

