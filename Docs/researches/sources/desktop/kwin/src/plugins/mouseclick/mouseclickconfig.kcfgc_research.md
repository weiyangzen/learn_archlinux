# Research: sources/desktop/kwin/src/plugins/mouseclick/mouseclickconfig.kcfgc

Source group: `group-011360-37c8e9de0198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/CMakeLists.txt`
- **Purpose:** Build and register the `mouseclick` KWin built-in effect, plus optional KCM config module.
- **Important symbols/config:** `mouseclick_SOURCES`, `kconfig_add_kcfg_files(... mouseclickconfig.kcfgc)`, `kwin_add_builtin_effect(mouseclick ...)`, `if (KWIN_BUILD_KCMS)`.
- **Dependencies:** Runtime effect links `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`; config module links `KF6::KCMUtils`, `CoreAddons`, `GlobalAccel`, `I18n`, `XmlGui`, `KWinEffectsInterface`.
- **Integration role:** Wires codegen from KConfig schema and ensures config UI is built only when KCMs are enabled.
- **Risks/study notes:** Build is split by `KWIN_BUILD_KCMS`; missing this option means no GUI config module even though effect exists.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/main.cpp`
- **Purpose:** Plugin entrypoint for effect factory registration.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY(MouseClickEffect, "metadata.json.stripped")`.
- **Dependencies:** `mouseclick.h`; KWin effect factory macro + Qt MOC include.
- **Integration role:** Connects compiled class to plugin metadata used by KWin loader.
- **Risks/study notes:** Minimal glue file; metadata filename must match build-generated stripped JSON.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/metadata.json`
- **Purpose:** KPlugin metadata: name/description/localizations, category, license, default enablement, config module ID.
- **Important symbols/config:** `EnabledByDefault: false`, `Category: Accessibility`, `X-KDE-ConfigModule: kwin_mouseclick_config`.
- **Dependencies:** Consumed by KWin plugin system and KCM discovery.
- **Integration role:** User-visible identity and routing to settings module.
- **Risks/study notes:** Effect is opt-in by default; config module key must stay aligned with CMake target/plugin registration.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/mouseclick.cpp`
- **Purpose:** Full runtime behavior for click/tablet visual feedback effect.
- **Important symbols/config:**
  - Toggle shortcut action `ToggleMouseClick` with default `Meta+*`.
  - Config reload via `MouseClickConfig::self()->read()` into colors/line/ring/text/font.
  - Paint pipeline hooks: `prePaintScreen`, `paintScreen`, `postPaintScreen`.
  - Event handlers: `slotMouseChanged`, `tabletToolProximity/Axis/Tip`.
  - Rendering backends: OpenGL (`drawCircleGl`) and QPainter (`drawCircleQPainter`).
- **Dependencies:** KWin `EffectsHandler`, `EffectFrame`, rendering classes (`RenderTarget`, `RenderViewport`, GL shader/VBO), input events/tablet tool, KDE global shortcuts, generated `mouseclickconfig.h`.
- **Integration role:** Subscribes to KWin input/event loop only when enabled; marks dirty regions and draws animated rings + optional text overlays.
- **Risks:**
  - `tablet` draw loop uses `step = m_ringMaxSize * (1 - pressure)`; if pressure is `1.0`, `step == 0` can cause non-terminating loop.
  - `ringCount` is used in division (`m_ringLife / (m_ringCount * 3)`); UI enforces min 1, but malformed config could still be problematic.
  - GL line width behavior can vary by driver/compositor path.
- **Study notes:** Good example of effect lifecycle + backend-conditional rendering + KConfig-driven parameters.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/mouseclick.h`
- **Purpose:** Declarations for effect class and its event/state helper structs.
- **Important symbols/config:**
  - `BUTTON_COUNT 3`.
  - `MouseClickMouseEvent`, `TabletToolEvent`, `MouseButton`.
  - `MouseClickEffect` properties (`Q_PROPERTY`) expose config/state to Qt/property system.
  - Overrides for paint lifecycle and tablet handlers.
- **Dependencies:** KWin effect APIs (`effect.h`, `effectframe.h`, `timeline.h`), Qt containers/types, localization.
- **Integration role:** Defines data model for per-click animation queue and per-tablet-tool tracking.
- **Risks/study notes:** Macro `BUTTON_COUNT` is global-style; constexpr would be safer/cleaner in modern C++ style.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/mouseclick.kcfg`
- **Purpose:** Authoritative KConfig schema for effect settings.
- **Important symbols/config:** Group `Effect-mouseclick`; entries `Color1/2/3`, `LineWidth`, `RingLife`, `RingSize`, `RingCount`, `ShowText`, `Font`; defaults include RGB button colors and ring timing/size.
- **Dependencies:** Used by KConfig code generation (`mouseclickconfig.kcfgc`) and KCM bindings.
- **Integration role:** Single source of truth for persisted settings consumed by runtime and config UI.
- **Risks/study notes:** `RingCount` has no schema-level minimum here (UI has minimum); invalid config values may bypass UI constraints.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/mouseclick_config.cpp`
- **Purpose:** KCModule implementation for configuring effect settings and shortcut.
- **Important symbols/config:**
  - `K_PLUGIN_CLASS(KWin::MouseClickEffectConfig)`.
  - Shortcut action in component `"kwin"`: `ToggleMouseClick`.
  - `addConfig(MouseClickConfig::self(), widget())` for auto-binding UI to config.
  - `save()` triggers DBus `reconfigureEffect("mouseclick")`.
- **Dependencies:** `KCMUtils/KCModule`, `KActionCollection`, `KGlobalAccel`, generated `mouseclickconfig.h`, `kwineffects_interface.h` DBus proxy.
- **Integration role:** Bridges GUI edits to persisted config and asks running KWin effect to reload.
- **Risks/study notes:** Shortcut default duplicated in runtime and config module; keep both consistent.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/mouseclick_config.h`
- **Purpose:** Header for config KCModule class.
- **Important symbols/config:** `MouseClickEffectConfig : KCModule`, `save()` override, holds `Ui::MouseClickEffectConfigForm` and `KActionCollection*`.
- **Dependencies:** `kcmodule.h`, generated UI header.
- **Integration role:** Declares the config plugin surface used by factory macro in `.cpp`.
- **Risks/study notes:** Simple declaration; lifecycle ownership of `m_actionCollection` is parented (`this`) in impl.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/mouseclick_config.ui`
- **Purpose:** Qt Designer UI for effect settings and global shortcut editor.
- **Important symbols/config:**
  - Tabs: `Basic Settings`, `Advanced Settings`.
  - KConfig-bound widget names (`kcfg_Color1`, `kcfg_RingLife`, `kcfg_ShowText`, etc.).
  - Shortcut editor widget `KShortcutsEditor` with `GlobalAction`.
  - UI-level limits: `RingLife 50..5000`, `RingSize 1..1000`, `RingCount >=1`.
- **Dependencies:** KDE widgets `KColorCombo`, `KFontRequester`, `KShortcutsEditor`.
- **Integration role:** Declarative form consumed by `setupUi()` and auto-connected via `addConfig`.
- **Risks/study notes:** UI constraints protect many invalid values, but direct config edits can still bypass them.

### FILE: `sources/desktop/kwin/src/plugins/mouseclick/mouseclickconfig.kcfgc`
- **Purpose:** KConfigXT codegen instructions for `mouseclick.kcfg`.
- **Important symbols/config:** `ClassName=MouseClickConfig`, `NameSpace=KWin`, `Singleton=true`, `Mutators=true`.
- **Dependencies:** KConfig code generator during build.
- **Integration role:** Produces `mouseclickconfig.h/.cpp` used by runtime effect and KCM.
- **Risks/study notes:** Singleton usage centralizes config state; mutation methods are generated and relied on by config binding.

