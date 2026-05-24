# Research: sources/desktop/kwin/examples/quick-script/package/contents/ui/main.qml

Source group: `group-010945-887661799c4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/examples/quick-script/package/contents/ui/main.qml`

### Purpose
QML example UI for a KWin quick script that maintains a visual stack of selected window thumbnails. A global shortcut toggles whether the current active window is included; tapping a thumbnail re-activates that window.

### Important symbols and configuration
- `Window { id: root }`
  - Transparent, frameless, bypass-WM overlay:
    - `color: "transparent"`
    - `flags: Qt.BypassWindowManagerHint | Qt.FramelessWindowHint`
    - `_q_showWithoutActivating: true` (internal hint-style property to avoid activation side effects)
  - Visibility/layout:
    - `visible: listModel.count > 0`
    - Fixed thumbnail size from `Kirigami.Units.gridUnit * 10`
    - Window anchored to right side of current screen (`x`, `y` based on `Screen`).
- `ListModel { id: listModel }`
  - Stores objects like `{ "window": <KWin window object> }`.
- `ListView`
  - `model: listModel`, semi-transparent (`opacity: 0.5`).
  - Delegate: `KWinComponents.WindowThumbnail` with `client: model.window`.
  - `TapHandler` sets `KWinComponents.Workspace.activeWindow = client`.
  - 3D-like visual via `Rotation` transform (`angle: -30` around Y axis).
- Functions:
  - `toggle()`:
    - Reads `Workspace.activeWindow`.
    - Removes it from model if present, otherwise appends it.
  - `remove(window)`:
    - Removes matching entries when a window disappears.
- Shortcut wiring:
  - `KWinComponents.ShortcutHandler`
    - `sequence: "Meta+Ctrl+T"`
    - `onActivated: toggle()`.
- Lifecycle hook:
  - `Component.onCompleted`: connects `Workspace.windowRemoved` to `remove`.

### Dependencies
- Qt/QML: `QtQuick`, `QtQuick.Window`.
- KDE: `org.kde.kirigami` (unit sizing), `org.kde.kwin` as `KWinComponents` (window thumbnails, workspace, shortcut handler).
- Runtime assumes KWin scripting environment where `Workspace`, window objects, and thumbnail component are valid.

### Integration role
Acts as the presentation and interaction layer of the example quick script package. It demonstrates:
- Binding to KWin workspace state.
- Tracking window lifecycle with signal connection.
- Exposing a user-triggered workflow via global shortcut.
- Rendering live window previews in a lightweight overlay.

### Risks / edge cases
- `remove(window)` continues loop after `listModel.remove(i)`; with duplicates this can skip adjacent items due to index shift.
- Stores live window object references in `ListModel`; correctness depends on timely `windowRemoved` signal delivery.
- Uses `_q_showWithoutActivating` (private-style naming), which may be less stable across Qt versions.
- Overlay placement/sizing is single-column and screen-height-clamped; many thumbnails may become less usable without scrolling affordance tuning.

### Study notes
- Good reference for KWin QML scripting APIs: `Workspace.activeWindow`, `Workspace.windowRemoved`, `WindowThumbnail`, `ShortcutHandler`.
- Demonstrates compact model-driven toggling logic for object identity (`==` against window handle).
- Useful pattern for non-activating utility overlays (transparent + frameless + bypass WM + explicit visibility).

