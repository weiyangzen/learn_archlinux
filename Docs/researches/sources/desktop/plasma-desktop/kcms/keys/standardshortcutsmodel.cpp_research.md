# Research: sources/desktop/plasma-desktop/kcms/keys/standardshortcutsmodel.cpp

Source group: `group-011882-1955a082fdd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/keys/CMakeLists.txt`
- **Purpose:** Builds the Shortcuts KCM and a shared backend library (`kglobalaccelmodel`), wires D-Bus interface codegen, logging category export, and installs default scheme files.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_keys"`, generated interfaces from `kf6_org.kde.KGlobalAccel*.xml`, targets `kglobalaccelmodel` and `kcm_keys`, logging category `org.kde.kcm_keys`.
- **Dependencies:** Qt (`Core`, `Gui`, `DBus`, `Quick`), KDE Frameworks (`ConfigGui`, `GlobalAccel`, `I18n`, `Service`, `KCMUtils`, `KIOWidgets`, `KCMUtilsQuick`).
- **Integration role:** Central build glue for model layer + QML KCM plugin + installed `.kksrc` presets.
- **Risks/study notes:** D-Bus sources are compiled into both library and KCM target (intentional but duplicated compile); ABI/export concerns hinge on generated export header and `SOVERSION`.

## `sources/desktop/plasma-desktop/kcms/keys/Messages.sh`
- **Purpose:** Extracts translatable strings from `.cpp` and `.qml` into `kcm_keys.pot`.
- **Important symbols/config:** Uses `$XGETTEXT` + `find . -name "*.cpp" -o -name "*.qml"`.
- **Dependencies:** KDE translation tooling environment variables/scripts.
- **Integration role:** Localization extraction entrypoint for this module.
- **Risks/study notes:** Shell `find` expression lacks parentheses; behavior is usually fine here but operator precedence is worth remembering when extending.

## `sources/desktop/plasma-desktop/kcms/keys/basemodel.cpp`
- **Purpose:** Implements two-level tree model behavior for components/actions and shared shortcut mutation logic.
- **Important symbols/config:** `m_components`, roles (`ActiveShortcutsRole`, `CustomShortcutsRole`, `IsRemovableRole`, etc.), methods `addShortcut`, `disableShortcut`, `changeShortcut`, `defaults`, `needsSave`, `isDefault`.
- **Dependencies:** Qt model APIs, `KDesktopFile`, `KConfigGroup`, `KService`, i18n, logging.
- **Integration role:** Base class used by both global shortcuts model and standard shortcuts model; primary data provider to QML.
- **Risks/study notes:** `defaults()` can emit range updates with potentially invalid end index when a component has zero actions; removal policy for runtime components is intentionally permissive due detection limits.

## `sources/desktop/plasma-desktop/kcms/keys/basemodel.h`
- **Purpose:** Declares shared model/data structures and abstract persistence API.
- **Important symbols/config:** `ComponentNS::ComponentType` (`Application`, `Command`, `SystemService`, `CommonAction`), structs `Action`/`Component`, abstract `load/save/import/export`.
- **Dependencies:** Qt model/QML meta-object exposure (`Q_NAMESPACE`, `Q_ENUM_NS`, `Q_INVOKABLE`).
- **Integration role:** Contract layer for interchangeable shortcut sources and QML role schema.
- **Risks/study notes:** `using namespace ComponentNS;` in header increases namespace bleed; role numbering starts at `Qt::UserRole`.

## `sources/desktop/plasma-desktop/kcms/keys/filteredmodel.cpp`
- **Purpose:** Filters merged shortcuts tree by text and optional hiding of `_launch` command action.
- **Important symbols/config:** `m_filter`, `m_showsLaunchAction`, `filterAcceptsRow`, `setRecursiveFilteringEnabled(true)`.
- **Dependencies:** `QSortFilterProxyModel`, `BaseModel` role IDs, `QKeySequence` formatting (native + portable).
- **Integration role:** UI-facing filtered view over combined model.
- **Risks/study notes:** Text matching is case-insensitive substring; performance scales with number of shortcuts and per-row key formatting checks.

## `sources/desktop/plasma-desktop/kcms/keys/filteredmodel.h`
- **Purpose:** Declares filter proxy API for QML.
- **Important symbols/config:** Q_PROPERTY `filter` and `showsLaunchAction`; signals `filterChanged`, `showsLaunchActionChanged`.
- **Dependencies:** Qt meta-object/property system.
- **Integration role:** Exposes runtime filtering controls to QML.
- **Risks/study notes:** None major; minimal state container.

## `sources/desktop/plasma-desktop/kcms/keys/globalaccelmodel.cpp`
- **Purpose:** Implements global shortcuts source backed by `org.kde.kglobalaccel` D-Bus.
- **Important symbols/config:** `KGlobalAccelInterface`, async `load()` via `allComponents()/allShortcutInfos()`, `save()` two-phase apply (remove conflicts first, then final set), `addApplication`, `removeComponent`, `import/export`.
- **Dependencies:** Qt DBus, KF6 `KGlobalAccel`, `KGlobalShortcutInfo`, `KService`, `KApplicationTrader`, `KDesktopFile`, i18n/logging.
- **Integration role:** Main mutable source for per-app/global shortcut assignments and command components.
- **Risks/study notes:**  
  - `saveAction()` does blocking `waitForFinished()` in UI thread (possible responsiveness issues).  
  - `load()` allocates `pendingCalls` heap counter; empty component list path does not finalize/reset via callback loop.  
  - `addApplication()` captures insertion iterator across async DBus calls; concurrent model mutations can invalidate ordering assumptions.  
  - `removeComponent()` computes row from `find_if` without explicit not-found guard.

## `sources/desktop/plasma-desktop/kcms/keys/globalaccelmodel.h`
- **Purpose:** Declares global-accelerator-backed model interface and signals.
- **Important symbols/config:** `isValid()`, `errorOccured`, `applicationAdded`, private helpers `loadComponent/saveAction/removeComponent`.
- **Dependencies:** `BaseModel`, DBus-facing types.
- **Integration role:** Typed boundary consumed by KCM controller/UI.
- **Risks/study notes:** Error signaling is coarse (single user-facing message for many DBus failures).

## `sources/desktop/plasma-desktop/kcms/keys/kcm_keys.cpp`
- **Purpose:** KCM controller/plugin entry: registers QML types, creates models, handles save/load/defaults, scheme import/export, conflict resolution dialogs, app/command management.
- **Important symbols/config:** plugin factory (`kcm_keys.json`), models (`GlobalAccelModel`, `StandardShortcutsModel`, `ShortcutsModel`, `FilteredShortcutsModel`), methods `writeScheme`, `loadScheme`, `addCommand`, `requestKeySequence`.
- **Dependencies:** KCM framework (`KQuickConfigModule`), Qt Quick, Qt DBus, KIO, KOpenWithDialog, KMessageBox, KShell, desktop-file APIs.
- **Integration role:** Orchestrates backend models with UI behavior and user workflows.
- **Risks/study notes:**  
  - `loadScheme()` connects `applicationAdded` each call; repeated calls may accumulate connections/reimports.  
  - `writeScheme()` assumes merged model ordering aligns with global model rows.  
  - Conflict dialog path mutates multiple source models; correctness depends on stable index mapping through proxy.

## `sources/desktop/plasma-desktop/kcms/keys/kcm_keys.h`
- **Purpose:** Public KCM class API exported to QML/invokable actions.
- **Important symbols/config:** Q_PROPERTY exposure of `filteredModel`, `shortcutsModel`, `lastError`; invokables for schemes/apps/commands/shortcut assignment.
- **Dependencies:** `KQuickConfigModule`, Qt object model.
- **Integration role:** UI-to-C++ bridge surface.
- **Risks/study notes:** Broad invokable surface couples UI strongly to controller methods.

## `sources/desktop/plasma-desktop/kcms/keys/kcm_keys.json`
- **Purpose:** Plugin metadata for System Settings module discovery, naming, icon, keywords, docs path, category placement.
- **Important symbols/config:** `KPlugin` block, `X-DocPath`, extensive localized `Name/Description/Keywords`, parent category `keyboard`, weight `200`.
- **Dependencies:** KDE plugin metadata conventions.
- **Integration role:** Enables module listing/searchability and localization in System Settings.
- **Risks/study notes:** Very large keyword translation surface; maintenance drift risk when adding/removing search terms.

## `sources/desktop/plasma-desktop/kcms/keys/keysdata.cpp`
- **Purpose:** Computes “is defaults” state for KCM startup data by checking standard + global shortcuts.
- **Important symbols/config:** `KeysData : KCModuleData`, async DBus walk of all components, custom `loaded()` emission after async completion.
- **Dependencies:** `KStandardShortcut`, `KGlobalAccelInterface`, `KGlobalAccelComponentInterface`, Qt DBus watchers.
- **Integration role:** Supplies initial defaults status to KCM framework.
- **Risks/study notes:** `m_isDefault &= isNotDefault` appears logically inverted (likely should combine with negation); this can misreport default state.

## `sources/desktop/plasma-desktop/kcms/keys/keysdata.h`
- **Purpose:** Declares lightweight module-data helper.
- **Important symbols/config:** `m_isDefault` default `true`, `m_pendingComponentCalls`.
- **Dependencies:** `KCModuleData`.
- **Integration role:** Async readiness + default-state carrier.
- **Risks/study notes:** Correctness fully depends on constructor callback logic in `.cpp`.

## `sources/desktop/plasma-desktop/kcms/keys/shortcutsmodel.cpp`
- **Purpose:** Concatenates multiple tree models (same 2-level shape) into one proxy-like model.
- **Important symbols/config:** `mapFromSource/mapToSource`, `addSourceModel/removeSourceModel`, private slot forwarding for insert/remove/layout/reset/dataChanged, `m_rowCount` bookkeeping.
- **Dependencies:** Qt model internals, persistent index remapping during layout changes.
- **Integration role:** Merges global and standard shortcut sources into one unified tree for filtering/UI.
- **Risks/study notes:**  
  - Column insert/remove handlers can call begin* twice in edge conditions (parent valid + first model); rarely exercised but fragile.  
  - Assumes homogeneous role schema across all source models (takes first model’s role names/headers/columns).

## `sources/desktop/plasma-desktop/kcms/keys/shortcutsmodel.h`
- **Purpose:** Public API for concatenating source models and mapping indexes.
- **Important symbols/config:** `Q_SCRIPTABLE addSourceModel/removeSourceModel`, `Q_INVOKABLE mapToSource`, private slots via `Q_PRIVATE_SLOT`.
- **Dependencies:** Qt `QAbstractItemModel`, pimpl (`std::unique_ptr`).
- **Integration role:** Formal model-composition boundary used by KCM controller and QML.
- **Risks/study notes:** Undefined behavior if `mapFromSource` is called with an index from a non-registered model (documented).

## `sources/desktop/plasma-desktop/kcms/keys/standardshortcutsmodel.cpp`
- **Purpose:** Implements standard/common action shortcuts source from `KStandardShortcut`.
- **Important symbols/config:** `load()` builds six categories (`File/Edit/Navigation/View/Settings/Help`), sorted actions/components; `save()` persists changed actions; config import/export under `StandardShortcuts`.
- **Dependencies:** `KStandardShortcut`, `KConfigGroup`, i18n, sorting (`QCollator`).
- **Integration role:** Second source model merged with global shortcuts for full shortcut configuration coverage.
- **Risks/study notes:** Category mapping in `importConfig()` is string-based/manual switch; adding new categories requires coordinated updates.

## `sources/desktop/plasma-desktop/kcms/keys/standardshortcutsmodel.h`
- **Purpose:** Declares concrete `BaseModel` for standard shortcuts.
- **Important symbols/config:** overrides `load/save/exportToConfig/importConfig`.
- **Dependencies:** Base model + export macro.
- **Integration role:** Plug-in source for merged shortcut view.
- **Risks/study notes:** Minimal header; logic complexity is concentrated in `.cpp`.

