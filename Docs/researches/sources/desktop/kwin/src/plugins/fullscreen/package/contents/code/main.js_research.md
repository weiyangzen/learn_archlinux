# Research: sources/desktop/kwin/src/plugins/fullscreen/package/contents/code/main.js

Source group: `group-011326-1434e5d8be5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/fullscreen/package/contents/code/main.js`

### Purpose
Implements KWin’s fullscreen transition effect logic in JavaScript. It watches window geometry/fullscreen changes and animates size/position (plus optional cross-fade) when a window enters/exits fullscreen.

### Important Symbols / Configuration
- `class FullScreenEffect`
  - Central controller for signal wiring and animation lifecycle.
- `constructor()`
  - Connects:
    - `effect.configChanged` -> `loadConfig()`
    - `effect.animationEnded` -> `restoreForceBlurState(window)`
    - `effects.windowAdded` -> `manage(window)`
  - Also calls `manage()` for existing windows in `effects.stackingOrder`.
- `loadConfig()`
  - Sets `this.duration = animationTime(250)` (default base 250ms, scaled by global animation settings).
- `manage(window)`
  - Subscribes per-window signals:
    - `windowFrameGeometryChanged`
    - `windowFullScreenChanged`
- `onWindowFullScreenChanged(window)`
  - Guard: returns if window not visible or missing `oldGeometry`.
  - Forces blur during transition via `Effect.WindowForceBlurRole`.
  - Tracks `oldGeometry`/`olderGeometry`.
  - Attempts `retarget()` on existing `fullScreenAnimation1`; otherwise cancels/recreates size+position animation.
  - Creates `fullScreenAnimation2` (`Effect.CrossFadePrevious`) when not resizing (`!window.resize`).
- `onWindowFrameGeometryChanged(window, oldGeometry)`
  - If geometry diverges from tracked `oldGeometry` during active animation, cancels cross-fade animation2.
  - Updates geometry history fields.
- `restoreForceBlurState(window)`
  - Clears forced blur role after animation end.

### Dependencies
- KWin effect scripting globals/APIs: `effect`, `effects`, `animate`, `cancel`, `retarget`, `animationTime`.
- KWin/Qt enums and curves: `Effect.Size`, `Effect.Position`, `Effect.CrossFadePrevious`, `Effect.WindowForceBlurRole`, `QEasingCurve.OutCubic`.
- Relies on window object signal/data interface (`setData`, geometry fields, fullscreen/resize flags).

### Integration Role
This is the entrypoint for the fullscreen plugin (`new FullScreenEffect();`). It integrates with compositor event streams and per-window state to provide smooth fullscreen transitions while preserving visual continuity (size/position interpolation + previous-frame cross-fade + temporary blur forcing).

### Risks / Edge Cases
- Per-window custom fields (`oldGeometry`, `olderGeometry`, `fullScreenAnimation1/2`) are dynamically attached; correctness depends on signal ordering and initialization.
- `couldRetarget` is overwritten by successive retarget calls; mixed success between animation components may be masked.
- Blur is forced on fullscreen change and cleared on `animationEnded`; if animation lifecycle is interrupted unexpectedly, blur cleanup relies on that signal behavior.
- Uses loose equality (`==`) for geometry dimension compare; likely harmless here but less strict.

### Study Notes
- Geometry center-based position animation (`x + width/2`, `y + height/2`) suggests KWin animates window transforms from center points.
- Dual-animation model:
  - `fullScreenAnimation1`: structural transition (size/position).
  - `fullScreenAnimation2`: visual blend from previous frame, canceled if a real resize update conflicts.
- Good file to cross-reference with other KWin effect scripts to understand common patterns for `retarget()` and animation cancellation policy.

