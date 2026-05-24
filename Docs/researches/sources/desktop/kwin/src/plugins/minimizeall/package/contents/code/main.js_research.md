# Research: sources/desktop/kwin/src/plugins/minimizeall/package/contents/code/main.js

Source group: `group-011359-006d9e576907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/minimizeall/package/contents/code/main.js`

### Purpose
Implements a KWin script plugin that toggles minimizing windows (all, all on active screen, all others, all others on active screen), with behavior to restore only windows previously minimized by this script.

### Important symbols / configuration
- `registeredBorders`: Tracks screen-edge activations registered via config so they can be cleanly re-registered.
- `isRelevant(window)`: Filters to windows that are:
  - `minimizable`
  - on current desktop for that window’s output (or on all desktops)
  - in current activity (or all activities)
- `minimizeWindows(windows)`: Core toggle logic.
  - Decides mode: if any relevant window is not minimized, action is “minimize”; otherwise “restore scripted-only.”
  - Sorts windows by active state + stacking order to preserve usable focus ordering.
  - Uses `window.minimizedByScript` marker to avoid unminimizing windows minimized by user/other logic.
- `minimizeWindowsRestoreFocus(windows)`: After restore, selects a surviving window in reverse order to repair focus.
- Commands:
  - `minimizeAllWindows()`
  - `minimizeAllWindowsActiveScreen()`
  - `minimizeAllOthers()`
  - `minimizeAllOthersActiveScreen()`
- `init()`:
  - Unregisters previous edges, parses `readConfig("BorderActivate", "")`, registers each finite border with `registerScreenEdge(..., minimizeAllWindows)`.
- Shortcut registration:
  - `Meta+Shift+D`: Minimize all
  - `Meta+Shift+O`: Minimize all others
  - Two additional commands with empty default shortcuts.
- Reactive config:
  - `options.configChanged.connect(init)` enables live reconfiguration.

### Dependencies
Relies on KWin scripting globals/APIs:
- `workspace` (`windowList`, `activeWindow`, `activeScreen`, desktop/activity access)
- `registerShortcut`
- `registerScreenEdge` / `unregisterScreenEdge`
- `readConfig`
- `options.configChanged`

### Integration role
This is the runtime behavior file for the `minimizeall` KWin plugin package. It binds user-facing triggers (shortcuts + optional screen-edge activation) to window state transitions while attempting non-destructive restore semantics through script-local tagging.

### Risks / edge cases
- `window.minimizedByScript` is a dynamic property; collisions or external mutation could break restore semantics.
- Focus restoration depends on current `workspace.windowList()` membership and ordering; race conditions with closing/moving windows may produce unexpected focus.
- Desktop/activity relevance is evaluated at action time; cross-screen/current-desktop logic may feel non-intuitive on complex multi-monitor setups.
- Border config parsing silently ignores invalid entries (safe, but hard to diagnose misconfiguration).

### Study notes
- The “toggle” decision is global per invocation (`minimize` flag), not per-window.
- Restore only affects windows previously minimized by this script; this is the key behavioral contract.
- Sorting is central to preserving topmost/active window behavior when minimizing/restoring.
- `init()` is idempotent by explicit unregister-then-register, important for config hot-reload correctness.

