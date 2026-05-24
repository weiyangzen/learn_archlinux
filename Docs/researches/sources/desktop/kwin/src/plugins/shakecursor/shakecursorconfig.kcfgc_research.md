# Research: sources/desktop/kwin/src/plugins/shakecursor/shakecursorconfig.kcfgc

Source group: `group-011385-6832ca17a52f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/CMakeLists.txt`
- **Purpose:** Declares the `shakecursor` built-in KWin effect target and wires its sources/config generation.
- **Important symbols/config:** `kwin_add_builtin_effect(shakecursor)`, `target_sources(...)`, `kconfig_add_kcfg_files(... shakecursorconfig.kcfgc)`.
- **Dependencies:** Links against `kwin` core and `KF6::ConfigGui`.
- **Integration role:** Ensures plugin sources plus generated KConfig code are compiled into KWin’s built-in effects set.
- **Risks:** Build/runtime coupling to KWin internals and generated config code; missing `kcfg` generation would break `ShakeCursorConfig` references.
- **Study notes:** Check the generated `shakecursorconfig.*` artifacts during build to trace config read paths.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/main.cpp`
- **Purpose:** Registers the effect factory entry point for KWin.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY_SUPPORTED(ShakeCursorEffect, "metadata.json.stripped", return ShakeCursorEffect::supported();)` gates loading via `supported()`.
- **Dependencies:** `ShakeCursorEffect` class and KWin effect factory macro infrastructure.
- **Integration role:** Connects metadata + capability check so the compositor can instantiate this effect.
- **Risks:** If `supported()` is too strict/loose, effect may fail to load or load on unsupported backends.
- **Study notes:** Factory macro expansion is worth inspecting to understand plugin lifecycle hooks.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/metadata.json`
- **Purpose:** Declares plugin metadata (name, category, translated strings, default enablement, license).
- **Important symbols/config:** `Category: Accessibility`, `EnabledByDefault: true`, `org.kde.kwin.effect.internal: true`.
- **Dependencies:** KPlugin/KWin metadata loader; `metadata.json.stripped` referenced by factory.
- **Integration role:** Drives discoverability, localization, and default policy for the effect.
- **Risks:** Default-enabled accessibility behavior changes user experience globally; metadata mismatch with compiled plugin would cause load/UI issues.
- **Study notes:** Compare with other KWin effect metadata for consistent policy fields (`internal`, default enablement).

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/shakecursor.cpp`
- **Purpose:** Implements the runtime effect: detect shaking, animate magnification, replace cursor rendering with scaled overlay item.
- **Important symbols/config:** `ShakeCursorEffect`, `ShakeCursorItem`, `pointerMotion(...)`, `inflate()/deflate()/animateTo()`, `magnify(qreal)`, `QVariantAnimation`, `QTimer`.
- **Dependencies:** KWin input spy system, cursor/theme/source classes, scene overlay items, generated `ShakeCursorConfig`.
- **Integration role:** Hooks pointer motion events, delegates gesture detection to `ShakeDetector`, hides real cursor, renders enlarged cursor image in scene overlay.
- **Risks:**  
  - Cursor hide/show symmetry depends on cleanup paths; destructor restores via `magnify(1.0)` but unexpected lifecycle failures could leave visual inconsistency.  
  - Hardcoded timings (`200ms` animation, `2000ms` deflate) are not config-driven.  
  - Constraint handling skips shake processing, which may be intentional but affects UX in constrained-pointer contexts.
- **Study notes:** Trace `m_cursorTheme` recalculation (`maxScale = magnification + 8*overMagnification`) to understand pixmap quality strategy under repeated over-inflation.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/shakecursor.h`
- **Purpose:** Declares effect classes and state for cursor magnification behavior.
- **Important symbols/config:** `ShakeCursorEffect : Effect, InputEventSpy`, `ShakeCursorItem : Item`, state fields (`m_deflateTimer`, `m_scaleAnimation`, `m_shakeDetector`, magnification trackers).
- **Dependencies:** KWin effect/input/scene headers, cursor theme utilities, Qt timer/animation.
- **Integration role:** Defines the interface KWin uses (`isActive`, `reconfigure`, `pointerMotion`) and encapsulates rendering/gesture state.
- **Risks:** Multiple responsibilities (input, animation, rendering, theme selection) in one effect class can complicate future changes.
- **Study notes:** The split between `ShakeCursorItem` and `ShakeCursorEffect` is a useful seam for testing/rendering refactors.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/shakecursorconfig.kcfg`
- **Purpose:** Defines persistent tunables for shake detection and scaling.
- **Important symbols/config:** Group `Effect-shakecursor`; entries `TimeInterval` (default `1000`), `Sensitivity` (`4`), `Magnification` (`3`), `OverMagnification` (`1`).
- **Dependencies:** KDE KConfigXT code generation and runtime config backend.
- **Integration role:** Source of runtime-configurable thresholds consumed in `reconfigure()` and magnification logic.
- **Risks:** Type/units assumptions are implicit (e.g., interval expected in milliseconds); changing defaults directly alters detection aggressiveness and visual impact.
- **Study notes:** Validate user-facing settings UI maps 1:1 to these keys and units.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/shakecursorconfig.kcfgc`
- **Purpose:** Configures KConfigXT code generation.
- **Important symbols/config:** `ClassName=ShakeCursorConfig`, `NameSpace=KWin`, `Singleton=true`.
- **Dependencies:** KConfigXT generator invoked by CMake `kconfig_add_kcfg_files`.
- **Integration role:** Produces `ShakeCursorConfig` API used by effect implementation.
- **Risks:** Singleton config access is convenient but can hide ordering/initialization assumptions.
- **Study notes:** Generated class methods (`self()`, `read()`, getters) are central to tracing runtime config flow.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/shakedetector.cpp`
- **Purpose:** Implements pointer shake gesture detection from motion history.
- **Important symbols/config:** `update(PointerMotionEvent*)`, history pruning by time window, `sameSign(...)` coalescing, `shakeFactor = distance / diagonal`, trigger on `shakeFactor > m_sensitivity` with minimum `diagonal >= 100`.
- **Dependencies:** `PointerMotionEvent` fields (`position`, `timestamp`) and C++/Qt math containers.
- **Integration role:** Pure detection engine used by `ShakeCursorEffect::pointerMotion`.
- **Risks:**  
  - Fixed constants (`tolerance=1`, `diagonal<100`) are hardcoded and may not scale across DPI/input devices.  
  - Sensitivity semantics are ratio-based; user tuning may feel non-linear.  
  - Timestamp arithmetic assumes consistent units with `m_interval`.
- **Study notes:** Detection emphasizes “path inefficiency” (long path within tight bounds), which is robust for back-and-forth motion but may misclassify certain jitter patterns.

### FILE: `sources/desktop/kwin/src/plugins/shakecursor/shakedetector.h`
- **Purpose:** Declares detector API and internal history model.
- **Important symbols/config:** `HistoryItem { QPointF position; std::chrono::microseconds timestamp; }`, `m_interval` default `1000ms`, `m_sensitivity` default `4`.
- **Dependencies:** `QPointF`, `std::deque`, `std::chrono`, forward-declared `PointerMotionEvent`.
- **Integration role:** Small reusable utility object embedded in the effect for event-by-event classification.
- **Risks:** Timestamp type in `HistoryItem` must stay compatible with event timestamp type; any upstream timestamp representation change can silently break comparisons.
- **Study notes:** Header comment clearly documents the detection heuristic; useful as the canonical algorithm description for further tuning.

