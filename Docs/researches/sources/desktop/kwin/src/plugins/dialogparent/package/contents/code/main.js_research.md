# Research: sources/desktop/kwin/src/plugins/dialogparent/package/contents/code/main.js

Source group: `group-011299-7857f1884a99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/dialogparent/package/contents/code/main.js`

**Purpose**
- Implements KWin’s “dialog parent” visual effect: when a modal dialog is active, its parent/main window(s) are dimmed (reduced saturation and brightness), then restored when modality ends.
- Reacts to runtime events (window added/closed, modality changes, desktop changes, fullscreen/color-picker state) to keep dimming state consistent.

**Important symbols / configuration**
- `dialogParentEffect.duration = animationTime(300)`: base transition duration (theme/system-scaled).
- `windowAdded(window)`: wires per-window signal handlers and applies effect immediately for already-modal windows.
- `dialogGotModality(window)` / `dialogLostModality(window)`: entry/exit handlers for modality; iterate `window.mainWindows()`.
- `startAnimation(window)`: creates saturation/brightness animation (`to: 0.4`, `to: 0.6`).
- `cancelAnimationInstant(window)`: hard-cancel and remove animation handle.
- `cancelAnimationSmooth(window)`: tries reverse playback via `redirect(..., Effect.Backward)`.
- `globallyInhibited()`: disables dimming when `effects.hasActiveFullScreenEffect` or `effects.colorPickerActive`.
- `refreshWindowEffect(window)`: central reconciliation logic for inhibition + modality.
- `init()`: connects global KWin effect signals and bootstraps existing windows.

**Dependencies**
- KWin effect scripting globals/APIs: `effects`, `effect`, `set`, `cancel`, `animationTime`, `Effect`, signal `.connect(...)`.
- Also uses `redirect(...)` and `complete(...)` (not listed in the top `/*global*/` comment, but expected from KWin JS runtime).

**Integration role**
- Sits in the compositor effect chain and updates window visual state based on modal relationships.
- Explicitly accounts for ordering with fullscreen effects (comment in `desktopChanged`): if inhibited, it avoids applying dimming.
- Ensures existing windows are initialized on load, not only newly created ones.

**Risks / edge cases**
- Likely typo/cleanup bug in `cancelAnimationSmooth`: `delete window.dialogParentEffect;` should probably target `window.dialogParentAnimation`; stale handle risk.
- `restartAnimation()` calls `complete(window.dialogParentAnimation)` immediately after `startAnimation()`, which may effectively jump to end state rather than animate; likely intentional for instant re-apply, but worth validating UX intent.
- Uses ad-hoc property attachment (`window.dialogParentAnimation`) on window objects; collision/lifecycle assumptions depend on KWin script object semantics.
- `windowModalityChanged` delegates to `refreshWindowEffect(window)`; behavior correctness depends on whether the emitted `window` is dialog vs parent at each transition.

**Study notes**
- Trace lifecycle by event: `windowAdded` → modality/desktop/minimize changes → `start/cancel`.
- Verify API contract for `redirect()` and `complete()` in current KWin scripting docs.
- Validate the suspected deletion typo against neighboring effects/plugins for canonical cleanup pattern.
- Confirm behavior under multi-desktop + multi-screen + fullscreen transitions, since this file explicitly tries to reconcile those states.

