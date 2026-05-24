# Research: sources/desktop/kwin/src/plugins/wobblywindows/wobblywindowsconfig.kcfgc

Source group: `group-011431-cace212dc9c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/CMakeLists.txt`
- **Purpose:** Builds the wobbly windows effect plugin and (optionally) its KCM config module.
- **Important symbols/configuration:** `wobblywindows_SOURCES`, `kconfig_add_kcfg_files(...)`, `kwin_add_builtin_effect(...)`, `KWIN_BUILD_KCMS`.
- **Dependencies:** Effect links `kwin`, `KF6::ConfigGui`; config module links `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::I18n`, `Qt::DBus`, `KWinEffectsInterface`.
- **Integration role:** Wires core effect code + generated config bindings into KWin’s built-in effect system; conditionally exposes settings UI.
- **Risks:** Build-time feature skew if `KWIN_BUILD_KCMS` is off (effect exists but config UI absent).
- **Study notes:** `wobblywindowsconfig.kcfgc` is used in both runtime effect and KCM target, so config schema changes fan out to both.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/main.cpp`
- **Purpose:** Effect plugin entry/factory registration.
- **Important symbols/configuration:** `KWIN_EFFECT_FACTORY_SUPPORTED(WobblyWindowsEffect, "metadata.json.stripped", return WobblyWindowsEffect::supported();)`
- **Dependencies:** `wobblywindows.h`; KWin effect factory macro system.
- **Integration role:** Connects metadata + runtime support gate to plugin instantiation.
- **Risks:** If `supported()` conditions fail, plugin won’t activate even if installed.
- **Study notes:** `main.moc` indicates Qt meta-object participation via macro-generated class plumbing.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/metadata.json`
- **Purpose:** Plugin metadata for discovery, localization, defaults, and config module binding.
- **Important symbols/configuration:** `EnabledByDefault: false`, `Category: "Appearance"`, `X-KDE-ConfigModule: "kwin_wobblywindows_config"`, localized `Name`/`Description`.
- **Dependencies:** KDE plugin metadata loader; KCM named `kwin_wobblywindows_config`.
- **Integration role:** Drives effect listing in KWin settings and connects to KCM UI.
- **Risks:** Name mismatch with actual config module target would break settings launch.
- **Study notes:** Extensive i18n coverage is metadata-only; behavior is in C++/kcfg.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/wobblywindows.cpp`
- **Purpose:** Implements physics simulation, event handling, geometry deformation, repaint lifecycle.
- **Important symbols/configuration:** `ParameterSet` presets (`set_0..set_4`), `pset[5]`, `reconfigure()`, `supported()`, `prePaintWindow()`, `apply()`, `updateWindowWobblyDatas()`, `heightRingLinearMean()`, `integrationStep(10ms)`.
- **Dependencies:** `OffscreenEffect` pipeline, `EffectsHandler` signals, `WobblyWindowsConfig`, window geometry/quad APIs, Qt containers/logging.
- **Integration role:** Hooks move/resize/maximize signals, tracks per-window state in `QHash<const EffectWindow*, WindowWobblyInfos>`, deforms quads via Bezier from a 4x4 control mesh, requests repaints until motion decays.
- **Risks:**  
  - Performance cost from per-frame physics + tessellated quad grid (`makeRegularGrid` with configurable tessellation).  
  - Config behavior split between preset and custom paths; threshold tuning is sensitive.  
  - Preset stop thresholds (`0.5`) differ from `.kcfg` default `StopAcceleration=5.0`, so mode changes can noticeably alter stop behavior.  
  - Duplicated parameter logic also exists in KCM source (drift risk).
- **Study notes:**  
  - Resize wobble is edge-gated (`can_wobble_*`) so only moved sides wobble.  
  - Effect chain position dependency is declared in header (must be after maximize effect).  
  - Uses `redirect()/unredirect()` to enable offscreen processing only while needed.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/wobblywindows.h`
- **Purpose:** Declares effect API, state model, slots, and tunable properties.
- **Important symbols/configuration:** `class WobblyWindowsEffect : public OffscreenEffect`, many `Q_PROPERTY` read-only exports, `WindowWobblyInfos`, `requestedEffectChainPosition() = 70`.
- **Dependencies:** `effect/offscreeneffect.h`, `effect/timeline.h`, Qt meta-object system.
- **Integration role:** Contract for KWin effect chain and Qt signal/slot handling of window move/resize lifecycle.
- **Risks:** Large mutable per-window struct and manual physics bookkeeping increase maintenance complexity.
- **Study notes:** `WindowWobblyInfos` encapsulates control points, constraints, smoothing buffer, and `AnimationClock` timing state.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/wobblywindows.kcfg`
- **Purpose:** Canonical config schema and defaults for effect parameters.
- **Important symbols/configuration:** `Effect-wobblywindows` group entries for wobbliness mode, move/resize toggles, advanced mode, stiffness/drag/move factor, tessellation, velocity/acceleration bounds.
- **Dependencies:** KConfigXT codegen via `.kcfgc`.
- **Integration role:** Feeds both runtime effect (`WobblyWindowsConfig::self()->read()`) and KCM UI bindings.
- **Risks:** Legacy key spellings (`XTesselation`, `YTesselation`) are typo-preserved; changing them may break compatibility with existing configs.
- **Study notes:** Default `Settings=Auto`; `Custom` path in runtime code bypasses presets and reads full numeric set.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/wobblywindows_config.cpp`
- **Purpose:** Implements KCM module behavior and save/reconfigure flow.
- **Important symbols/configuration:** `K_PLUGIN_CLASS(...)`, local `ParameterSet` preset table, `addConfig(...)`, `wobblinessChanged()`, D-Bus call `reconfigureEffect("wobblywindows")`.
- **Dependencies:** `KCModule`, generated `WobblyWindowsConfig`, `OrgKdeKwinEffectsInterface` over `Qt::DBus`, UI form.
- **Integration role:** Binds UI widgets to config skeleton and triggers live effect reconfigure after save.
- **Risks:** Preset table duplicated from runtime effect (different type/scale) can drift if one side changes.
- **Study notes:** Slider-based wobbliness writes advanced fields (`Stiffness`, `Drag`, `MoveFactor`) to keep basic and advanced controls aligned.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/wobblywindows_config.h`
- **Purpose:** Declares KCM class interface.
- **Important symbols/configuration:** `WobblyWindowsEffectConfig : KCModule`, overridden `save()`, private slot `wobblinessChanged()`, `Ui::WobblyWindowsEffectConfigForm`.
- **Dependencies:** `kcmodule.h`, generated UI header.
- **Integration role:** Minimal glue header for plugin/KCM loading.
- **Risks:** Low; mostly interface declaration.
- **Study notes:** Runtime behavior is concentrated in `.cpp`; header is intentionally thin.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/wobblywindows_config.ui`
- **Purpose:** Qt Designer UI for wobbliness settings.
- **Important symbols/configuration:** Basic wobbliness slider (`kcfg_WobblynessLevel`), toggles (`kcfg_MoveWobble`, `kcfg_ResizeWobble`, `kcfg_AdvancedMode`), advanced sliders/spinboxes (`kcfg_Stiffness`, `kcfg_Drag`, `kcfg_MoveFactor`), `advancedGroup` enabled by checkbox.
- **Dependencies:** Qt Widgets; KConfig widget naming convention (`kcfg_*`) for auto-binding.
- **Integration role:** User-facing control surface consumed by `WobblyWindowsEffectConfig`.
- **Risks:** UI only exposes subset of schema (e.g., tessellation and min/max thresholds are not visible here), so full tuning likely requires manual config edits or other UI not shown.
- **Study notes:** Signal-slot pairs synchronize each slider with its spinbox; advanced group defaults disabled.

### FILE: `sources/desktop/kwin/src/plugins/wobblywindows/wobblywindowsconfig.kcfgc`
- **Purpose:** KConfigXT generation directives.
- **Important symbols/configuration:** `File=wobblywindows.kcfg`, `ClassName=WobblyWindowsConfig`, `NameSpace=KWin`, `Singleton=true`, `Mutators=true`.
- **Dependencies:** KConfigXT build tooling.
- **Integration role:** Produces the strongly typed config class used by both effect runtime and KCM module.
- **Risks:** Singleton/global config access pattern can hide state coupling during tests.
- **Study notes:** `Mutators=true` enables setters used by KCM auto-binding flows.

