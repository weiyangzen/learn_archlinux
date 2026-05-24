# Research: sources/desktop/kwin/src/plugins/scale/package/contents/code/main.js

Source group: `group-011374-ed3945bd11e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/scale/package/contents/code/main.js`

### Purpose
Implements KWin’s Scale effect for window open/close transitions: new windows scale+fade in, closing windows scale+fade out. It also decides which windows are eligible to animate and avoids conflicts with other effects.

### Important Symbols / Configuration
- `blacklist`: per-`windowClass` exclusion map; optional tag-level filtering.
  - Empty tag list means exclude all windows for that class.
  - `spectacle` excludes only `region-editor`.
- `ScaleEffect` class:
  - `constructor()`: hooks KWin effect/event signals.
  - `loadConfig()`: reads:
    - `Duration` (default `200`, converted via `animationTime()`),
    - `InScale` (default `0.8`),
    - `OutScale` (default `0.8`).
  - `static isScaleWindow(window)`: eligibility heuristic.
  - `setupForcedRoles()` / `cleanupForcedRoles()`: toggles blur/background contrast forcing during animation.
  - `slotWindowAdded()`: starts `scaleInAnimation` with `OutCubic`, scale from `inScale`, opacity from `0`.
  - `slotWindowClosed()`: starts `scaleOutAnimation` with `InCubic`, scale to `outScale`, opacity to `0`.
  - `slotWindowDataChanged()`: cancels animations when grab roles are claimed by other effects.
- Per-window state fields:
  - `window.scaleInAnimation`
  - `window.scaleOutAnimation`

### Dependencies
- KWin scripting globals/APIs: `effect`, `effects`, `Effect`, `animate`, `cancel`, `animationTime`, `QEasingCurve`.
- Window metadata/properties: `windowClass`, `tag`, `hasDecoration`, `popupWindow`, `lockScreen`, `outline`, `managed`, `normalWindow`, `dialog`, `visible`, `skipsCloseAnimation`.

### Integration Role
- Plugin entrypoint (`new ScaleEffect();`) for KWin effect package.
- Participates in compositor lifecycle via:
  - `windowAdded`, `windowClosed`, `windowDataChanged`
  - `configChanged`, `animationEnded`
- Cooperates with effect-grab role system (`WindowAddedGrabRole`, `WindowClosedGrabRole`) to avoid double-driving the same transition.

### Risks / Edge Cases
- Heuristic-based filtering (`hasDecoration`, class/tag checks) can misclassify unusual windows.
- Hardcoded blacklist may drift as app classes/tags change.
- Forced blur/contrast roles are cleaned on animation end or explicit cancellation paths; unexpected interruption paths could risk stale visual role data if not covered by `animationEnded`.
- Skips when `effects.hasActiveFullScreenEffect` is true, so behavior depends on global effect state.

### Study Notes
- This file is policy + orchestration, not rendering math.
- Key design pattern: guard early, animate only when ownership is clear, cancel on grab-role conflicts.
- Useful for understanding KWin effect cooperation model and window eligibility heuristics in script-level effects.

