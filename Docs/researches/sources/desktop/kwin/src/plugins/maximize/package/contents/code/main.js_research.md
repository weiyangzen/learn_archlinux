# Research: sources/desktop/kwin/src/plugins/maximize/package/contents/code/main.js

Source group: `group-011356-82fc6349d454`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/maximize/package/contents/code/main.js`

### Purpose
Implements a KWin JavaScript effect that animates maximize/unmaximize transitions. It blends a cross-fade of the previous frame with size/translation animation so the window appears to smoothly scale into its new maximized geometry.

### Important Symbols / Configuration
- `class MaximizeEffect`: main controller that wires KWin signals and animation lifecycle.
- `loadConfig()`: sets `this.duration = animationTime(250)`; default base duration is 250ms and respects global animation speed scaling.
- `manage(window)`: attaches per-window handlers:
  - `windowFrameGeometryChanged`
  - `windowMaximizedStateChanged`
  - `windowMaximizedStateAboutToChange`
- `window.oldGeometry`: temporary snapshot taken before maximize state change.
- `window.maximizeAnimation1`: size + translation animation handle.
- `window.maximizeAnimation2`: cross-fade animation handle.
- `restoreForceBlurState(window)`: clears `Effect.WindowForceBlurRole` when animation ends.

### Dependencies
Relies on KWin effect scripting globals/APIs:
- Global objects/signals: `effect`, `effects`, `effects.stackingOrder`, `effects.windowAdded`.
- Animation API: `animate(...)`, `cancel(...)`, `retarget(...)`, `animationTime(...)`.
- Effect enums/roles: `Effect.Size`, `Effect.Translation`, `Effect.CrossFadePrevious`, `Effect.WindowForceBlurRole`.
- Easing: `QEasingCurve.OutCubic`.

### Integration Role
- Plugin initializes immediately via `new MaximizeEffect();`.
- Hooks existing windows and future windows, so behavior applies session-wide.
- Uses the “about to change” signal to capture pre-change geometry and start cross-fade setup.
- Uses the “changed” signal to run main geometry transform animation.
- Uses `effect.animationEnded` to clean blur forcing after animation completion.

### Risks / Edge Cases
- State is stored directly on `window` objects (`oldGeometry`, animation handles), which can be fragile if other scripts/plugins use same ad-hoc properties.
- `restoreForceBlurState` unconditionally clears blur role on animation end; if multiple effects manipulate blur role, ordering conflicts are possible.
- Geometry-change cancellation logic is defensive, but mid-animation resizes can still produce abrupt stop (intentional tradeoff).
- `retarget(window.maximizeAnimation2, ...)` assumes a valid existing animation handle in some paths; code generally guards this but behavior depends on KWin API semantics.

### Study Notes
- Two-phase animation design:
  1. Pre-change: prepare cross-fade from old frame.
  2. Post-change: animate size + center-corrected translation into final geometry.
- Translation formula compensates for center shift between old/new sizes to keep visual motion natural.
- The explicit “align all animations to same end frame” retarget call is important to prevent premature blur-role cleanup artifacts.

