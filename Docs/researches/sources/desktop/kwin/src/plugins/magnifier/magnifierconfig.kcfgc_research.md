# Research: sources/desktop/kwin/src/plugins/magnifier/magnifierconfig.kcfgc

Source group: `group-011353-a7992b2aec65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/magnifier/CMakeLists.txt`
- Purpose: Defines build wiring for the built-in KWin magnifier effect plugin.
- Important symbols/configuration: `magnifier_SOURCES`, `kconfig_add_kcfg_files(...)`, `kwin_add_builtin_effect(magnifier ...)`.
- Dependencies: Links against `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`.
- Integration role: Registers this effect as a built-in effect target and injects generated config code from `magnifierconfig.kcfgc`.
- Risks: If source list or kcfg generation gets out of sync, build breaks or runtime config access fails.
- Study notes: This is the entry point for understanding how codegen (`MagnifierConfig`) becomes available in C++.

### `sources/desktop/kwin/src/plugins/magnifier/magnifier.cpp`
- Purpose: Implements runtime behavior of the magnifier effect (input handling, zoom state, rendering, repaint strategy, and config persistence).
- Important symbols/configuration:
  - `FRAME_WIDTH = 5` controls border thickness around magnified area.
  - Zoom state: `m_zoom` (current), `m_targetZoom` (goal), `m_zoomFactor` (step multiplier), clamp range `[1.0, 100.0]`.
  - Input bindings:
    - Keyboard: Meta+`+`/`=` zoom in, Meta+`-` zoom out, Meta+`0` toggle actual size.
    - Touchpad pinch (3 fingers): realtime zoom with expanding/contracting handlers.
    - Pointer axis shortcuts conditional on `PointerAxisGestureModifiers`.
  - Rendering path:
    - `supported()` requires OpenGL context and blit support.
    - Allocates `GLTexture(GL_RGBA16F)` + `GLFramebuffer`.
    - Blits source region around cursor, then draws textured quad and black frame.
  - Persistence: delayed `saveInitialZoom()` via 1s single-shot `QTimer`.
- Dependencies:
  - KWin effect framework (`Effect`, `EffectsHandler`, paint hooks).
  - OpenGL helper classes (`GLTexture`, `GLFramebuffer`, shader manager, VBO).
  - KDE action/shortcut stack (`KStandardActions`, `KGlobalAccel`).
  - Generated config API (`MagnifierConfig`).
- Integration role: Hooks into the compositor pipeline (`prePaintScreen`, `paintScreen`, `postPaintScreen`) and window/mouse signals to maintain visual correctness while zooming.
- Risks:
  - Performance: uses full-screen repaints on fast mouse movement (`addRepaintFull()`), potentially expensive.
  - Floating-point equality checks (`m_zoom == 1.0`, `m_zoom == m_targetZoom`) may be fragile, though state transitions likely keep exact assignments in key paths.
  - `m_pixelGridZoom` exists in header but not used here, suggesting dead/legacy state.
  - Shared zoom config with another effect can cause cross-effect setting coupling.
- Study notes:
  - Repaint minimization vs correctness is a key design tension in this file.
  - The effect uses smooth animated zoom for discrete actions but bypasses animation for pinch (`realtimeZoom`) for responsiveness.

### `sources/desktop/kwin/src/plugins/magnifier/magnifier.h`
- Purpose: Declares `MagnifierEffect` interface and private state for KWin effect lifecycle and input/render handling.
- Important symbols/configuration:
  - Inherits `Effect`; overrides `reconfigure`, `prePaintScreen`, `paintScreen`, `postPaintScreen`, `isActive`.
  - `Q_PROPERTY`: `magnifierSize`, `targetZoom`.
  - Slots for persistence, zoom controls, mouse/window damage reactions.
  - Private helpers: `magnifierArea`, `visibleArea`, `setTargetZoom`, `realtimeZoom`.
- Dependencies: Effect framework headers, animation clock, Qt types (`QAction`, `QTimer`), GL forward declarations.
- Integration role: Contract between KWin plugin loader/effect pipeline and implementation in `magnifier.cpp`.
- Risks:
  - Contains `m_pixelGridZoom` with no visible usage in provided implementation.
  - State-heavy class; subtle bugs can arise from order/timing between input events and paint lifecycle.
- Study notes: Header cleanly maps to the three-phase painting model and is useful for tracing event-to-render flow.

### `sources/desktop/kwin/src/plugins/magnifier/magnifier.kcfg`
- Purpose: Declares persistent configuration schema for magnifier effect (and shared zoom settings).
- Important symbols/configuration:
  - Group `Effect-magnifier`: `Width`/`Height` default `200`.
  - Group `Effect-zoom` (shared): `ZoomFactor` default `1.2`, `InitialZoom` default `1.0`, `PointerAxisGestureModifiers` default `Meta+Control`.
- Dependencies: KDE KConfigXT schema system.
- Integration role: Source for generated `MagnifierConfig` accessors/mutators consumed in effect code.
- Risks:
  - Shared `Effect-zoom` group creates coupling between magnifier and zoom effect behavior/preferences.
  - Width/height are `UInt`; extreme values may stress rendering/performance if not otherwise constrained.
- Study notes: Cross-file link: `reconfigure()` and startup logic in `magnifier.cpp` rely directly on these defaults and keys.

### `sources/desktop/kwin/src/plugins/magnifier/magnifierconfig.kcfgc`
- Purpose: Controls KConfigXT code generation for C++ config wrapper class.
- Important symbols/configuration:
  - `File=magnifier.kcfg`
  - `ClassName=MagnifierConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
  - `Mutators=true`
- Dependencies: KConfigXT generator invoked during build.
- Integration role: Produces singleton config API (`MagnifierConfig::self()/instance()/set...`) used by effect logic.
- Risks: Renaming schema entries without regenerating/aligning callsites breaks config reads/writes.
- Study notes: Explains why config access is static/singleton-style in `magnifier.cpp`.

### `sources/desktop/kwin/src/plugins/magnifier/main.cpp`
- Purpose: Registers the effect with KWin through factory macro.
- Important symbols/configuration:
  - `KWIN_EFFECT_FACTORY_SUPPORTED(MagnifierEffect, "metadata.json.stripped", return MagnifierEffect::supported();)`
- Dependencies: KWin plugin/effect factory macros and `magnifier.h`.
- Integration role: Entry point that binds metadata + runtime support gate to plugin instantiation.
- Risks: If `supported()` is too strict/lenient, effect availability can be wrong on some hardware paths.
- Study notes: Keep aligned with `metadata.json` and runtime capability checks when debugging load issues.

### `sources/desktop/kwin/src/plugins/magnifier/metadata.json`
- Purpose: Declares plugin metadata (identity, category, i18n name/description, enablement policy, effect grouping).
- Important symbols/configuration:
  - `KPlugin.Category`: `Accessibility`
  - `EnabledByDefault`: `false`
  - `Name`/`Description`: localized across many languages.
  - `org.kde.kwin.effect.exclusiveGroup`: `magnifiers`
  - `org.kde.kwin.effect.internal`: `true`
- Dependencies: KPlugin/KWin metadata consumption pipeline; stripped metadata referenced by factory in `main.cpp`.
- Integration role: Controls discovery, presentation, localization, and exclusivity behavior among magnifier-class effects.
- Risks:
  - `exclusiveGroup: "magnifiers"` implies mutual exclusion with other effects in same group; misgrouping can cause unexpected disabling.
  - Metadata drift from implementation (shortcuts/behavior text) can mislead users.
- Study notes: This file is policy-facing; behavior-facing details (shortcuts, zoom mechanics) are implemented in `magnifier.cpp`.

