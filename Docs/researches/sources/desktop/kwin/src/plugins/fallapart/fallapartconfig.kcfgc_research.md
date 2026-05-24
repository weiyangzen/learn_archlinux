# Research: sources/desktop/kwin/src/plugins/fallapart/fallapartconfig.kcfgc

Source group: `group-011320-5dbc1a6f1c92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/fallapart/CMakeLists.txt`
- **Purpose:** Build wiring for the `fallapart` built-in KWin effect plugin.
- **Important symbols/configuration:**
  - `fallapart_SOURCES`: `fallapart.cpp`, `main.cpp`.
  - `kconfig_add_kcfg_files(...)`: generates config access code from `fallapartconfig.kcfgc`.
  - `kwin_add_builtin_effect(fallapart ...)`: registers it as a built-in effect target.
  - `target_link_libraries(... KF6::ConfigGui kwin)`: links KWin effect API + KDE config GUI layer.
- **Dependencies:** KWin CMake effect macros, KConfig codegen tooling, KF6 ConfigGui.
- **Integration role:** Connects source + generated config code + plugin registration entrypoint into KWin’s effect build.
- **Risks:** Build breakage if KConfig codegen macros or generated files are missing/renamed; target name must stay consistent with effect registration.
- **Study notes:** Good entry file to trace how KWin effect plugins are assembled and where generated config classes come from.

### `sources/desktop/kwin/src/plugins/fallapart/fallapart.cpp`
- **Purpose:** Runtime behavior of the “Fall Apart” close animation (window breaks into moving/rotating fragments and fades out).
- **Important symbols/configuration:**
  - `FallApartEffect::supported()`: requires `OffscreenEffect` support + animation support.
  - `reconfigure()`: reads `FallApartConfig::blockSize()`.
  - Event hooks: `windowClosed`, `windowDataChanged`.
  - Animation state: `windows` hash keyed by `EffectWindow*`, each with `progress`, `AnimationClock`, `deletedRef`.
  - `apply(...)`: grids quads via `makeGrid(blockSize)`, applies translation + random spin + opacity fade using `QEasingCurve::InCubic`.
  - `slotWindowClosed(...)`: acquires `WindowClosedGrabRole`, starts animation, calls `redirect(c)`.
  - `postPaintScreen()`: removes finished animations, `unredirect(...)`, requests full repaint.
- **Dependencies:** KWin effect pipeline (`prePaint*`, `apply`, `postPaint*`), `EffectWindow` APIs, `AnimationClock`, Qt easing/logging, C stdlib random/trig math.
- **Integration role:** Core effect implementation in KWin’s rendering chain (chain position defined in header); competes/cooperates with other close effects via `WindowClosedGrabRole`.
- **Risks:**
  - Uses global `srandom/rand`, which is legacy and global-state based.
  - Calls `addRepaintFull()` while active; can be heavier on performance.
  - Very large `blockSize` config can create extreme quad counts and costly per-frame math.
  - Filters to “real” normal windows only; special window classes intentionally excluded.
- **Study notes:** Key file for understanding KWin offscreen effect lifecycle and close-animation arbitration semantics.

### `sources/desktop/kwin/src/plugins/fallapart/fallapart.h`
- **Purpose:** Public class/struct declarations for the effect and per-window animation state.
- **Important symbols/configuration:**
  - `struct FallApartAnimation`: `EffectWindowDeletedRef`, `AnimationClock`, `progress`.
  - `class FallApartEffect : public OffscreenEffect`.
  - `Q_PROPERTY(int blockSize READ configuredBlockSize)`.
  - Overridden lifecycle methods: `reconfigure`, `prePaintScreen`, `prePaintWindow`, `apply`, `postPaintScreen`, `isActive`.
  - `requestedEffectChainPosition() const { return 70; }`.
- **Dependencies:** KWin effect headers (`effectwindow.h`, `offscreeneffect.h`, `timeline.h`) and Qt meta-object system.
- **Integration role:** Defines the effect contract with KWin’s compositor/effect manager.
- **Risks:** Raw pointer keys in `QHash` require careful lifecycle handling (mitigated by `EffectWindowDeletedRef` + cleanup paths).
- **Study notes:** Chain position and slot signatures are useful when comparing ordering/conflicts with other effects.

### `sources/desktop/kwin/src/plugins/fallapart/fallapart.kcfg`
- **Purpose:** Declarative config schema for effect settings.
- **Important symbols/configuration:**
  - Group: `Effect-fallapart`.
  - Entry: `BlockSize` (`Int`), default `40`, min `1`, max `100000`.
- **Dependencies:** KDE KConfigXT schema system.
- **Integration role:** Source-of-truth for generated config class used at runtime by `FallApartConfig`.
- **Risks:** Max bound is very high; runtime may accept values that are valid schema-wise but expensive in rendering.
- **Study notes:** Schema constraints directly affect performance/quality tradeoffs of quad fragmentation.

### `sources/desktop/kwin/src/plugins/fallapart/fallapartconfig.kcfgc`
- **Purpose:** KConfigXT codegen instructions for `fallapart.kcfg`.
- **Important symbols/configuration:**
  - `File=fallapart.kcfg`
  - `ClassName=FallApartConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
  - `Mutators=true`
- **Dependencies:** KConfigXT generator invoked by CMake macro.
- **Integration role:** Produces `fallapartconfig.h/.cpp` consumed by effect runtime (`FallApartConfig::self()` etc.).
- **Risks:** Renaming class/schema without matching C++ use sites causes compile/runtime config read failures.
- **Study notes:** Confirms singleton access pattern used in constructor/reconfigure.

### `sources/desktop/kwin/src/plugins/fallapart/main.cpp`
- **Purpose:** Plugin factory/registration entrypoint for the effect.
- **Important symbols/configuration:**
  - `KWIN_EFFECT_FACTORY_SUPPORTED(FallApartEffect, "metadata.json.stripped", return FallApartEffect::supported();)`
- **Dependencies:** KWin effect factory macro and generated/packaged metadata file.
- **Integration role:** Binds effect class + metadata + runtime support gate into KWin plugin discovery/loading.
- **Risks:** If support predicate fails (e.g., no offscreen/animations), effect remains unavailable even if installed.
- **Study notes:** Minimal but critical glue; actual behavior is all in `fallapart.cpp`.

### `sources/desktop/kwin/src/plugins/fallapart/metadata.json`
- **Purpose:** KPlugin metadata (identity, category, user-facing name/description, i18n strings, defaults).
- **Important symbols/configuration:**
  - `Category: "Appearance"`
  - `Name: "Fall Apart"` (+ translations)
  - `Description: "Closed windows fall into pieces"` (+ translations)
  - `EnabledByDefault: false`
  - `License: "GPL"`
- **Dependencies:** KDE plugin metadata consumption path; stripped/processed variant referenced by factory macro.
- **Integration role:** Controls how effect appears in settings/UI and localization catalogs.
- **Risks:** Metadata mismatch (name/id/stripped artifact expectations) can affect discoverability or load behavior.
- **Study notes:** Strong localization coverage; default-off indicates optional visual effect rather than baseline UX behavior.

