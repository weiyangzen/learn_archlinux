# Research: sources/desktop/kwin/src/plugins/overview/kcm/overvieweffectkcm.cpp

Source group: `group-011367-5e685bf9930b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/overview/kcm/CMakeLists.txt`

- **Purpose:** Builds the Overview effect KCM (settings module) target `kwin_overview_config`.
- **Important symbols/config:**  
  - `kwin_overview_config_SOURCES` starts with `overvieweffectkcm.cpp`.  
  - `ki18n_wrap_ui(...)` generates UI code from `overvieweffectkcm.ui`.  
  - `kconfig_add_kcfg_files(...)` pulls in config bindings from `../overviewconfig.kcfgc`.  
  - `kwin_add_effect_config(...)` registers/builds effect config module.
- **Dependencies:** Links KDE Frameworks modules (`KCMUtils`, `CoreAddons`, `GlobalAccel`, `I18n`, `XmlGui`) plus `KWinEffectsInterface`.
- **Integration role:** Connects UI, KConfigXT-generated settings, and KWin effect-config plugin infrastructure into one loadable KCM.
- **Risks:** Build/link fragility if `overviewconfig.kcfgc` path or generated interface target names change; tight coupling to KF6/KWin helper macros.
- **Study notes:** This file defines the assembly pipeline (UI codegen + config codegen + plugin target), useful starting point for tracing generated classes.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/kcm/overvieweffectkcm.cpp`

- **Purpose:** Implements the KCM logic for Overview effect settings and global shortcut management.
- **Important symbols/config:**  
  - `K_PLUGIN_CLASS(KWin::OverviewEffectConfig)` exports plugin class.  
  - Constructor wires UI (`ui.setupUi(widget())`), loads config (`OverviewConfig::instance(KWIN_CONFIG)`), and binds config widgets via `addConfig(...)`.  
  - Creates `KActionCollection("kwin")` in config group `"Overview"` and global scope.  
  - Registers 4 actions: `"Cycle Overview"`, `"Cycle Overview Opposite"`, `"Overview"`, `"Grid View"`.  
  - Default shortcuts: `Meta+W` for Overview, `Meta+G` for Grid View; cycle actions default empty.  
  - `save()` persists KCM + shortcut editor, then DBus-calls `reconfigureEffect("overview")` on `org.kde.KWin` `/Effects`.  
  - `defaults()` resets shortcuts via `allDefault()` then calls base defaults.
- **Dependencies:** `KCModule`, `KActionCollection`, `KGlobalAccel`, i18n APIs, `KShortcutsEditor` (via UI), and DBus interface wrapper `OrgKdeKwinEffectsInterface`.
- **Integration role:** Acts as bridge between persistent config, shortcut editor UI, global accelerator registry, and runtime KWin effect reconfiguration.
- **Risks:**  
  - Shortcut defaults may conflict with user/system bindings.  
  - DBus reconfigure call has no visible error handling path here.  
  - Action names/IDs are string-based and must stay aligned with runtime consumers.  
  - Includes both `overvieweffectkcm.moc` and `moc_overvieweffectkcm.cpp`; unusual duplication pattern merits build-system awareness.
- **Study notes:** Core behavior lives here; follow action IDs and DBus `reconfigureEffect("overview")` when investigating runtime apply issues.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/kcm/overvieweffectkcm.h`

- **Purpose:** Declares KCM class for Overview effect configuration.
- **Important symbols/config:**  
  - `class OverviewEffectConfig : public KCModule` with `Q_OBJECT`.  
  - Public ctor signature required by plugin loader: `(QObject *parent, const KPluginMetaData &data)`.  
  - Overrides `save()` and `defaults()`.  
  - Holds generated UI struct `::Ui::OverviewEffectConfig ui`.
- **Dependencies:** `KCModule` and generated header `ui_overvieweffectkcm.h`.
- **Integration role:** Defines contract used by plugin factory and KCM runtime.
- **Risks:** Minimal; interface is small, but depends on generated UI class name stability.
- **Study notes:** Good quick map of lifecycle hooks to inspect (`save/defaults`) before deeper runtime tracing.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/kcm/overvieweffectkcm.ui`

- **Purpose:** Qt Designer form defining visible settings and embedded global-shortcut editor.
- **Important symbols/config:**  
  - Checkbox object names use `kcfg_` prefix: `kcfg_IgnoreMinimized`, `kcfg_OrganizedGrid`, `kcfg_FilterWindows` (auto-bound via KConfigXT/KCModule helpers).  
  - Includes `KShortcutsEditor` custom widget with `actionTypes = GlobalAction`.
- **Dependencies:** Qt Widgets + KDE `KShortcutsEditor` (`kshortcutseditor.h`).
- **Integration role:** Supplies configurable controls mapped to Overview config keys and a UI surface for editing global shortcuts.
- **Risks:** UI text/labels are source strings requiring translation pipeline; widget/object-name changes can silently break config binding if keys diverge.
- **Study notes:** `kcfg_*` naming is the critical convention; this file reveals which settings are user-exposed versus shortcut-only logic handled in C++.

