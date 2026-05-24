# Research: sources/desktop/kwin/src/plugins/frozenapp/package/contents/code/main.js

Source group: `group-011323-0d222a829e69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/frozenapp/package/contents/code/main.js`

### Purpose
Implements a KWin scripted effect that visually marks unresponsive windows by reducing saturation and increasing brightness, then restores normal appearance when responsiveness returns.

### Important Symbols / Configuration
- `frozenAppEffect`: singleton-like object holding state and handlers.
- `inDuration = animationTime(1500)`: default transition time when a window becomes unresponsive.
- `outDuration = animationTime(250)`: default transition time when it becomes responsive again.
- `loadConfig()`: currently resets durations to fixed values (no external config read in this file).
- `window.unresponsiveAnimation`: per-window handle for active effect animation.
- Animation primitives:
  - `set(...)`: applies persistent effect state (used for “frozen” look).
  - `animate(...)`: transient animation back to normal.
  - `cancel(...)`: stops active animation handle.
- Effect channels:
  - `Effect.Saturation` (`to: 0.1` when frozen, back to `1.0`).
  - `Effect.Brightness` (`to: 1.5` when frozen, back to `1.0`).

### Event Wiring / Behavior Flow
- On `windowAdded`:
  - Connects to `minimizedChanged`, `windowUnresponsiveChanged`, and `windowDesktopsChanged`.
  - Cancels/restarts effect across minimize/unminimize and desktop changes.
  - If already unresponsive, immediately applies frozen style (`startAnimation(window, 1)`).
- On unresponsive transition:
  - `windowBecameUnresponsive()` guards against duplicate starts.
  - `startAnimation()` skips invisible windows.
- On responsive transition:
  - `windowBecameResponsive()` cancels persistent handle, then animates back with `outDuration`.
- On `desktopChanged`:
  - Iterates `effects.stackingOrder`, filters by `screen`, cancels and restarts where relevant.
- On `windowClosed`:
  - Cancels any active handle; if still marked unresponsive, forces responsive restoration path.

### Dependencies
- KWin effect scripting runtime globals/APIs:
  - `effects` (`windowAdded`, `windowClosed`, `desktopChanged`, `stackingOrder`)
  - `animationTime`, `set`, `animate`, `cancel`
  - `Effect` enum and window object signals/properties.
- No imports in this script; relies on host-provided environment.

### Integration Role
- Plugin entry script (`main.js`) for the `frozenapp` effect package.
- Hooks into compositor/window lifecycle globally at `init()`.
- Applies non-geometric visual feedback only; does not manage window state beyond effect handles.

### Risks / Edge Cases
- Signal lifecycle/disconnect handling is not explicit here; relies on host cleanup semantics.
- `loadConfig()` is static reset-only; user-tunable behavior is not evident in this file.
- Repeated desktop/minimize events cause frequent cancel/restart calls; likely intentional but can increase churn.
- Uses custom per-window property (`unresponsiveAnimation`); assumes no conflict with other scripts using same field.

### Study Notes
- Key pattern: persistent state via `set()` + explicit rollback via `animate()`.
- Good example of defensive guards (`!window.visible`, existing-handle checks, null-window checks).
- If extending behavior, trace interactions among `cancelAnimation()`, `restartAnimation()`, and `unresponsiveChanged()` first to avoid duplicate/competing animations.

