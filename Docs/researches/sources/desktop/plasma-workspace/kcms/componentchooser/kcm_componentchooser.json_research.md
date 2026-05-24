# Research: sources/desktop/plasma-workspace/kcms/componentchooser/kcm_componentchooser.json

Source group: `group-012550-c2c3a121b368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/componentchooser/CMakeLists.txt`
- **Purpose:** Build definition for the `kcm_componentchooser` KDE Control Module (QML KCM plugin).
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_componentchooser"`, `kcmutils_add_qml_kcm(kcm_componentchooser)`, generated config class via `kconfig_add_kcfg_files(... terminal_settings.kcfgc ...)`.
- **Dependencies:** Qt Core and KDE Frameworks modules (`CoreAddons`, `I18n`, `KCMUtilsQuick`, `Service`, `KIOWidgets`, `ConfigGui`, `KCMUtils`).
- **Integration role:** Collects base chooser + per-component chooser sources into one plugin target.
- **Risks:** Tight coupling to many component source files; missing one source or link lib will break plugin load/build.
- **Study notes:** This file is the top-level map of feature scope (which chooser categories exist).

## `sources/desktop/plasma-workspace/kcms/componentchooser/Messages.sh`
- **Purpose:** i18n extraction script for translatable strings.
- **Important symbols/config:** `$EXTRACTRC` over `*.kcfg`; `$XGETTEXT` over `*.cpp` and `*.qml`; output POT is `kcm_componentchooser.pot`.
- **Dependencies:** KDE translation tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Ensures UI/config strings are picked up for localization.
- **Risks:** If new translatable files use other extensions/paths, they can be missed.
- **Study notes:** Includes both C++ and QML extraction, so translations are split across runtime layers.

## `sources/desktop/plasma-workspace/kcms/componentchooser/applicationmodel.cpp`
- **Purpose:** `QAbstractItemModel` backing list of candidate applications for one chooser category.
- **Important symbols/config:** `addApplication`, `load`, `currentIndex`, `defaultIndex`, `addApplicationBeforeLast`, `findByStorageId`, `roleNames`; roles include `name/icon/storageId/isSelected/execLine`.
- **Dependencies:** `KApplicationTrader`, `KService`, `KLocalizedString`, `ComponentChooser::serviceSupportsMimeType`.
- **Integration role:** Feeds QML UI with application entries; appends sentinel `"Other…"` entry for open-with workflow.
- **Risks:** `m_defaultIndex` is not reset in `load()` before recomputing; stale default index is possible across reloads. `columnCount()` returns `0` for root index, which can be fragile for model consumers expecting `1`.
- **Study notes:** Selection state is single-choice and enforced by clearing all `isSelected` flags in `setData`.

## `sources/desktop/plasma-workspace/kcms/componentchooser/applicationmodel.h`
- **Purpose:** Interface for the application list model used by component chooser UI.
- **Important symbols/config:** `Roles` enum (`Icon`, `StorageId`, `IsDefault`, `Selected`, `ExecLine`), `load(...)`, `currentIndex()`, `defaultIndex()`.
- **Dependencies:** Qt model API, `KService`.
- **Integration role:** Exposes QML-readable role names and mutation APIs used by `ComponentChooser`.
- **Risks:** Declares `IsDefault` role but implementation does not provide data for it; potential dead/legacy API surface.
- **Study notes:** Uses `std::optional<int>` for default index presence, which simplifies “no known default” handling upstream.

## `sources/desktop/plasma-workspace/kcms/componentchooser/componentchooser.cpp`
- **Purpose:** Core chooser logic for one default-app category (load/select/save/association conflict handling).
- **Important symbols/config:** `load`, `select`, `saveMimeTypeAssociations`, `unsupportedMimeTypes`, `mimeTypesNotAssociated`, `save`, `isSaveNeeded`, `serviceSupportsMimeType`, `forceReloadServiceCache`.
- **Dependencies:** `KApplicationTrader`, `KOpenWithDialog`, `KSharedConfig`, `KBuildSycocaProgressDialog`, `KService`, `QMimeDatabase`, DBus-related Qt classes.
- **Integration role:** Bridges UI model state to XDG/KDE app association persistence (`mimeapps.list`) and service cache refresh.
- **Risks:** Global cache hack (`ksycoca_ms_between_checks`) is inherently brittle; typo in API name `saveAssociationUnsuportedMimeTypes` is permanent ABI/UI surface unless changed carefully.
- **Study notes:** Base `mimeTypes()` returns empty; subclasses must provide category-specific MIME/scheme lists for meaningful saves.

## `sources/desktop/plasma-workspace/kcms/componentchooser/componentchooser.h`
- **Purpose:** Public QObject/QML-facing API for a single chooser category.
- **Important symbols/config:** Q_PROPERTY set for `applications`, `index`, `isDefaults`, `unsupportedMimeTypes`, `mimeTypesNotAssociated`, `isSaveNeeded`; helper `PairQml` gadget for QML pair transport.
- **Dependencies:** `ApplicationModel`, `KService`, Qt meta-object system.
- **Integration role:** Contract between QML frontend and per-category chooser implementations.
- **Risks:** Declares `isSaveNeededChanged` signal but implementation primarily emits `indexChanged`/`modelChanged`; possible notification mismatch for some bindings.
- **Study notes:** `reBuildCacheAndLoad()` is declared private but not defined/used in shown code.

## `sources/desktop/plasma-workspace/kcms/componentchooser/kcm_componentchooser.cpp`
- **Purpose:** Top-level KCM module that aggregates all component choosers and coordinates load/defaults/save.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`, constructor wiring of chooser instances, `save()` batch behavior, DBus call to `org.kde.klauncher5` `reparseConfiguration`.
- **Dependencies:** `KQuickManagedConfigModule`, all concrete chooser component classes, Qt DBus, KDE sycoca rebuild utilities.
- **Integration role:** Exposes all chooser categories to System Settings and applies changes in one transaction-like pass.
- **Risks:** Save path always sends KLauncher reparse and sycoca reload after attempted saves; if one chooser save fails silently, state consistency may be unclear.
- **Study notes:** Tracks `componentsSaved` and calls `onSaved()` only for changed choosers, which keeps per-chooser dirty state updates scoped.

## `sources/desktop/plasma-workspace/kcms/componentchooser/kcm_componentchooser.h`
- **Purpose:** Class declaration for aggregate KCM module.
- **Important symbols/config:** Q_PROPERTY exports for each chooser category; overrides `defaults/load/save/isDefaults/isSaveNeeded`.
- **Dependencies:** `KQuickManagedConfigModule`, `ComponentChooser`.
- **Integration role:** Defines plugin-facing API consumed by QML and KCM runtime.
- **Risks:** Many raw pointer members; ownership is parented in ctor, but maintenance risk grows with category count.
- **Study notes:** Category list here must stay synchronized with ctor/save/load/isDefaults/isSaveNeeded implementations.

## `sources/desktop/plasma-workspace/kcms/componentchooser/kcm_componentchooser.json`
- **Purpose:** KPlugin metadata and localization catalog for the KCM.
- **Important symbols/config:** `KPlugin` block (`Name`, `Description`, `Icon`, `FormFactors`), `X-KDE-System-Settings-Parent-Category`, `X-KDE-Weight`, large multilingual keyword index.
- **Dependencies:** KDE plugin metadata loader and System Settings categorization/search.
- **Integration role:** Controls discoverability, placement, and translated presentation in settings UI.
- **Risks:** Keyword metadata can drift from actual supported chooser categories if code evolves.
- **Study notes:** Extensive localized keywords indicate search relevance is an intentional UX feature.

## `sources/desktop/plasma-workspace/kcms/componentchooser/terminal_settings.kcfg`
- **Purpose:** Declarative config schema for terminal defaults.
- **Important symbols/config:** `General/TerminalApplication` default `konsole`; `General/TerminalService` default `org.kde.konsole.desktop`; backing file `kdeglobals`.
- **Dependencies:** KDE KConfigXT schema system.
- **Integration role:** Provides typed settings consumed through generated `TerminalSettings` class.
- **Risks:** Hardcoded defaults assume Konsole availability.
- **Study notes:** Stores both executable-style name and desktop service ID, reflecting legacy/compat needs.

## `sources/desktop/plasma-workspace/kcms/componentchooser/terminal_settings.kcfgc`
- **Purpose:** Codegen instructions for `terminal_settings.kcfg`.
- **Important symbols/config:** `ClassName=TerminalSettings`, `Mutators=true`, `DefaultValueGetters=true`, `ParentInConstructor=true`.
- **Dependencies:** `kconfig_add_kcfg_files` in CMake invokes this generator.
- **Integration role:** Produces strongly-typed C++ config wrapper used by terminal chooser logic.
- **Risks:** Generated API shape is controlled here; changing flags can break call sites.
- **Study notes:** `Mutators=true` indicates runtime write support is expected, not read-only configuration.

