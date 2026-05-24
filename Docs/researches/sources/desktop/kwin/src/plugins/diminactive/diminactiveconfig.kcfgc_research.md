# Research: sources/desktop/kwin/src/plugins/diminactive/diminactiveconfig.kcfgc

Source group: `group-011300-add1d96c9d07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/CMakeLists.txt`
- **Purpose:** Build wiring for the Dim Inactive effect and its optional settings module.
- **Important symbols/config:** `diminactive_SOURCES`, `kconfig_add_kcfg_files(...)`, `kwin_add_builtin_effect(...)`, `if (KWIN_BUILD_KCMS)`.
- **Dependencies:** Effect target links `kwin`, `KF6::ConfigGui`; config target links `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::I18n`, `Qt::DBus`, `KWinEffectsInterface`.
- **Integration role:** Registers the runtime effect binary and, when enabled, the KCM config plugin used by System Settings/KWin settings UI.
- **Risks/study notes:** Build feature split is compile-time (`KWIN_BUILD_KCMS`), so config UI may be absent in minimal builds.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/diminactive.cpp`
- **Purpose:** Core runtime behavior for dimming non-active windows, including animations and edge-case handling.
- **Important symbols/config:**
  - `DimInactiveEffect::reconfigure()` reads `DimInactiveConfig` values into `m_dimStrength`, `m_dimPanels`, `m_dimDesktop`, `m_dimKeepAbove`, `m_dimByGroup`, `m_dimFullScreen`.
  - `canDimWindow()` is the central eligibility filter.
  - Transition machinery: `m_transitions` (`EffectWindow* -> TimeLine`), `scheduleInTransition()` (160ms, backward), `scheduleOutTransition()` (250ms, forward), `QEasingCurve::InOutSine`.
  - Fullscreen interaction: `m_fullScreenTransition` + `activeFullScreenEffectChanged()`.
  - Close/delete handling: `m_forceDim`, `windowClosed()`, `windowDeleted()`.
- **Dependencies:** KWin effects API (`EffectsHandler`, `EffectWindow`, `WindowPaintData`, `TimeLine`), generated config class `DimInactiveConfig`.
- **Integration role:** Hooks into KWin paint pipeline (`prePaintScreen`, `paintWindow`, `postPaintScreen`) and window lifecycle signals to apply dimming consistently.
- **Risks/study notes:**
  - Uses raw `EffectWindow*` keys in hashes; correctness depends on cleanup in `windowDeleted()` (explicitly called out by FIXME).
  - Group behavior has a workaround for deleted-window group loss (`m_activeWindowGroup`) to avoid false transitions.
  - `updateActiveWindow()` only reacts when passed window is current active window; avoids broader recalculation.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/diminactive.h`
- **Purpose:** Effect class interface/state definition.
- **Important symbols/config:** `DimInactiveEffect : public Effect`, Q_PROPERTIES for all user-facing options, slot handlers for window/fullscreen events, inline `requestedEffectChainPosition()` returns `50`, `isActive()` always `true`.
- **Dependencies:** `effect/effect.h`, `effect/timeline.h`, Qt meta-object system (`Q_OBJECT`, properties).
- **Integration role:** Defines the ABI/API surface consumed by KWin effect factory and runtime pipeline.
- **Risks/study notes:** State is pointer-heavy (`m_activeWindow`, `m_activeWindowGroup`), so lifecycle ordering in cpp is critical.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/diminactive.kcfg`
- **Purpose:** Persistent configuration schema for this effect.
- **Important symbols/config:** Group `Effect-diminactive` with entries:
  - `Strength` (Int, default `25`)
  - `DimPanels` (Bool, default `false`)
  - `DimDesktop` (Bool, default `false`)
  - `DimKeepAbove` (Bool, default `false`)
  - `DimByGroup` (Bool, default `true`)
  - `DimFullScreen` (Bool, default `true`)
- **Dependencies:** KDE KConfigXT schema (`kcfg` XML).
- **Integration role:** Source for generated `DimInactiveConfig` class used by runtime effect + config UI.
- **Risks/study notes:** Runtime clamps strength to 10–90% equivalent; UI also enforces that range.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/diminactive_config.cpp`
- **Purpose:** KCM implementation for editing/saving Dim Inactive settings.
- **Important symbols/config:** `K_PLUGIN_CLASS(KWin::DimInactiveEffectConfig)`, `addConfig(DimInactiveConfig::self(), widget())`, `save()` calling DBus `reconfigureEffect("diminactive")`.
- **Dependencies:** `KCModule`, generated `DimInactiveConfig`, `OrgKdeKwinEffectsInterface` DBus wrapper, `config-kwin.h` (`KWIN_CONFIG`).
- **Integration role:** Bridges settings UI to persisted config and triggers live effect reload in running KWin.
- **Risks/study notes:** Relies on session DBus service/path (`org.kde.KWin` `/Effects`) being reachable for immediate reconfigure.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/diminactive_config.h`
- **Purpose:** Declaration of settings module class.
- **Important symbols/config:** `DimInactiveEffectConfig : public KCModule`, overridden `save()`, embedded generated UI object `Ui::DimInactiveEffectConfig`.
- **Dependencies:** `KCModule`, generated UI header.
- **Integration role:** Type contract used by plugin factory and CMake KCM target.
- **Risks/study notes:** Minimal logic here; behavior is driven by cpp and generated UI/config bindings.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/diminactive_config.ui`
- **Purpose:** Qt Designer form for effect options.
- **Important symbols/config:** Widget names map directly to KConfigXT auto-binding via `kcfg_` prefix (`kcfg_Strength`, `kcfg_DimPanels`, etc.); `QSpinBox` range `10..90`, step `5`.
- **Dependencies:** Qt Widgets (`QFormLayout`, `QSpinBox`, `QCheckBox`, `QLabel`).
- **Integration role:** Provides editable controls consumed by `addConfig(...)` in KCM.
- **Risks/study notes:** UI-enforced ranges should stay aligned with runtime clamping and defaults to avoid confusion.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/diminactiveconfig.kcfgc`
- **Purpose:** KConfigXT codegen directives.
- **Important symbols/config:** `File=diminactive.kcfg`, `ClassName=DimInactiveConfig`, `NameSpace=KWin`, `Singleton=true`, `Mutators=true`.
- **Dependencies:** KDE KConfigXT generator.
- **Integration role:** Produces the strongly typed config class used by both effect and config module.
- **Risks/study notes:** Singleton + mutators pattern means shared mutable config object; callers must manage read/reload timing (`read()` in `reconfigure()`).

### FILE: `sources/desktop/kwin/src/plugins/diminactive/main.cpp`
- **Purpose:** Effect plugin entry point/factory registration.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY(DimInactiveEffect, "metadata.json.stripped")`.
- **Dependencies:** KWin effect macro system, `DimInactiveEffect` class.
- **Integration role:** Connects compiled class to plugin metadata and KWin loader.
- **Risks/study notes:** Metadata filename is build-processed (`.stripped`), so packaging/build rules must preserve it.

### FILE: `sources/desktop/kwin/src/plugins/diminactive/metadata.json`
- **Purpose:** Plugin metadata and i18n strings.
- **Important symbols/config:** `KPlugin` block (`Category: Focus`, `Description`, localized `Name`/`Description`, `EnabledByDefault: false`, `License: GPL`), `X-KDE-ConfigModule: kwin_diminactive_config`.
- **Dependencies:** KDE plugin metadata loader.
- **Integration role:** Controls discoverability, default enablement, localized presentation, and linkage to the KCM module.
- **Risks/study notes:** If `X-KDE-ConfigModule` target is not built (when KCMs disabled), settings entry may be unavailable while effect remains loadable.

