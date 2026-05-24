# Research: sources/desktop/kwin/src/plugins/glide/glideconfig.kcfgc

Source group: `group-011328-3cd4b4ed4a81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/glide/CMakeLists.txt`
- **Purpose:** Build wiring for the Glide built-in KWin effect and its optional KCM config module.
- **Important symbols/config:**
  - `glide_SOURCES`: `glide.cpp`, `main.cpp`, plus generated config class from `glideconfig.kcfgc`.
  - `kwin_add_builtin_effect(glide ...)`: registers effect in KWin build.
  - `if (KWIN_BUILD_KCMS)`: gates GUI config plugin build.
- **Dependencies:** `kwin`, `KF6::ConfigGui`; config module adds `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::I18n`, `Qt::DBus`, `KWinEffectsInterface`.
- **Integration role:** Connects runtime effect + settings module into KWin plugin ecosystem.
- **Risks:** Config UI/plugin absent when `KWIN_BUILD_KCMS=OFF`; runtime still works with defaults/manual config.
- **Study notes:** This is the entry point for “what gets built” and which generated files exist.

### `sources/desktop/kwin/src/plugins/glide/glide.cpp`
- **Purpose:** Core animation logic for window open/close “glide” effect.
- **Important symbols/config:**
  - `s_blacklist`: excludes specific window classes (session/logout/splash).
  - `reconfigure()`: loads `GlideConfig` and maps settings into `m_inParams`/`m_outParams`.
  - Event hooks: `windowAdded`, `windowClosed`, `windowDataChanged`.
  - Render path: `prePaintWindow()` advances timeline; `apply()` transforms quads + opacity; `postPaintScreen()` drives repaint/cleanup.
  - `isGlideWindow()`: heuristics for inclusion/exclusion (plasmashell, popups, lockscreen, unmanaged X11, etc.).
- **Dependencies:** KWin effects API (`EffectsHandler`, `OffscreenEffect` behavior), Qt math/matrix, timeline/easing, window metadata roles.
- **Integration role:** Sits in KWin effect chain (with offscreen redirection) and animates only eligible windows.
- **Risks:**
  - Heavy per-frame geometry work (`makeRegularGrid(20,20)` + point transforms) may impact low-end GPUs.
  - Heuristic filtering may miss edge cases for app-specific window classes/tags.
  - Uses fixed projection constants; visual artifacts possible on unusual window geometry.
- **Study notes:** Debug flow is `windowAdded/windowClosed` -> animation map update -> `prePaintWindow/apply` each frame -> `postPaintScreen` cleanup.

### `sources/desktop/kwin/src/plugins/glide/glide.h`
- **Purpose:** Public class/interface definition for Glide effect.
- **Important symbols/config:**
  - `GlideAnimation`: stores `deletedRef`, `TimeLine`, and `ItemEffect`.
  - `GlideEffect` properties (`Q_PROPERTY`) expose duration and in/out parameters for config/introspection.
  - `RotationEdge` enum controls pivot edge.
  - `requestedEffectChainPosition() = 50`.
- **Dependencies:** KWin effect/window/timeline/item headers; STL `unordered_map`.
- **Integration role:** Contract between KWin plugin loader/effect framework and implementation in `glide.cpp`.
- **Risks:** Raw `EffectWindow*` as map key requires strict lifecycle cleanup (handled via deleted ref + erase paths, but worth reviewing on regressions).
- **Study notes:** Header clearly shows tunable knobs and effect lifecycle API surface.

### `sources/desktop/kwin/src/plugins/glide/glide.kcfg`
- **Purpose:** Declarative config schema for Glide settings.
- **Important symbols/config:**
  - Group: `Effect-glide`.
  - Entries: `Duration`, `In/OutRotationEdge`, `In/OutRotationAngle`, `In/OutDistance`, `In/OutOpacity`.
  - Opacity entries constrained to `[0.0, 1.0]`.
- **Dependencies:** KDE KConfigXT codegen pipeline.
- **Integration role:** Source of generated `GlideConfig` used by runtime and KCM.
- **Risks:** If UI does not expose all entries, hidden values still affect runtime.
- **Study notes:** This is authoritative for defaults and valid ranges.

### `sources/desktop/kwin/src/plugins/glide/glide_config.cpp`
- **Purpose:** KCModule implementation for configuring Glide in System Settings/KWin effects.
- **Important symbols/config:**
  - `K_PLUGIN_CLASS(KWin::GlideEffectConfig)`.
  - Constructor binds UI to `GlideConfig` via `addConfig(...)`.
  - `save()` triggers DBus call `reconfigureEffect("glide")` on `org.kde.KWin /Effects`.
- **Dependencies:** KCM framework, generated `GlideConfig`, `kwineffects_interface` DBus proxy.
- **Integration role:** Bridge from UI changes to live KWin effect reconfiguration.
- **Risks:** DBus reconfigure path must stay compatible with KWin service/interface names.
- **Study notes:** Runtime reload is explicit on save, not implicit per-widget change.

### `sources/desktop/kwin/src/plugins/glide/glide_config.h`
- **Purpose:** Declaration of `GlideEffectConfig` KCModule class.
- **Important symbols/config:** `save()` override; owns generated UI struct `Ui::GlideEffectConfig`.
- **Dependencies:** `KCModule`, generated `ui_glide_config.h`.
- **Integration role:** Minimal class shell for plugin registration and save behavior.
- **Risks:** Low; mostly boilerplate.
- **Study notes:** Useful mainly to confirm plugin class boundaries.

### `sources/desktop/kwin/src/plugins/glide/glide_config.ui`
- **Purpose:** Qt Designer form for Glide settings UI.
- **Important symbols/config:**
  - `kcfg_*` naming binds widgets to KConfig entries.
  - Exposes duration, in/out rotation edge, angle, distance.
  - `kcfg_Duration` has `specialValueText="Default"` and max 9999 ms.
- **Dependencies:** Qt Widgets/FormLayout; KConfig binding conventions.
- **Integration role:** User-facing control surface for subset of Glide config.
- **Risks:**
  - No widgets for `InOpacity` / `OutOpacity` despite schema entries.
  - Angle/distance widgets are `QSpinBox` (integer), while schema types are `Double`; precision is effectively truncated in UI editing.
- **Study notes:** UI/schema mismatch is the main maintainability issue here.

### `sources/desktop/kwin/src/plugins/glide/glideconfig.kcfgc`
- **Purpose:** KConfigXT generation instructions.
- **Important symbols/config:**
  - `File=glide.kcfg`, `ClassName=GlideConfig`, `NameSpace=KWin`.
  - `Singleton=true`, `Mutators=true`.
- **Dependencies:** KConfigXT generator.
- **Integration role:** Produces strongly-typed config accessors used by runtime and KCM.
- **Risks:** Singleton global config access can complicate tests/mocking.
- **Study notes:** Confirms why code uses `GlideConfig::self()` and static accessors.

### `sources/desktop/kwin/src/plugins/glide/main.cpp`
- **Purpose:** Effect factory registration unit.
- **Important symbols/config:**
  - `KWIN_EFFECT_FACTORY_SUPPORTED(GlideEffect, "metadata.json.stripped", return GlideEffect::supported();)`
- **Dependencies:** KWin effect factory macros; `glide.h`; generated/processed metadata asset.
- **Integration role:** Declares plugin entrypoint and runtime capability check (`OpenGL` + animation support).
- **Risks:** If metadata stripping/generation pipeline changes, factory may fail to load plugin metadata.
- **Study notes:** Keep in sync with metadata filename conventions in KWin build.

### `sources/desktop/kwin/src/plugins/glide/metadata.json`
- **Purpose:** Plugin metadata, i18n strings, categorization, and effect grouping policy.
- **Important symbols/config:**
  - `KPlugin` block: name/description/translations, category, license, default disabled.
  - `X-KDE-ConfigModule: "kwin_glide_config"`.
  - `org.kde.kwin.effect.exclusiveGroup: "toplevel-open-close-animation"`.
- **Dependencies:** KPlugin metadata loader; KWin effect chooser/group semantics.
- **Integration role:** Controls discoverability, localization, config-module linkage, and mutual exclusivity with other top-level open/close animations.
- **Risks:** Wrong `exclusiveGroup` or config module id causes UX conflicts or broken settings linkage.
- **Study notes:** This file governs product-level behavior more than rendering behavior.

