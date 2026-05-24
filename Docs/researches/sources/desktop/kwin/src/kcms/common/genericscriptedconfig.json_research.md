# Research: sources/desktop/kwin/src/kcms/common/genericscriptedconfig.json

Source group: `group-011261-e9d9794365d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/kcms/common/CMakeLists.txt`
- **Purpose**: Builds KWin KCM common components: shared library `kcmkwincommon` (effects model logic) and module plugin `kcm_kwin4_genericscripted` (generic scripted config UI loader).
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="kcmkwincommon"` compile definition.
  - `qt_add_dbus_interface(...)` generates DBus client stubs from KWin Effects XML.
  - `kcmkwincommon` is `SHARED` with `SOVERSION 6`; `kcm_kwin4_genericscripted` is `MODULE`.
  - Install destinations differ: shared lib via default target args; module into `${KDE_INSTALL_PLUGINDIR}/kwin/effects/configs`.
- **Dependencies**:
  - Qt: `Core`, `DBus`, `Quick`, `UiTools`.
  - KF6: `CoreAddons`, `ConfigCore`, `I18n`, `Package`, `KCMUtils`, `XmlGui`.
- **Integration role**:
  - Provides reusable model/backend used by KWin effects KCM UIs.
  - Exposes generic config module discoverable by plugin metadata (`X-KDE-Library`).
- **Risks**:
  - `kwin_effects_dbus_xml` is referenced for generic module generation but defined externally; build breaks if not set upstream.
  - ABI/version coupling via `SOVERSION 6` requires coordinated changes.
- **Study notes**:
  - Track where `org.kde.kwin.Effects.xml` and `kwin_effects_dbus_xml` are defined to understand DBus API source of truth.

## `sources/desktop/kwin/src/kcms/common/Messages.sh`
- **Purpose**: Extracts translatable strings from `*.cpp` into `kcmkwincommon.pot`.
- **Important symbols/config**: Uses `$XGETTEXT` and `$podir`.
- **Dependencies**: Shell tooling + gettext extraction environment provided by KDE l10n tooling.
- **Integration role**: Translation pipeline hook for this directory.
- **Risks**: Only scans `.cpp` files; strings in other file types are ignored.
- **Study notes**: Confirm CI/l10n jobs invoke this script and set required env vars.

## `sources/desktop/kwin/src/kcms/common/effectsmodel.cpp`
- **Purpose**: Implements `EffectsModel` (`QAbstractItemModel`) for listing, editing, and persisting KWin effect state, including metadata/about/config actions.
- **Important symbols/config**:
  - `translatedCategory()` maps fixed category keys to localized headers.
  - Role mapping via `roleNames()` and `data()` supports QML/UI consumption.
  - Loaders: `loadBuiltInEffects`, `loadJavascriptEffects`, `loadPluginEffects`.
  - Persistence in `save()` to `kwinrc` group `Plugins`, key `<serviceName>Enabled`.
  - Async support probing via DBus `OrgKdeKwinEffectsInterface::areEffectsSupported`.
  - Exclusive-group enforcement in `setData(StatusRole)` disables peers on enable.
- **Dependencies**:
  - KConfig/KSharedConfig, KPluginMetaData, KPackage loader.
  - Qt DBus async call watcher + Qt model/view.
  - KCM UI integration (`KCMultiDialog`, about dialog).
- **Integration role**:
  - Core backend for effects KCMs; merges multiple effect sources, filters (`excludeExclusiveGroups`, `excludeEffects`), sorts, exposes configurable/about actions.
- **Risks**:
  - Known behavior: setting `StatusRole` always marks effect changed (config churn).
  - In DBus callback, mismatched support list count returns early without `commit()`; model may stay unrefreshed and `loaded()` not emitted.
  - Category localization relies on hardcoded list; unknown categories stay untranslated (debug log only).
  - `requestAbout()` uses dynamic author strings through `i18n(...)`, which is unusual for runtime metadata.
- **Study notes**:
  - Understand `EnabledUndeterminded` semantics (default decided at runtime) before changing save/default logic.
  - Verify UI behavior when DBus unavailable/error/mismatched reply.

## `sources/desktop/kwin/src/kcms/common/effectsmodel.h`
- **Purpose**: Declares `EffectsModel` API, roles, status enum, load/save/default workflows, and filtering hooks.
- **Important symbols/config**:
  - `AdditionalRoles` includes metadata, status, support, config-module, and default-function roles.
  - `Status` tri-state: `Disabled`, `EnabledUndeterminded`, `Enabled`.
  - `LoadOptions::KeepDirty` preserves unsaved local edits across reload.
  - `EffectData` struct is canonical in-memory model schema.
  - `virtual bool shouldStore(...) const` extension point.
- **Dependencies**: `QAbstractItemModel`, QtQuick item context, KConfig.
- **Integration role**: Contract consumed by KCM/QML and subclass/custom filters.
- **Risks**:
  - Typo in enum name (`EnabledUndeterminded`) is public API; hard to rename without compatibility work.
  - Many roles/status behaviors are implicit coupling points for QML and tests.
- **Study notes**:
  - Map each role to concrete QML usages before refactors; role-name changes are breaking.

## `sources/desktop/kwin/src/kcms/common/genericscriptedconfig.cpp`
- **Purpose**: Generic KCModule implementation that loads scripted effect/script config UIs (`main.xml` + `config.ui`) from installed package paths.
- **Important symbols/config**:
  - Factory dispatch on args: `(pluginId, packageType)` and package type `KWin/Effect` or `KWin/Script`.
  - `createUi()` path resolution order: `kwin-wayland/<type>/<id>` then `kwin/<type>/<id>`.
  - Validates `metadata.json`, `contents/config/main.xml`, `contents/ui/config.ui`.
  - Uses `KConfigLoader` + `QUiLoader` for runtime settings binding.
  - Translation domain from `X-KWin-Config-TranslationDomain`; installs `KLocalizedTranslator`.
  - `ScriptedEffectConfig::reload()` sends DBus `reconfigureEffect(packageName())`.
- **Dependencies**:
  - KCModule framework, KLocalizedString/Translator, KConfigXT loader, Qt UI loader, DBus interface stub.
- **Integration role**:
  - Enables effects/scripts to ship self-contained UI/config metadata without dedicated compiled KCM code.
- **Risks**:
  - Runtime file/path dependency means packaging mistakes surface as runtime error labels.
  - `ScriptingConfig::reload()` is TODO (no post-save runtime apply path).
  - Translator installed globally on app instance; scope/lifecycle should be monitored in multi-module contexts.
- **Study notes**:
  - Check expected package layout contract and metadata keys for third-party scripted effects.

## `sources/desktop/kwin/src/kcms/common/genericscriptedconfig.h`
- **Purpose**: Declares plugin factory and generic/specialized config module classes.
- **Important symbols/config**:
  - `GenericScriptedConfigFactory` plugin metadata points to `genericscriptedconfig.json`.
  - Abstract hooks: `typeName()`, `configGroup()`, `reload()`.
  - Concrete subclasses: `ScriptedEffectConfig`, `ScriptingConfig`.
- **Dependencies**: `KCModule`, `KPluginFactory`, `KConfigGroup`.
- **Integration role**:
  - Plugin entry point for KCM loader to instantiate modules by package type.
- **Risks**:
  - Constructor accepts `args` but base class only stores keyword; factory must validate argument shape (done in cpp).
- **Study notes**:
  - Follow call chain from `EffectsModel::requestConfigure()` to this factory for end-to-end config opening.

## `sources/desktop/kwin/src/kcms/common/genericscriptedconfig.json`
- **Purpose**: KDE service metadata mapping plugin library name.
- **Important symbols/config**:
  - `"Type": "Service"`
  - `"X-KDE-Library": "kcm_kwin4_genericscripted"`
- **Dependencies**: KDE plugin discovery/loader metadata conventions.
- **Integration role**:
  - Makes the generic config module loadable via module id referenced in effect metadata (`X-KDE-ConfigModule`).
- **Risks**:
  - Library name mismatch with built module breaks runtime config dialog loading.
- **Study notes**:
  - Keep this in sync with CMake target/install output names.

