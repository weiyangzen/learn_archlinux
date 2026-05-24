# Research: sources/desktop/kwin/src/plugins/logout/package/contents/code/main.js

Source group: `group-011351-3eeaa5b8c0fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/logout/package/contents/code/main.js`

### Purpose
Implements a small KWin scripted effect for the logout greeter window: fade in on open and fade out on close.

### Important symbols / configuration
- `logoutEffect`: singleton object holding all behavior.
- `isLogoutWindow(window)`: hard-coded filter by `window.windowClass === "ksmserver-logout-greeter ksmserver-logout-greeter"`.
- `opened(window)`: starts an opacity animation from `0.0 -> 1.0` over `animationTime(800)`.
- `closed(window)`: starts an opacity animation from `1.0 -> 0.0` over `animationTime(400)`.
- `window.inAnimation` / `window.outAnimation`: ad-hoc per-window handles used to cancel conflicting animations.
- `init()`: connects handlers to `effects.windowAdded` and `effects.windowClosed`, then immediately invoked via `logoutEffect.init()`.

### Dependencies
- KWin scripting runtime globals/APIs:
  - `effects.windowAdded`, `effects.windowClosed` signals
  - `animate(...)`, `cancel(...)`
  - `animationTime(...)`
  - `Effect.Opacity`
- Depends on window object exposing `windowClass` and accepting attached custom properties (`inAnimation`, `outAnimation`).

### Integration role
- Plugin entrypoint under KWin logout effect package.
- Reacts to compositor window lifecycle events and scopes behavior to the logout greeter class only.
- Provides UX polish during session termination without affecting unrelated windows.

### Risks / caveats
- Brittle class match: exact string compare can break if class format/name changes.
- State stored directly on `window` object; assumes no collisions with other scripts/effects.
- No explicit cleanup on animation completion (handles are deleted only when opposite transition starts), which may leave stale properties.
- Uses fixed nominal durations (800/400) except for global animation scaling via `animationTime(...)`.

### Study notes
- Pattern to note: cancel opposite animation before starting new one to avoid visual conflict.
- This is a minimal event-driven effect script; useful reference for KWin signal hookup and opacity animation API usage.


