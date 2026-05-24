# Research: sources/desktop/kwin/autotests/integration/data/anim-data-delete-effect/effect.js

Source group: `group-010901-d1769f2a5b2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/autotests/integration/data/anim-data-delete-effect/effect.js`

### Purpose
Test-side KWin effect script that starts a fade-out opacity animation when a window is added, then cancels that animation when it ends. It appears to exercise animation lifecycle handling (creation, end signal, cancellation) for integration tests.

### Important symbols / configuration
- `effects.windowAdded.connect(...)`
  - Hooks into the global “window added” event.
- `effect.animate(w, Effect.Opacity, 100, 1.0, 0.0)`
  - Starts an opacity animation on window `w`.
  - Parameters indicate animating `Opacity` over `100` (duration unit defined by KWin API) from `1.0` to `0.0`.
- `w.fadeAnimation = ...`
  - Stores returned animation handle/id on the window object for later control.
- `effect.animationEnded.connect(...)`
  - Global callback for animation completion.
- `cancel(w.fadeAnimation)`
  - Cancels the stored animation handle when end is reported.

### Dependencies
- KWin scripting runtime globals/APIs:
  - `effects`, `effect`, `Effect.Opacity`, `cancel(...)`.
- Signal/slot-style JS bindings exposed by KWin effects framework.

### Integration role
- Located under integration test data (`autotests/integration/data/...`), so this is likely loaded by a test harness, not production desktop config.
- Validates behavior around animation metadata and cleanup during/after deletion-like effect scenarios.

### Risks / edge cases
- `animationEnded` is global; callback cancels `w.fadeAnimation` without checking existence/type.
- Cancel-on-ended may be redundant by design, but likely intentional to verify cancellation safety on completed animations.
- Uses ad-hoc property injection (`w.fadeAnimation`), which can collide if other test scripts reuse same property name.

### Study notes
- Useful as a minimal reference for KWin effect scripting event flow:
  1. subscribe to `windowAdded`,
  2. start animation and keep handle,
  3. react to `animationEnded`,
  4. cancel/cleanup by handle.

