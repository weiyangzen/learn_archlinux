# Research: sources/desktop/kwin/src/plugins/windowaperture/package/contents/code/main.js

Source group: `group-011426-e5e935d3c633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/windowaperture/package/contents/code/main.js`

**Purpose**
- Implements a KWin “show desktop” effect that moves eligible windows toward screen corners while fading them out, then restores them when leaving show-desktop.
- Supports both normal trigger (`showingDesktopChanged`) and gesture-driven realtime progress on screen edges.

**Important Symbols / Configuration**
- `badBadWindowsEffect`: singleton object holding state and handlers.
- `duration`: animation length via `animationTime(250)`; refreshed in `loadConfig()`.
- `showingDesktop`: tracks current show-desktop state.
- `offToCorners(showing, frozenTime)`: core algorithm and animation orchestration.
- Per-window transient fields:
  - `w.apertureDistances`: temporary corner distance scores.
  - `w.apertureCorner`: assigned corner index `0..3`.
  - `w.offToCornerId`: animation handle for cancellation/redirect/freeze.
- `realtimeScreenEdgeCallback(...)`: maps edge drag distance to `frozenTime` within animation duration.
- `init()`: wires signals and registers realtime screen edges from `touchEdgesForAction("show-desktop")`.

**Dependencies**
- KWin scripting globals/APIs: `effect`, `effects`, `Effect`, `QEasingCurve`, `animationTime`, `animate`.
- Animation-control helpers expected in runtime: `set`, `cancel`, `redirect`, `freezeInTime`, `registerRealtimeScreenEdge`.
- Event sources:
  - `effects.showingDesktopChanged`
  - `effect.animationEnded`
  - touch-edge action mapping (`show-desktop`).

**Integration Role**
- Plugin-side JS entrypoint for the Window Aperture effect package.
- Reacts to compositor state changes, computes per-window target corners from stacking order and virtual screen geometry, then applies position+opacity animations.
- Handles cleanup on animation end to avoid stale per-window state.

**Risks / Edge Cases**
- Uses dynamic properties on window objects; relies on consistent cleanup paths to avoid stale IDs/state.
- Corner distribution is heuristic and not optimal; comments acknowledge non-optimal selection complexity/quality.
- Geometry assumptions are global (`virtualScreenGeometry`) and may behave oddly on unusual multi-screen layouts.
- Windows becoming invisible/visible mid-transition are special-cased; failures in `redirect/freezeInTime` fall back to re-animate, which may cause visual discontinuities.
- Iteration style `for (let i in edges)` over array-like results can be brittle if prototype pollution exists.

**Study Notes**
- Corner choice is two-pass:
  1. Reserve nearest windows for each corner.
  2. Distribute remaining windows by per-corner distance preference.
- Gesture path does not directly animate by progress; it repeatedly calls `offToCorners(true, time)` with a computed frozen animation time, effectively scrubbing.
- Restore path prefers reversing existing animation (`redirect(..., Effect.Backward)`) before spawning a fresh animation.

