# Research: sources/desktop/kwin/src/plugins/magiclamp/magiclampconfig.kcfgc

Source group: `group-011352-3a0f5ca67a8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/magiclamp/CMakeLists.txt`
- Purpose: Builds the Magic Lamp effect plugin and its optional KCM config module.
- Important symbols/configuration:
  - `magiclamp_SOURCES`: `magiclamp.cpp`, `main.cpp`, plus generated config class from `magiclampconfig.kcfgc`.
  - `kwin_add_builtin_effect(magiclamp ...)`: registers this as a built-in KWin effect target.
  - `if (KWIN_BUILD_KCMS)`: gates UI config module build.
- Dependencies:
  - Effect target links `kwin`, `KF6::ConfigGui`.
  - Config module links `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::I18n`, `Qt::DBus`, `KWinEffectsInterface`.
- Integration role: Connects runtime effect and settings UI into KWin’s plugin/effects build pipeline.
- Risks: Build-time feature split (`KWIN_BUILD_KCMS`) can hide config regressions if only effect target is built/tested.
- Study notes: Track generated files from `kconfig_add_kcfg_files(...)` when debugging config symbol mismatches.

## `sources/desktop/kwin/src/plugins/magiclamp/magiclamp.cpp`
- Purpose: Implements minimize/unminimize “genie lamp” deformation animation using offscreen rendering and quad warping.
- Important symbols/configuration:
  - `MagicLampEffect::supported()`: requires `OffscreenEffect` + animation support.
  - `reconfigure(...)`: reads `AnimationDuration`; `0` falls back to `250ms`.
  - `m_animations: QHash<EffectWindow*, MagicLampAnimation>` tracks per-window timeline + visible ref.
  - `apply(...)`: core geometry transform, picks `IconPosition` (`Top/Bottom/Left/Right`) and warps `WindowQuadList`.
  - `slotWindowMinimized/Unminimized`: starts or reverses timeline, redirects window for effect rendering.
- Dependencies:
  - KWin effect API (`EffectsHandler`, `EffectWindow`, `WindowQuadList`, `OffscreenEffect`, `TimeLine`).
  - Generated config class `MagicLampConfig`.
- Integration role: Hooks window lifecycle and minimize state changes, performs frame-by-frame transformed painting, then cleanup in `postPaintScreen()`.
- Risks:
  - Heavy assumptions noted in code (panel orientation, icon geometry touching screen edge) can produce wrong direction in edge layouts.
  - Full-screen repaint (`addRepaintFull`) each frame may be costly on lower-end GPUs.
  - Geometry math divides by window dimensions; pathological zero-sized geometries would be unsafe.
- Study notes:
  - This effect is in minimize exclusive group (see metadata), so behavior conflicts are managed at plugin level.
  - `setVertexSnappingMode(None)` suggests precision over snapped geometry to avoid distortion artifacts.

## `sources/desktop/kwin/src/plugins/magiclamp/magiclamp.h`
- Purpose: Declares animation state and `MagicLampEffect` class interface.
- Important symbols/configuration:
  - `struct MagicLampAnimation { EffectWindowVisibleRef visibleRef; TimeLine timeLine; }`.
  - Overrides: `reconfigure`, pre/post paint hooks, `apply`, `isActive`.
  - `requestedEffectChainPosition() = 50`: fixed ordering in effect chain.
  - Slots for window add/delete and minimize transitions.
- Dependencies:
  - KWin headers: `effectwindow.h`, `offscreeneffect.h`, `timeline.h`.
- Integration role: Defines lifecycle contract with KWin effect engine and Qt signal/slot system.
- Risks: Raw `EffectWindow*` keys in hash require correct deletion handling (handled by `slotWindowDeleted`, but omissions elsewhere would leak stale entries).
- Study notes: Header cleanly separates transform application (`apply`) from event/timeline control.

## `sources/desktop/kwin/src/plugins/magiclamp/magiclamp.kcfg`
- Purpose: Declares persistent configuration schema for the effect.
- Important symbols/configuration:
  - Group: `Effect-magiclamp`.
  - Entry: `AnimationDuration` (`Int`, default `0`).
  - `<kcfgfile arg="true"/>`: config file path passed at runtime.
- Dependencies: KDE KConfigXT schema/tooling.
- Integration role: Source of generated `MagicLampConfig` API consumed by effect runtime and KCM.
- Risks: Semantic meaning of `0` as “default duration” is implicit in C++ logic, not explicit in schema text.
- Study notes: Only one tunable exists; behavior complexity is mostly algorithmic rather than config-driven.

## `sources/desktop/kwin/src/plugins/magiclamp/magiclamp_config.cpp`
- Purpose: Implements KCM module for editing Magic Lamp settings.
- Important symbols/configuration:
  - `K_PLUGIN_CLASS(KWin::MagicLampEffectConfig)`: exports config module plugin.
  - Constructor binds UI via `addConfig(MagicLampConfig::self(), widget())`.
  - `save()`: writes config then calls DBus `reconfigureEffect("magiclamp")`.
- Dependencies:
  - `KCModule`, `KPluginFactory`, generated `MagicLampConfig`.
  - DBus interface `OrgKdeKwinEffectsInterface` from `kwineffects_interface.h`.
- Integration role: Bridges settings UI to live effect reload in running KWin.
- Risks: Runtime reconfigure depends on DBus service availability/path correctness (`org.kde.KWin` `/Effects`).
- Study notes: Config module is thin; most behavior lives in generated config binding and runtime effect `reconfigure`.

## `sources/desktop/kwin/src/plugins/magiclamp/magiclamp_config.h`
- Purpose: Declares `MagicLampEffectConfig` KCM class.
- Important symbols/configuration:
  - Inherits `KCModule`.
  - Exposes overridden slot `save()`.
  - Holds `Ui::MagicLampEffectConfigForm m_ui`.
- Dependencies: `kcmodule.h`, generated UI header.
- Integration role: Type contract used by plugin factory and KCM loader.
- Risks: Minimal; mostly boilerplate wrapper over UI/config wiring.
- Study notes: No custom validation logic declared here.

## `sources/desktop/kwin/src/plugins/magiclamp/magiclamp_config.ui`
- Purpose: Qt Designer form for effect settings.
- Important symbols/configuration:
  - `QSpinBox` named `kcfg_AnimationDuration` (auto-bound by KConfigXT naming convention).
  - Range up to `5000`, step `10`, suffix `" milliseconds"`.
  - `specialValueText` for zero value: `"Default"`.
- Dependencies: Qt Widgets UI system + KConfigXT auto-binding expectations.
- Integration role: User-facing control for the only effect parameter.
- Risks: UX localization nuance (“milliseconds” literal/special text comment) depends on translation pipeline.
- Study notes: Field naming (`kcfg_...`) is critical; rename breaks auto config binding.

## `sources/desktop/kwin/src/plugins/magiclamp/magiclampconfig.kcfgc`
- Purpose: KConfigXT codegen instructions for the config class.
- Important symbols/configuration:
  - `File=magiclamp.kcfg`
  - `ClassName=MagicLampConfig`
  - `NameSpace=KWin`
  - `Singleton=true`, `Mutators=true`
- Dependencies: `kconfig_add_kcfg_files` in CMake.
- Integration role: Produces shared config API used by both effect runtime and KCM module.
- Risks: Singleton config can couple tests/components if not isolated in harnesses.
- Study notes: Mutators enabled, so generated class supports set/write paths in UI flow.

## `sources/desktop/kwin/src/plugins/magiclamp/main.cpp`
- Purpose: Effect plugin entry/registration unit.
- Important symbols/configuration:
  - `KWIN_EFFECT_FACTORY_SUPPORTED(MagicLampEffect, "metadata.json.stripped", return MagicLampEffect::supported();)`
- Dependencies: `magiclamp.h` and KWin effect factory macro infrastructure.
- Integration role: Connects class factory, metadata, and runtime support check.
- Risks: If `supported()` conditions change, plugin availability changes silently at runtime.
- Study notes: `metadata.json.stripped` indicates processed metadata artifact used at build/install time.

## `sources/desktop/kwin/src/plugins/magiclamp/metadata.json`
- Purpose: Plugin metadata (identity, i18n strings, defaults, config module binding, effect grouping).
- Important symbols/configuration:
  - `EnabledByDefault: false`
  - `X-KDE-ConfigModule: kwin_magiclamp_config`
  - `org.kde.kwin.effect.exclusiveGroup: "minimize"`
  - Category/name/description localized across many languages.
- Dependencies: KPlugin metadata loader in KWin/KF.
- Integration role: Controls discoverability, user-facing naming, config routing, and exclusivity semantics with other minimize effects.
- Risks:
  - Exclusive minimize group means enabling competing minimize effect can disable/override this one.
  - Metadata/config module name drift would break settings entry point.
- Study notes: Large translation surface; non-functional changes here still affect UX consistency and plugin indexing.

