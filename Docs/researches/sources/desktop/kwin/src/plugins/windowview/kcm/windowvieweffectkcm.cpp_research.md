# Research: sources/desktop/kwin/src/plugins/windowview/kcm/windowvieweffectkcm.cpp

Source group: `group-011429-50a84e0536a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/windowview/kcm/CMakeLists.txt`

- **Purpose**: Builds the KCM (settings module) for the KWin `windowview` effect.
- **Important build symbols/config**
  - `kwin_windowview_config_SOURCES`: base source list (`windowvieweffectkcm.cpp`).
  - `ki18n_wrap_ui(...)`: compiles `windowvieweffectkcm.ui` into Qt UI code.
  - `kconfig_add_kcfg_files(...)`: generates config accessors from `../windowviewconfig.kcfgc`.
  - `kwin_add_effect_config(...)`: declares the effect config plugin target.
- **Dependencies (link-time)**
  - KDE Frameworks: `KCMUtils`, `CoreAddons`, `GlobalAccel`, `I18n`, `XmlGui`.
  - KWin DBus/effects interface: `KWinEffectsInterface`.
- **Integration role**: Connects UI + config schema + plugin target so System Settings/KWin can load and persist windowview settings.
- **Risks**
  - Tight coupling to generated artifacts (`.ui`, `.kcfgc`); build breaks if paths or generated names change.
  - Missing/incorrect KF6 target names would fail at link time.
- **Study notes**
  - Entry point for understanding how this KCM is assembled; follow `windowviewconfig.kcfgc` next to map `kcfg_*` widgets to stored settings.

## FILE: `sources/desktop/kwin/src/plugins/windowview/kcm/windowvieweffectkcm.cpp`

- **Purpose**: Implements the KCM logic for windowview effect settings and shortcut management.
- **Important symbols/configuration**
  - `K_PLUGIN_CLASS(KWin::WindowViewEffectConfig)`: plugin export/registration.
  - `WindowViewConfig::instance(KWIN_CONFIG)` + `addConfig(WindowViewConfig::self(), widget())`: binds config object to UI.
  - `KActionCollection` (`"kwin"` component, `"windowview"` config group, global scope): defines editable global actions.
  - Actions created:
    - `"Expose"` default `Ctrl+F9`
    - `"ExposeAll"` default `Ctrl+F10`
    - `"ExposeClass"` default `Ctrl+F7`
    - `"ExposeClassCurrentDesktop"` no default
  - `ui.shortcutsEditor->addCollection(...)` and `keyChange -> markAsChanged`: tracks shortcut edits.
  - `save()`: persists KCModule + shortcuts, then DBus call `OrgKdeKwinEffectsInterface::reconfigureEffect("windowview")`.
  - `defaults()`: resets shortcuts to defaults before KCModule defaults.
- **Dependencies**
  - KDE UI/action stack: `KCModule`, `KActionCollection`, `KGlobalAccel`, `KShortcutsEditor`, `KLocalizedString`.
  - KWin DBus interface wrapper: `kwineffects_interface.h`.
  - Qt: `QAction`, `QKeySequence`, DBus connection.
- **Integration role**: Runtime glue between config storage, shortcut editor UI, and live KWin effect reconfiguration.
- **Risks**
  - Hardcoded action IDs/text must stay aligned with KWin action handling expectations.
  - Shortcut defaults may conflict with user/system conventions.
  - Requires session DBus + running KWin effect service for immediate reconfigure behavior.
  - Includes both `windowvieweffectkcm.moc` and `moc_windowvieweffectkcm.cpp`; unusual pattern can be fragile if build/MOC strategy changes.
- **Study notes**
  - Key behavioral path: constructor setup → `save()` DBus reconfigure.
  - Verify where these action IDs are consumed in effect runtime code when tracing shortcut dispatch.

## FILE: `sources/desktop/kwin/src/plugins/windowview/kcm/windowvieweffectkcm.h`

- **Purpose**: Declares the KCM class for windowview settings.
- **Important symbols**
  - `class WindowViewEffectConfig : public KCModule`
  - `Q_OBJECT`
  - Overrides: `save()`, `defaults()`
  - Member: `Ui::WindowViewEffectConfig ui`
- **Dependencies**
  - `KCModule` base class.
  - Generated UI header `ui_windowvieweffectkcm.h`.
- **Integration role**: Defines plugin-facing type used by `K_PLUGIN_CLASS` in the `.cpp`.
- **Risks**
  - Minimal; mostly structural. Breakage likely only if UI class name/header generation changes.
- **Study notes**
  - Confirms this module relies on Qt Designer-generated UI rather than manual widget construction.

## FILE: `sources/desktop/kwin/src/plugins/windowview/kcm/windowvieweffectkcm.ui`

- **Purpose**: Qt Designer form for windowview KCM.
- **Important UI/config elements**
  - Root widget/class: `WindowViewEffectConfig`.
  - `QCheckBox` named `kcfg_IgnoreMinimized` with label “Ignore minimized windows”.
    - `kcfg_` prefix indicates auto-binding to KConfigXT setting via `addConfig(...)`.
  - `KShortcutsEditor` named `shortcutsEditor`, `actionTypes = GlobalAction`.
- **Dependencies**
  - Custom widget declaration for `KShortcutsEditor` (`kshortcutseditor.h`).
  - Requires `ki18n_wrap_ui`/uic generation at build time.
- **Integration role**: Supplies declarative UI consumed by `ui.setupUi(widget())` in KCM implementation.
- **Risks**
  - Renaming `kcfg_IgnoreMinimized` without matching config schema updates breaks automatic setting binding.
  - Layout is simple but fixed initial geometry; behavior depends on runtime layout policies.
- **Study notes**
  - Fast way to identify persisted options: inspect `kcfg_*` object names.
  - Shortcut editor is configured for global actions only, matching use of `KGlobalAccel`.

