# Research: sources/desktop/kwin/src/plugins/windowview/qml/Main.qml

Source group: `group-011430-53cf346f2dc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/kwin/src/plugins/windowview/qml/Main.qml](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/plugins/windowview/qml/Main.qml)

- **Purpose**
  - Main QML scene for KWin’s Window View effect UI on one target screen.
  - Orchestrates entry/exit animation, background blur/dim, search/filter input, window grid interaction, and deactivation behavior.

- **Important symbols / configuration**
  - `effect` and `targetScreen` are read from `KWinComponents.SceneView`; most behavior is driven by `effect` state (`mode`, `searchText`, `animationDuration`, `ignoreMinimized`, `selectedIds`).
  - Local state:
    - `animationEnabled` toggled once in `start()`.
    - `organized` controls whether UI is in active arranged mode (drives opacity/blur/transitions).
  - Keyboard handling:
    - `Esc` deactivates effect.
    - Arrow keys switch adjacent view via `effect.getView(...)` + `effect.activateView(...)`.
    - Search field forwards keys to heap; Enter activates only item when count is 1.
  - Visual layers:
    - `DesktopBackground` with `FastBlur(radius: organized ? 64 : 0)`.
    - Dimming `Rectangle` (`opacity 0.75` when organized) and tap-to-deactivate.
    - Empty-state `Loader` shows “No Matches” vs “No Windows” based on `effect.searchText`.
  - Window list core:
    - `WindowHeap` with `WindowFilterModel` filter by activity, optional desktop-by-mode, screen, search text, minimized policy, and window type mask excluding dock/desktop/notifications.
    - `showOnly` switches between `"activeClass"` modes and explicit selected IDs.
    - Delegate supports swipe-down/middle-click close; activation deactivates effect.
  - Extra dock rendering:
    - `Instantiator` builds `WindowThumbnail` for dock windows only, positioned in screen-local coordinates, hidden when organized.

- **Dependencies**
  - Qt/QML: `QtQuick`, `QtQuick.Layouts`, `Qt5Compat.GraphicalEffects`.
  - KDE/KWin modules: `org.kde.kwin`, `org.kde.kwin.private.effects`, `org.kde.KWin.Effect.WindowView`.
  - UI libs: `Kirigami`, `PlasmaExtras`.
  - Local/custom types assumed from plugin context: `WindowHeap`, `WindowHeapDelegate`.

- **Integration role**
  - Serves as the UI bridge between C++ effect backend (`effect`, scene/screen/workspace/window models) and interactive QML presentation.
  - Centralizes user input (keyboard, tap, gestures) and maps it to effect lifecycle actions (activate view, close window, deactivate effect).

- **Risks / edge cases**
  - Focus routing is delicate; file already notes `activeFocus` unreliability in QML effects.
  - Heavy blur + many animated thumbnails could affect performance on weaker GPUs.
  - Behavior depends on multiple `mode` branches; enum additions/regressions can silently break filtering/showOnly logic.
  - Coordinate assumptions for dock thumbnails (`window.x/y - screen.geometry.x/y`) may be sensitive with complex multi-screen layouts.
  - Immediate close actions (`window.closeWindow()`) on gesture/middle-click need robust backend handling for special windows.

- **Study notes**
  - Inspect C++ effect API for `mode`, `selectedIds`, `getView()`, and `activateView()` contracts.
  - Review `WindowHeap`/`WindowHeapDelegate` internals to understand selection, activation, and gesture state (`downGestureProgress`, `gestureInProgress`).
  - Validate behavior across:
    - multi-monitor setups,
    - empty and filtered results,
    - minimized-window inclusion toggle,
    - class-based modes vs selected ID modes.

