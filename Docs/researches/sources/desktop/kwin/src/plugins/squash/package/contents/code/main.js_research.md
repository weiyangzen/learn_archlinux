# Research: sources/desktop/kwin/src/plugins/squash/package/contents/code/main.js

Source group: `group-011398-0eb2d02aa36d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/squash/package/contents/code/main.js`

**Purpose**
Implements the KWin “squash” minimize/unminimize effect in JavaScript: windows animate between their normal geometry and task-manager icon geometry with size, translation, and opacity transitions.

**Important symbols / configuration**
- `squashEffect.duration`: animation duration via `animationTime(250)` (respects global animation speed scaling).
- `loadConfig()`: reloads duration on `effect.configChanged`.
- `slotWindowMinimized(window)`: runs minimize animation (`QEasingCurve.InCubic`) to icon rect.
- `slotWindowUnminimized(window)`: runs reverse animation (`QEasingCurve.OutCubic`) from icon rect.
- `slotWindowAdded(window)`: attaches `window.minimizedChanged` handler per window.
- `restoreForceBlurState(window)`: clears `Effect.WindowForceBlurRole` after animation end.
- `init()`: wires all signals and backfills existing windows from `effects.stackingOrder`.
- Animation primitives used: `animate`, `redirect`, `cancel`, `Effect.Size`, `Effect.Translation`, `Effect.Opacity`.

**Dependencies**
- KWin effect scripting globals: `effect`, `effects`, `Effect`, `QEasingCurve`, `animationTime()`, `animate()`, `redirect()`, `cancel()`.
- Window object API: `geometry`, `iconGeometry`, `minimized`, `minimizedChanged`, `setData()`.

**Integration role**
This is the plugin entry script for the squash effect package. It hooks window lifecycle/minimize signals and coordinates animation state across minimize/unminimize transitions, including redirection when opposite-direction animation is already running.

**Risks / edge cases**
- Blur flag may remain set when no animation starts:
  - `WindowForceBlurRole` is set before icon-geometry validation; if `iconGeometry` is zero-sized, function returns without animation and without explicit restore.
- Redundant blur assignment:
  - `setData(Effect.WindowForceBlurRole, true)` is called twice in both minimize/unminimize paths.
- Signal contract assumption:
  - `effect.animationEnded` is connected to `restoreForceBlurState(window)`; correctness depends on signal argument actually being a window-like object accepted by `setData`.
- Connection accumulation risk is low but worth checking in host lifecycle:
  - each added window gets a `minimizedChanged` connection; behavior depends on whether KWin guarantees single `windowAdded` per window.

**Study notes**
- Verify KWin JS API docs for `effect.animationEnded` argument type and when it fires for canceled/redirected animations.
- Confirm intended lifetime semantics of `Effect.WindowForceBlurRole` and whether clearing should happen immediately on early-return paths.
- Check whether duplicate `setData(..., true)` calls are intentional or leftover duplication.

