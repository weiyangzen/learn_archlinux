# Research: sources/desktop/kwin/src/plugins/fade/package/contents/code/main.js

Source group: `group-011310-9606401de2ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/fade/package/contents/code/main.js`

### Purpose
Implements KWin’s fade effect plugin logic for window open/close transitions. It attaches to compositor/window lifecycle signals and applies opacity animations when eligible windows are added or closed.

### Important Symbols / Configuration
- `blacklist`: Map of `windowClass -> [tags]` controlling exclusions.
  - Empty tag list means exclude all windows of that class.
  - Used to avoid conflicts with specialized effects (logout/login/splash) and specific Spectacle region editor behavior.
- `FadeEffect` class:
  - `constructor()`: Connects handlers to:
    - `effect.configChanged`
    - `effects.windowAdded`
    - `effects.windowClosed`
    - `effects.windowDataChanged`
  - `loadConfig()`:
    - `FadeInTime` default `150`
    - `FadeOutTime` default `150`, then multiplied by `4` (close fade intentionally slower).
  - `static isFadeWindow(w)`: Eligibility gate.
    - Rejects blacklisted classes/tags, popups, unmanaged/invisible/outline windows.
    - Rejects windows grabbed by other effects for add/close roles.
    - Allows only `normalWindow` or `dialog`.
  - `onWindowAdded(window)`: Starts fade-in (`opacity 0.0 -> 1.0`) unless fullscreen effect active.
  - `onWindowClosed(window)`: Starts fade-out (`opacity -> 0.0`, `OutQuart`) unless fullscreen effect active or close animation skipped.
  - `onWindowDataChanged(window, role)`: Cancels running fade animations if another effect grabs add/close roles mid-flight.
- `new FadeEffect();`: Plugin bootstrap.

### Dependencies
- KWin script runtime globals/APIs:
  - `effect`, `effects`, `Effect`, `QEasingCurve`
  - `animationTime()`, `animate()`, `cancel()`
- Event model from KWin effect system (signal/slot-style `.connect`).

### Integration Role
Acts as a general-purpose baseline transition effect in KWin’s effects stack, while explicitly yielding to:
- fullscreen effects (`effects.hasActiveFullScreenEffect`)
- role-grabbing effects for added/closed windows
- specialized session/splash effects via blacklist

This coordination prevents double-animation and effect conflicts.

### Risks / Edge Cases
- Hardcoded blacklist keys (`windowClass`, tags) may drift if upstream app identifiers change.
- `fadeOutTime` multiplier (`* 4`) is implicit policy; tuning may impact UX consistency with other effects.
- State stored on `window` object (`fadeInAnimation`, `fadeOutAnimation`) assumes no naming collisions with other scripts.
- Cancellation logic depends on timely `windowDataChanged` role events; missed events could leave stale animation references.

### Study Notes
- Compare this effect’s eligibility and grab-role behavior with other KWin effects to understand conflict-resolution conventions.
- Verify how `windowClass` string format is composed (`"instance class"`-style) since blacklist matching is exact.
- Review KWin scripting docs for lifecycle guarantees around `window.deleted`, `managed`, and grab roles.

