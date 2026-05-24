# Research: sources/desktop/kwin/src/plugins/overview/qml/DesktopView.qml

Source group: `group-011368-6cd07e957bdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/overview/qml/DesktopBar.qml`
- **Purpose:** Renders the virtual desktop strip (thumbnails + names + add/remove controls) used in Overview, with keyboard/mouse/drag interactions.
- **Important symbols/config:**
  - `desktopHeight/desktopWidth/columnHeight/columnWidth`: thumbnail sizing derived from `targetScreen.geometry`.
  - `desktopModel` alias + `desktopRepeater`: source of desktops and count (`desktopCount`).
  - `activate()` toggles between switching desktop and deactivating effect if already selected.
  - `remove()` handles focus handoff before deleting desktop.
  - Inline `Highlight` component drives active/hover visual state.
  - `DropArea` supports moving windows onto desktops and creating desktop-on-drop via add button.
- **Dependencies:**
  - QtQuick/Controls/Layouts + `Qt5Compat.GraphicalEffects` (`OpacityMask`).
  - KDE modules: `org.kde.kirigami`, `org.kde.kwin`, `org.kde.kwin.private.effects`, `org.kde.plasma.components`.
  - Uses external context objects (`effect`, `targetScreen`, `desktopModel.maximum`, `heap.dragActive`).
- **Integration role:** Acts as the desktop selector/editor control surface for `Main.qml`; each desktop preview is drawn by `DesktopView.qml`.
- **Risks/edge cases:**
  - `DropArea.onDropped` references `drag.source` inside `drop` handler; scope confusion can be error-prone.
  - Renaming uses immediate assignment on `editingFinished`; no validation/duplicate-name handling.
  - Potential parsing/style fragility in `PC3. ToolTip.delay` spacing.
  - Delete button visibility depends on hover/tablet/touch + `heap.dragActive`; UX may differ by input mode.
- **Study notes:**
  - Verify RTL focus navigation paths (`LayoutMirroring.enabled` with left/right key handlers).
  - Trace desktop model API (`create/remove/maximum`) in C++ side for constraints/signals.
  - Check accessibility coverage beyond add button (`Accessible.name` only set there).

### `sources/desktop/kwin/src/plugins/overview/qml/DesktopView.qml`
- **Purpose:** Lightweight desktop thumbnail renderer: draws all non-minimized windows for a specific desktop/screen/activity.
- **Important symbols/config:**
  - Required props: `windowModel`, `desktop`.
  - `KWinComponents.WindowFilterModel` filters by `currentActivity`, `desktop`, `targetScreen.name`.
  - `WindowThumbnail` maps window geometry into screen-local coords via `- targetScreen.geometry.{x,y}`.
- **Dependencies:**
  - `QtQuick`, `org.kde.kwin`.
  - Relies on `targetScreen` being in parent context (provided by `Main.qml`/scene root).
- **Integration role:** Embedded by `DesktopBar.qml` to show per-desktop mini previews; read-only visualization (no interactions here).
- **Risks/edge cases:**
  - Hard dependency on context property `targetScreen`; breaks if reused standalone.
  - Only `minimized` is filtered at view level; hidden/special window handling delegated to model defaults.
- **Study notes:**
  - Compare this filter setup with main `WindowHeap` filters to understand why previews and interactive heaps may differ.

### `sources/desktop/kwin/src/plugins/overview/qml/Main.qml`
- **Purpose:** Core Overview/Grid scene controller for one screen: state machine, animations, desktop grid layout, window heaps, search, keyboard/wheel navigation, drag-and-drop, and exit behavior.
- **Important symbols/config:**
  - State model: `overviewVal`/`gridVal` with states `initial/grid/overview/partial*/transition`.
  - Navigation logic: `currentDesktopIndex()`, `selectNext(direction)`, `switchTo(desktop)`, extensive `Keys.onPressed`.
  - Layout strategy: derives `rows/columns/desktops`, `minX/minY/maxWidth/maxHeight`, and per-desktop transforms (`Scale`/`Translate`) for overview↔grid interpolation.
  - `allDesktopHeaps` repeater: each desktop gets `mainBackground` + `WindowHeap` with filtered model and DnD behavior.
  - Search integration: `PlasmaExtras.SearchField` + `Milou.ResultsView`; uses `effect.searchText`.
  - Lifecycle: on completion freezes `verticalDesktopBar` binding to avoid side switching during interaction.
- **Dependencies:**
  - QtQuick + GraphicalEffects + Layouts.
  - KDE modules: Kirigami, KWin components/private effects, Milou, Plasma components/extras, KCM utils.
  - Key internal components: `DesktopBar`, `WindowHeap`, `WindowHeapDelegate`.
- **Integration role:** Orchestrator that binds KWin effect backend (`SceneView.effect`) to all UI pieces; this is the plugin’s primary interaction layer.
- **Risks/edge cases:**
  - High coupling to global effect/workspace state; subtle regressions possible when gesture factors update asynchronously.
  - Multiple input paths (keys, wheel, tap, drag) can race on current desktop and deactivation.
  - Search mode changes focus/selection aggressively (`resetSelected` + `selectNextItem` on text change).
  - DnD paths modify window desktop assignments in several places (drop areas + out-of-screen signal), increasing consistency risk.
- **Study notes:**
  - Validate transition math under rapid desktop add/remove (`desktopJustCreated` timer workaround suggests prior jitter issue).
  - Review `WindowHeap` contract (selection, layout mapping, drag APIs) for correctness assumptions used here.
  - Inspect effect-side signals (`desktopOffsetChanged`, gesture flags/factors) to understand animation timing guarantees.

