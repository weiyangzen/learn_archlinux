# Research: sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailasideconfig.kcfgc

Source group: `group-011406-da60aa6b7231`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/CMakeLists.txt`
- **Purpose:** Builds the `thumbnailaside` built-in KWin effect and (optionally) its KCModule config UI.
- **Important build symbols/config:**  
  - `thumbnailaside_SOURCES` (`main.cpp`, `thumbnailaside.cpp`)  
  - `kconfig_add_kcfg_files(... thumbnailasideconfig.kcfgc)` generates config accessors  
  - `kwin_add_builtin_effect(thumbnailaside ...)` registers effect target  
  - `if (KWIN_BUILD_KCMS)` gates config module build.
- **Dependencies:** `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`; config target adds `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::XmlGui`, `KWinEffectsInterface`.
- **Integration role:** Connects runtime effect + settings module into KWin’s plugin/effects build graph.
- **Risks/study notes:** Effect config module is optional; behavior/settings UI availability depends on `KWIN_BUILD_KCMS`.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/main.cpp`
- **Purpose:** Minimal plugin entrypoint for effect factory registration.
- **Important symbols:** `KWIN_EFFECT_FACTORY(ThumbnailAsideEffect, "metadata.json.stripped")`.
- **Dependencies:** `thumbnailaside.h`, KWin effect factory macro infrastructure, MOC (`main.moc`).
- **Integration role:** Binds C++ effect class to plugin metadata at load time.
- **Risks/study notes:** Very thin file; metadata filename mismatch would break plugin discovery/registration.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/metadata.json`
- **Purpose:** KPlugin metadata and localization for the effect.
- **Important config:**  
  - `KPlugin.Category = "Appearance"`  
  - `EnabledByDefault = false`  
  - `X-KDE-ConfigModule = "kwin_thumbnailaside_config"` links to KCModule.
- **Dependencies:** KDE plugin metadata system, translation catalogs.
- **Integration role:** Controls how effect appears in KWin UI and connects settings module.
- **Risks/study notes:** Large i18n surface; key names (`X-KDE-ConfigModule`) must stay aligned with built target name.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailaside.cpp`
- **Purpose:** Core runtime logic: toggle/add/remove/arrange and paint window thumbnails at screen edge.
- **Important symbols/config:**  
  - Constructor wires config, global shortcut (`Meta+Ctrl+T`), and window lifecycle signals.  
  - `reconfigure()` reads `ThumbnailAsideConfig` (`maxWidth`, `spacing`, `opacity`, `screen`).  
  - `paintScreen()` draws transformed thumbnail windows with configured opacity.  
  - `arrange()` computes scaled thumbnail geometry in a vertical stack on chosen screen.  
  - `isActive()` disables when no thumbnails or screen is locked.
- **Dependencies:** KWin effect APIs (`EffectsHandler`, `EffectWindow`, paint pipeline), `KGlobalAccel`, `KLocalizedString`, generated `thumbnailasideconfig.h`.
- **Integration role:** Hooks into compositor paint loop and KWin event signals to maintain thumbnails dynamically.
- **Risks/study notes:**  
  - Stores raw `EffectWindow*` in hash; relies on KWin signal ordering (`windowClosed`) to avoid stale pointers.  
  - `screen` setting has code support but comment indicates missing GUI option.  
  - Repaint strategy is coarse (`repaintAll` on add/remove/arrange), may cause extra repaint work with many thumbnails.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailaside.h`
- **Purpose:** Declares `ThumbnailAsideEffect` class and internal thumbnail state model.
- **Important symbols/config:**  
  - `Q_PROPERTY` exposure for `maxWidth`, `spacing`, `opacity`, `screen`.  
  - Slots for toggle and window lifecycle/damage handling.  
  - `Data` struct `{ EffectWindow *window, int index, Rect rect }`; `QHash<EffectWindow*, Data> windows`.
- **Dependencies:** `effect/effect.h`, Qt meta-object system, `QHash`.
- **Integration role:** Defines contract with KWin effect base class (`reconfigure`, `paintScreen`, `paintWindow`, `isActive`).
- **Risks/study notes:** Ordering is tracked by explicit `index` because `QHash` iteration is unordered; this is a key design detail.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailaside.kcfg`
- **Purpose:** Declarative config schema for effect settings.
- **Important config entries:**  
  - `MaxWidth` (Int, default `200`)  
  - `Spacing` (Int, default `10`)  
  - `Opacity` (Double, default `50`)  
  - `Screen` (Int, default `-1`)
- **Dependencies:** KDE KConfigXT (`kcfg` schema).
- **Integration role:** Source of generated strongly-typed config class used by runtime and KCModule.
- **Risks/study notes:** `Opacity` typed as `Double` but UI uses `QSpinBox` percent integer; conversion happens in runtime (`/100.0`).

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailaside_config.cpp`
- **Purpose:** KCModule implementation for effect settings + global shortcut editing.
- **Important symbols/config:**  
  - `K_PLUGIN_CLASS(KWin::ThumbnailAsideEffectConfig)` exports module plugin.  
  - `addConfig(ThumbnailAsideConfig::self(), widget())` binds kcfg-backed UI controls.  
  - `KActionCollection("kwin")` + action `ToggleCurrentThumbnail` for global shortcut editing.  
  - `save()` triggers D-Bus `reconfigureEffect("thumbnailaside")`.
- **Dependencies:** KCModule/KCMUtils, KConfigXT generated config, KGlobalAccel, KShortcutsEditor, `OrgKdeKwinEffectsInterface` D-Bus proxy.
- **Integration role:** Persists settings and tells running KWin effect to reload without restart.
- **Risks/study notes:** Shortcut identity must match runtime action object name (`ToggleCurrentThumbnail`) for consistent behavior.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailaside_config.h`
- **Purpose:** Declares KCModule class for effect configuration UI.
- **Important symbols:** `ThumbnailAsideEffectConfig : public KCModule`, override `save()`, holds UI form + `KActionCollection*`.
- **Dependencies:** `kcmodule.h`, generated UI header `ui_thumbnailaside_config.h`.
- **Integration role:** Type declaration consumed by plugin factory and config module build.
- **Risks/study notes:** Lightweight header; lifetime/ownership of `m_actionCollection` is parented to QObject (`this`) in cpp.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailaside_config.ui`
- **Purpose:** Qt Designer UI for appearance settings and shortcut editor.
- **Important widgets/config:**  
  - `kcfg_MaxWidth`, `kcfg_Spacing`, `kcfg_Opacity` (auto-bound by KConfigXT naming convention).  
  - `KShortcutsEditor` configured for `GlobalAction`.
- **Dependencies:** Qt Widgets, KDE `KShortcutsEditor`.
- **Integration role:** Visual frontend consumed by KCModule; values map to `.kcfg` entries.
- **Risks/study notes:** No control for `Screen` despite existing config key; supports comment in runtime about missing GUI option.

### FILE: `sources/desktop/kwin/src/plugins/thumbnailaside/thumbnailasideconfig.kcfgc`
- **Purpose:** KConfigXT codegen control file for `thumbnailaside.kcfg`.
- **Important config:**  
  - `ClassName=ThumbnailAsideConfig`  
  - `NameSpace=KWin`  
  - `Singleton=true`  
  - `Mutators=true`.
- **Dependencies:** `kconfig_add_kcfg_files` in CMake, KConfigXT generator.
- **Integration role:** Produces generated config API used in both runtime effect and KCModule.
- **Risks/study notes:** Singleton pattern simplifies access but couples code to global config instance semantics.

