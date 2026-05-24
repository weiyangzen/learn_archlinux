# Research: sources/desktop/plasma-workspace/kcms/lookandfeel/lookandfeelnamevalidator.cpp

Source group: `group-012581-4f4ab8db66fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/CMakeLists.txt`
- **Purpose:** Build and install the `kcm_lookandfeel` KCM (System Settings module) plus related subcomponents.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_lookandfeel"`, `kcmutils_add_qml_kcm(kcm_lookandfeel)`, `kconfig_target_kcfg_file(...)`, `kcmutils_generate_module_data(...)`, installs `lookandfeelsettings.kcfg` and `lookandfeel.knsrc`.
- **Dependencies:** Qt DBus; KDE Frameworks (`ConfigGui`, `I18n`, `KCMUtils`, `KCMUtilsQuick`, `NewStuffCore`); Plasma `PW::KLookAndFeel`.
- **Integration role:** Wiring point that ties C++ sources, generated settings/data classes, plugin metadata, and KNewStuff config into one loadable KCM.
- **Risks:** Build/runtime breakage if generated files (`lookandfeelsettings.h`, `lookandfeeldata.h`) or install dirs/macros drift; subdirectory coupling (`kded`, `tool`) is implicit.
- **Study notes:** Track generated artifacts from `*.kcfg` and module data macros before changing constructor/property code in `KCMLookandFeel`.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/Messages.sh`
- **Purpose:** i18n extraction script for this module.
- **Important symbols/config:** Uses `$EXTRACTRC` on `*.kcfg` into `rc.cpp`, then `$XGETTEXT` over `*.cpp` and `*.qml` to produce `kcm_lookandfeel.pot`.
- **Dependencies:** KDE translation tooling environment variables and gettext toolchain.
- **Integration role:** Ensures UI strings from both code and config are available to translators.
- **Risks:** Backtick/find patterns are broad; accidental file additions can affect POT contents.
- **Study notes:** If new translatable sources are added with uncommon extensions, update extraction logic.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/filedialognamefilters.cpp`
- **Purpose:** Provide localized file dialog filter string for image files.
- **Important symbols/config:** `FileDialogNameFilters::imageFiles()`, `QImageReader::supportedImageFormats()`, `i18nc("...","Image Files (%1)", ...)`.
- **Dependencies:** Qt image format registry; KDE i18n.
- **Integration role:** QML-consumable singleton helper for screenshot/preview file picking UX.
- **Risks:** Filter depends on runtime codec support; wildcard list could be long and unsorted.
- **Study notes:** Good example of keeping UI text localizable while assembling dynamic extension lists.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/filedialognamefilters.h`
- **Purpose:** QObject interface exposing file-filter utility to QML.
- **Important symbols/config:** `Q_INVOKABLE QString imageFiles() const`.
- **Dependencies:** Qt `QObject`.
- **Integration role:** Declares API registered as singleton in `KCMLookandFeel` constructor.
- **Risks:** Minimal; API surface is tiny and stable.
- **Study notes:** Keep method name/semantics aligned with QML usage to avoid stringly-typed breakage.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/kcm.cpp`
- **Purpose:** Core logic for Global Theme KCM: model population, selection, apply/defaults, install/uninstall handling, and QML type registration.
- **Important symbols/config:**  
  - Plugin factory: `K_PLUGIN_FACTORY_WITH_JSON(..., "kcm_lookandfeel.json", ...)`.  
  - QML registrations for `KCMLookandFeel`, `LookAndFeelInformation`, `ItemModelRow`, `LookAndFeelNameValidator`, `ScreenshotMaker`, `FileDialogNameFilters`.  
  - Role-backed `QStandardItemModel` with custom roles (`PluginNameRole`, `ContentsRole`, etc.).  
  - State flow: `themeContents`, `selectedContents`, `resetSelectedContents()`.  
  - Persistence/apply path: `settings()->lookAndFeelPackage()`, `save()`, `m_lnf->save(package, m_selectedContents)`.
- **Dependencies:** KPackage loader; `KLookAndFeelManager`; KNS entry updates; Qt model/view, collator, DBus (indirect via helpers), standard paths.
- **Integration role:** Main bridge between UI (QML), settings backend (`LookAndFeelData/Settings`), package metadata, and actual Plasma look-and-feel operations.
- **Risks:**  
  - `pluginIndex()` returning `-1` is used in lookups; code assumes safe behavior from invalid indexes.  
  - `saveCurrentTheme()` appends without deduping existing IDs in model.  
  - Theme content reset logic intentionally drops layout when appearance exists; behavior-sensitive UX rule.  
  - KNS install/uninstall heuristics infer plugin id from file paths.
- **Study notes:** If modifying apply/remove behavior, trace both model roles and `KLookAndFeelManager` content flags to avoid partial-apply regressions.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/kcm.h`
- **Purpose:** Public/Qt metaobject declarations for KCM and helper types used from QML.
- **Important symbols/config:**  
  - `ItemModelRow` (`QQmlParserStatus`) computes row index by role/value.  
  - `LookAndFeelInformation` projects name/preview/variant for a package ID.  
  - `KCMLookandFeel` properties (`settings`, `model`, `themeContents`, `selectedContents`, `plasmaLocked`) and invokables (`removeRow`, `knsEntryChanged`, `reloadConfig`).
- **Dependencies:** KDE KCM base class and look-and-feel APIs; Qt model/property system.
- **Integration role:** Defines QML-facing contract and model role enum consumed across UI logic.
- **Risks:** API contract changes here ripple to QML and generated config wiring.
- **Study notes:** Role enum stability is critical; renumbering/reordering can silently break bindings.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/kcm_lookandfeel.json`
- **Purpose:** KPlugin metadata and discoverability information for System Settings.
- **Important symbols/config:** `Name`, `Description`, icon, bug URL, doc path, keywords, category (`themes`), weight.
- **Dependencies:** KDE plugin metadata loader and localization system.
- **Integration role:** Makes module visible/searchable in System Settings and ties docs/bug routes.
- **Risks:** Large localized keyword/name surface can drift from actual feature scope.
- **Study notes:** Functional behavior is not here; this is UX/discovery and packaging metadata.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/lookandfeel.knsrc`
- **Purpose:** KNewStuff provider configuration for downloadable global themes.
- **Important symbols/config:** `Categories=Global Themes (Plasma 6)`, `ContentWarning=Executables`, `KPackageStructure=Plasma/LookAndFeel`, `AdoptionCommand=plasma-apply-lookandfeel --apply %f`.
- **Dependencies:** KNewStuff and kpackage workflow.
- **Integration role:** Drives “Get New…” catalog behavior and post-install adoption command.
- **Risks:** `ContentWarning=Executables` signals security-sensitive payload class; adoption command correctness is critical.
- **Study notes:** Category/version coupling (`Plasma 6`) affects what users see in store results.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/lookandfeelnamevalidator.cpp`
- **Purpose:** Validator preventing duplicate theme names/IDs when saving current theme.
- **Important symbols/config:** `validate(QString&, int&)` returns `Intermediate` if input matches existing `DisplayRole` name or `PluginNameRole` id.
- **Dependencies:** Qt validator/model APIs; KCM role enum.
- **Integration role:** UI guardrail for naming collisions in create/save flow.
- **Risks:** Exact-match only; no normalization/case-folding, so near-duplicates may pass.
- **Study notes:** Returning `Intermediate` (not `Invalid`) suggests UX allows editing continuation while blocking final acceptance upstream.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/lookandfeelnamevalidator.h`
- **Purpose:** Declaration of model-aware name validator.
- **Important symbols/config:** `Q_PROPERTY(QAbstractItemModel *model ...)`, overridden `validate`.
- **Dependencies:** Qt `QValidator`, `QAbstractItemModel`, `QPointer`.
- **Integration role:** Exposes validator to QML/forms with live model swapping.
- **Risks:** If model lifetime/events are mishandled externally, validation results can lag.
- **Study notes:** Keeps coupling light by depending on generic model interface.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/lookandfeelsettings.kcfg`
- **Purpose:** Declarative settings schema persisted in `kdeglobals` group `KDE`.
- **Important symbols/config:**  
  - `LookAndFeelPackage` default `org.kde.breeze.desktop`.  
  - Light/dark alternates (`DefaultLightLookAndFeel`, `DefaultDarkLookAndFeel`).  
  - Automation toggles and idle interval (`AutomaticLookAndFeel*`).
- **Dependencies:** KDE KConfigXT code generation pipeline.
- **Integration role:** Source of generated `LookAndFeelSettings` class used by KCM logic.
- **Risks:** Defaults and key names are compatibility-sensitive; schema edits impact migration and existing user configs.
- **Study notes:** Automation fields imply integration with external switching logic not shown in this file set.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/screenshotmaker.cpp`
- **Purpose:** Asynchronous screenshot capture via XDG desktop portal and signal handoff to UI.
- **Important symbols/config:**  
  - Calls `org.freedesktop.portal.Screenshot.Screenshot` with `{ interactive: true }`.  
  - `ScreenshotRequest` subscribes to portal `Request::Response` and emits `taken(QUrl)`.  
  - `ScreenshotMaker::accepted(QUrl)` emitted on completion.
- **Dependencies:** Qt DBus classes and portal service on session bus.
- **Integration role:** Enables user-chosen screenshot/preview acquisition in theme save flow without direct compositor-specific code.
- **Risks:** Silent failure path logs warning but emits no explicit error signal from `ScreenshotMaker`; portal availability/permissions are external failure points.
- **Study notes:** Uses portal request object path callback pattern; good reference for other async portal integrations.

## `sources/desktop/plasma-workspace/kcms/lookandfeel/screenshotmaker.h`
- **Purpose:** Declarations for screenshot request helper and screenshot service object.
- **Important symbols/config:** `ScreenshotRequest::taken`, `ScreenshotMaker::take`, `ScreenshotMaker::accepted`.
- **Dependencies:** Qt `QObject`; QVariant/QUrl types via slots/signals.
- **Integration role:** QML/C++ boundary for initiating screenshot capture and receiving result URL.
- **Risks:** `m_waiting` exists but is unused in provided implementation, suggesting potential unfinished reentrancy guard.
- **Study notes:** If multi-click/reentry bugs appear, start by reconciling header state (`m_waiting`) with current `take()` logic.

