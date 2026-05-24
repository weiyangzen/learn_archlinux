# Research: sources/desktop/kwin/src/plugins/sessionquit/package/contents/code/main.js

Source group: `group-011384-cc12eff15e42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/sessionquit/package/contents/code/main.js`

**Purpose**
- Implements a tiny KWin script/effect hook for logout/shutdown sessions.
- When the desktop window closes during `Globals.Quitting`, it grabs the closing window and starts a long no-op animation to keep a reference alive while session teardown proceeds.

**Important symbols / configuration**
- `quitEffect.closed(window)`: core handler for `effects.windowClosed`.
- Guard conditions:
  - `window.desktopWindow` must be true.
  - `effects.sessionState` must equal `Globals.Quitting`.
- `effect.grab(window, Effect.WindowClosedGrabRole)`: acquires ownership for handling this close transition.
- `animate({...})` call:
  - `duration: 30 * 1000` (30s timeout to outlast shutdown latency).
  - `type: Effect.Generic`.
  - `from: 0.0`, `to: 0.0` (intentional no visual change).
- `window.outAnimation`: stores animation handle/reference on the window object.
- `quitEffect.init()` wires `effects.windowClosed.connect(quitEffect.closed)`.

**Dependencies**
- KWin scripting runtime globals: `effects`, `effect`, `Effect`, `Globals`, `animate`.
- Event/signal API: `.connect(...)` on `effects.windowClosed`.
- Window object fields expected by KWin script API: `desktopWindow`, writable `outAnimation`.

**Integration role**
- Part of KWin’s `sessionquit` plugin package; activates automatically on script load.
- Acts as lifecycle control rather than visual effect: prevents immediate drop of close handling during quit, likely avoiding glitches/races while compositor/session is exiting.

**Risks / edge cases**
- Hardcoded 30s hold may be too short for pathological shutdowns or unnecessarily long in failures.
- Relies on global `effect`/`effects` objects being present and compatible with this API version.
- No disconnect/unload path shown; assumes script lifetime matches compositor lifetime.
- Silent no-op behavior if `grab` fails (could hide contention with other effects).

**Study notes**
- This is a “reference-holding” pattern: use `Effect.Generic` + constant values to keep an animation object alive without rendering change.
- Good candidate to compare with other KWin close/quit effects to understand grab-role conflicts and session-state transitions.

