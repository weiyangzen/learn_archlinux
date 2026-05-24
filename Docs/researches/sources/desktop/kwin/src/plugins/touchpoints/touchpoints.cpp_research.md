# Research: sources/desktop/kwin/src/plugins/touchpoints/touchpoints.cpp

Source group: `group-011411-55067f5d8fd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/touchpoints/CMakeLists.txt`
- **Purpose**: Defines build inputs and linkage for the `touchpoints` built-in KWin effect plugin.
- **Important symbols/configuration**:
  - `touchpoints_SOURCES`: `main.cpp`, `touchpoints.cpp`.
  - `kwin_add_builtin_effect(touchpoints ...)`: registers it as a built-in effect target.
  - `target_link_libraries(... kwin KF6::GlobalAccel)`: links against KWin core and KDE global accelerator framework.
- **Dependencies**: KWin build macros/tooling, KWin effect runtime, KF6 GlobalAccel.
- **Integration role**: Build-system entry point that makes the effect available to KWin’s plugin/effect infrastructure.
- **Risks**: Minimal runtime risk; main risk is build/link breakage if source list or required libs drift.
- **Study notes**: `KF6::GlobalAccel` appears linked even though usage is not obvious in shown source; worth checking if historical or indirect requirement.

## `sources/desktop/kwin/src/plugins/touchpoints/main.cpp`
- **Purpose**: Plugin factory registration unit for the Touch Points effect.
- **Important symbols/configuration**:
  - `KWIN_EFFECT_FACTORY(TouchPointsEffect, "metadata.json.stripped")`: binds C++ effect class to plugin metadata.
- **Dependencies**: `touchpoints.h`, KWin effect factory macro machinery, generated `main.moc`.
- **Integration role**: Connects runtime plugin loading to `TouchPointsEffect` instantiation.
- **Risks**: Metadata filename mismatch (`metadata.json.stripped`) would break plugin registration/loading.
- **Study notes**: This file is intentionally thin; logic resides in `touchpoints.cpp`.

## `sources/desktop/kwin/src/plugins/touchpoints/metadata.json`
- **Purpose**: Declares plugin metadata for discovery/UI presentation and localization.
- **Important symbols/configuration**:
  - `Category: "Appearance"`, `Description`, `Name` (extensive translations).
  - `EnabledByDefault: false`: opt-in effect.
  - `License: "GPL"`.
- **Dependencies**: KPlugin metadata parser and KWin effect metadata consumption path.
- **Integration role**: Drives how the effect appears in settings/effect lists and whether it auto-enables.
- **Risks**:
  - Translation consistency/maintenance burden across many locales.
  - Metadata/schema mismatch can hide or mislabel the effect.
- **Study notes**: Behavioral tuning is not here; this is identity/presentation and default enablement only.

## `sources/desktop/kwin/src/plugins/touchpoints/touchpoints.cpp`
- **Purpose**: Implements touch event visualization as animated expanding/fading rings.
- **Important symbols/configuration**:
  - Event hooks: `touchDown`, `touchMotion`, `touchUp` append `TouchPoint` entries.
  - Animation lifecycle: `prePaintScreen` advances `TouchPoint::time` via `AnimationClock`, expires at `m_ringLife`.
  - Rendering: `paintScreen` draws rings per point/per ring index, using `computeAlpha` + `computeRadius`.
  - Backends: `drawCircleGl` for OpenGL compositing, `drawCircleQPainter` for QPainter compositing.
  - GL state setup/teardown: `paintScreenSetupGl` / `paintScreenFinishGl`.
  - Color assignment: `colorForId` maps touch IDs to rotating palette (`s_colors`).
- **Dependencies**:
  - KWin effect/render pipeline (`Effect`, `effects`, `RenderTarget`, `RenderViewport`).
  - OpenGL helpers (`GLVertexBuffer`, `ShaderManager`, blend state).
  - Qt containers/painting (`QList`, `QHash`, `QPainter`, `QColor`).
- **Integration role**: Participates in compositor frame loop (`prePaintScreen`/`paintScreen`/`postPaintScreen`) and input effect hooks to overlay touch feedback.
- **Risks**:
  - `touchUp` does not call `repaint()` directly; relies on ongoing frame cycle from existing points.
  - `m_latestPositions`/`m_colors` are never pruned on touch end, possible unbounded growth for high churn IDs.
  - `s_colorIndex` static state is process-global in function scope; deterministic but shared across instances.
  - GL fixed line width/blending behavior may vary by driver/backend.
- **Study notes**:
  - Ring spacing uses `m_ringLife / (m_ringCount * 3)`; useful lever for temporal overlap.
  - `postPaintScreen` always calls `repaint()` after compositing, sustaining animation while points exist.
  - Radius/alpha formulas allow negative values; guarded by `if (size > 0 && alpha > 0)` before drawing.

## `sources/desktop/kwin/src/plugins/touchpoints/touchpoints.h`
- **Purpose**: Declares `TouchPointsEffect` interface/state and exposes property readbacks.
- **Important symbols/configuration**:
  - Inherits `Effect`; overrides paint and touch callbacks plus `isActive`.
  - `Q_PROPERTY`: `lineWidth`, `ringLife`, `ringSize`, `ringCount` (read-only accessors).
  - Tunables (defaults): `m_ringCount=2`, `m_lineWidth=1.0`, `m_ringLife=300`, `m_ringMaxSize=20.0`.
  - State: `m_points`, `m_latestPositions`, `m_colors`, `AnimationClock m_clock`.
- **Dependencies**: KWin effect API (`effect/effect.h`), timeline clock (`effect/timeline.h`), Qt meta-object system (`Q_OBJECT`).
- **Integration role**: Defines contract KWin uses to invoke effect behavior and query active state/properties.
- **Risks**:
  - Properties are read-only in this class; runtime configurability likely requires external wiring not shown here.
  - State containers can accumulate if touch IDs are not reused.
- **Study notes**: Header cleanly maps to implementation; good starting point for understanding lifecycle and tuning knobs.

