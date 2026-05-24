# Research: sources/desktop/plasma-desktop/kcms/solid_actions/solid-action-template.desktop

Source group: `group-011912-d3d4a89aa3be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ActionEditor.cpp`
- **Purpose:** Implements the action-edit dialog logic (load selected `ActionItem`, edit predicate tree + metadata, validate, persist on OK).
- **Important symbols/config:** `setActionToEdit`, `setPredicate`, `updateParameter`, `saveParameter`, overridden `accept`; uses `Solid::Predicate` parse/serialize and `SolidActionData` lookup tables.
- **Dependencies:** Qt Widgets/model-view, `KMessageBox`, `KIconLoader`, local `PredicateItem/PredicateModel/ActionItem/SolidActionData`.
- **Integration role:** UI controller between form widgets and underlying `ActionItem`; updates `PredicateModel` and writes back to desktop-file-backed item.
- **Risks:** Assumes `TvPredicateTree` current index is always valid before dereferencing `internalPointer`; `switch` fallthrough in `manageControlStatus` is intentional but implicit; no explicit null-check for `activeItem`.
- **Study notes:** Predicate tree root is a hidden synthetic node (`topItem`) with actual predicate as first child (`rootItem`).

### `ActionEditor.h`
- **Purpose:** Declares `QDialog` subclass for editing one action.
- **Important symbols/config:** `accept()` override; slots `updatePropertyList/manageControlStatus/updateParameter/saveParameter/setPredicate`; state pointers `activeItem/topItem/rootItem/rootModel`.
- **Dependencies:** `ActionItem`, predicate model/item classes, generated `ui_ActionEditor.h`, `SolidActionData`.
- **Integration role:** Public entrypoint is `setActionToEdit(ActionItem*)` used by `SolidActions`.
- **Risks:** Raw pointers require correct ownership discipline (handled in `.cpp`, but not obvious from header alone).
- **Study notes:** Centralizes predicate editing as a modal-ish subdialog component.

### `ActionEditor.ui`
- **Purpose:** Defines the editor form for icon/name/command and predicate tree/parameter editor.
- **Important symbols/config:** Widgets: `IbActionIcon`, `LeActionFriendlyName`, `LeActionCommand` (`KUrlRequester`), `TvPredicateTree`, parameter comboboxes and save/reset buttons, `buttonBox`.
- **Dependencies:** KDE custom widgets (`KIconButton`, `KUrlRequester`), Qt Designer-generated UI wiring.
- **Integration role:** Backing UI for `ActionEditor`; control names directly referenced in code.
- **Risks:** Root widget is `QWidget` though runtime class is `QDialog`; usually works via `setupUi(this)` but worth noting.
- **Study notes:** Command tooltip documents `%f/%d/%i` token expansion semantics.

### `ActionItem.cpp`
- **Purpose:** Represents one desktop action entry, abstracts reading/writing action and predicate fields.
- **Important symbols/config:** ctor builds read/write `KDesktopFile` handles and group index map; `icon/exec/name/predicate` accessors; mutators write to local override; `configItemIndex` read-vs-write selection logic.
- **Dependencies:** `KDesktopFile`, `KConfigGroup`, `Solid::Predicate`, `SolidActionData`.
- **Integration role:** Core data object used by table model and editor; bridges UI edits to `.desktop` storage.
- **Risks:** `actionGroupIndices` reuses same keys for master/write groups and relies on insertion order; `isUserSupplied()` affects write target selection and could route writes unexpectedly if metadata is missing.
- **Study notes:** Read path resolves key by first group containing key; write path chooses user file for custom actions, otherwise local override layer.

### `ActionItem.h`
- **Purpose:** Declares action data wrapper and config-group selection helpers.
- **Important symbols/config:** enums `DesktopAction`, `GroupType`; public fields `desktopMasterPath/desktopWritePath/actionName`; `Q_DECLARE_METATYPE(ActionItem*)`.
- **Dependencies:** Qt containers/object model, `Solid::Predicate`, KDE desktop-file classes forward-declared.
- **Integration role:** Passed through model `Qt::UserRole` and consumed by editor/controller.
- **Risks:** Public mutable path fields can be modified externally.
- **Study notes:** API intentionally mirrors user-visible editable fields.

### `ActionModel.cpp`
- **Purpose:** Table model listing all available Solid device actions.
- **Important symbols/config:** `buildActionList()` scans `GenericDataLocation/solid/actions/*.desktop`, reads `KServiceAction`s, wraps each in `ActionItem`, sorts locale-aware by name.
- **Dependencies:** `QAbstractTableModel`, `QStandardPaths`, `QDirIterator`, `KService`, `QIcon`.
- **Integration role:** Data source for `SolidActions` tree/table view.
- **Risks:** No guard if `KService::serviceByStorageId` returns null before `actions()` call; potential duplicate actions if multiple directories overlap.
- **Study notes:** Column 0 = action name + icon; column 1 = predicate-involved device types.

### `ActionModel.h`
- **Purpose:** Declares action list model interface.
- **Important symbols/config:** overrides `data/rowCount/columnCount`; exposes `buildActionList()` and `actionList()`.
- **Dependencies:** Qt model base class.
- **Integration role:** Consumed by `SolidActions` UI.
- **Risks:** Returns raw `ActionItem*` list; caller must not outlive model.
- **Study notes:** Simple PIMPL (`Private`) keeps storage hidden.

### `AddAction.ui`
- **Purpose:** Minimal dialog to capture new action display name.
- **Important symbols/config:** `LeActionName` + OK/Cancel `buttonBox`.
- **Dependencies:** Qt Widgets Designer.
- **Integration role:** Used by `SolidActions::slotShowAddDialog/addAction`.
- **Risks:** No inline validation beyond non-empty text (done in controller).
- **Study notes:** Small standalone form embedded into a `QDialog` created in code.

### `CMakeLists.txt`
- **Purpose:** Build/install definition for KCM module and helper generator executable.
- **Important symbols/config:** `kcm_solid_actions_srcs`, `solid_action_desktop_gen_srcs`, `ki18n_wrap_ui`, module target + desktop file generation, install destinations.
- **Dependencies:** KF6 libs (`Solid`, `KIO`, `I18n`, `KCMUtils`, icon libs), subdir `device-actions`.
- **Integration role:** Produces System Settings plugin + `solid-action-desktop-gen` tool + template install.
- **Risks:** Shared source (`SolidActionData.cpp`) compiled into two targets; behavior must stay CLI-safe and GUI-safe.
- **Study notes:** Translation domain set globally via `add_definitions`.

### `DesktopFileGenerator.cpp`
- **Purpose:** CLI tool generating/updating per-device-type desktop files for translated action/property names.
- **Important symbols/config:** iterates `SolidActionData::interfaceTypeList`, writes desktop keys (`Type`, `X-KDE-ServiceTypes`, `Actions`, per-action `Name`).
- **Dependencies:** Qt Core CLI, KDE i18n/about data, `KDesktopFile`, `SolidActionData`.
- **Integration role:** Content-generation utility supporting localized Solid action metadata.
- **Risks:** Writes into generic data location; assumes writable/appropriate path and existing file structure.
- **Study notes:** Only sets some keys if missing (`X-KDE-Solid-Actions-Type`, action `Name`) to preserve prior values.

### `Messages.sh`
- **Purpose:** Translation extraction script.
- **Important symbols/config:** `EXTRACTRC` on `.ui`, `XGETTEXT` on `.cpp`, outputs `kcm_solid_actions.pot`.
- **Dependencies:** KDE l10n tooling in build environment.
- **Integration role:** i18n maintenance workflow.
- **Risks:** Shell script assumes tool env vars are set externally.
- **Study notes:** Temporary `rc.cpp` is removed after extraction.

### `PredicateItem.cpp`
- **Purpose:** Tree node wrapper around `Solid::Predicate`, with conversion and human-readable descriptions.
- **Important symbols/config:** ctor recursively materializes conjunction/disjunction children; `predicate()` reconstructs `Solid::Predicate`; `prettyName()` localized text; `updateChildrenStatus()` adds/removes two children based on type.
- **Dependencies:** `Solid::Predicate`, `SolidActionData`, i18n, Qt containers.
- **Integration role:** Backing node type for predicate tree model/editor.
- **Risks:** `predicate()` assumes binary operators have exactly 2 children (`at(0)/at(1)`); invalid child counts would crash.
- **Study notes:** Uses a hardcoded template predicate `"IS StorageVolume"` when auto-creating children.

### `PredicateItem.h`
- **Purpose:** Declares predicate-tree node API and mutable predicate fields.
- **Important symbols/config:** public fields `itemType/ifaceType/property/value/compOperator`; utility mutators by int index; `Q_DECLARE_METATYPE(PredicateItem*)`.
- **Dependencies:** `Solid::Predicate`, Qt forward declarations.
- **Integration role:** Used by `PredicateModel` and `ActionEditor`.
- **Risks:** Public mutable members bypass validation.
- **Study notes:** Data-oriented design simplifies model/editor coupling.

### `PredicateModel.cpp`
- **Purpose:** `QAbstractItemModel` implementation for displaying/editing predicate tree structure.
- **Important symbols/config:** standard tree methods (`index/parent/rowCount/data/flags`); `setRootPredicate`; `childrenChanging` to emit insert/remove rows when node type changes.
- **Dependencies:** Qt model API, `PredicateItem`.
- **Integration role:** Model plugged into `ActionEditor` `QTreeView`.
- **Risks:** `parent()` assumes `index.internalPointer()` and parent chain are valid; malformed tree could crash.
- **Study notes:** Structural change handling is minimal and tuned for binary predicate nodes.

### `PredicateModel.h`
- **Purpose:** Declares predicate tree model interface and mutation helpers.
- **Important symbols/config:** `itemUpdated`, `childrenChanging`, `setRootPredicate`.
- **Dependencies:** Qt model API, `Solid::Predicate` enum for old/new type checks.
- **Integration role:** Exposes controlled update operations used by editor save flow.
- **Risks:** Caller must sequence `itemUpdated` and `childrenChanging` correctly for view consistency.
- **Study notes:** Keeps root access protected (`rootItem()`).

### `SolidActionData.cpp`
- **Purpose:** Singleton catalog of Solid device interface types and property name mappings (internal and user-facing).
- **Important symbols/config:** constructor introspects Solid interface metaobjects; optional file overlay from `/solid/devices/*.desktop`; mapping APIs (`interfaceList`, `propertyList`, conversions/positions).
- **Dependencies:** Qt metaobject/reflection, regex/string utils, KDE desktop-file/path utils, Solid interfaces.
- **Integration role:** Shared lookup service for editor labels, predicate formatting, generator tool.
- **Risks:** Uses `QMap::values()/keys()` ordering semantics; index-based mapping must stay consistent with that order; singleton lifetime is global/leaky by design.
- **Study notes:** `generateUserString` splits camel case for fallback labels; `fillInterfaceList` is explicit allowlist.

### `SolidActionData.h`
- **Purpose:** Declares lookup singleton for interfaces/properties.
- **Important symbols/config:** bi-directional methods (`nameFromInterface`, `interfaceFromName`, `propertyName`, `propertyInternal`, positions).
- **Dependencies:** Qt maps/strings, `Solid::DeviceInterface`.
- **Integration role:** Central metadata provider across GUI and CLI components.
- **Risks:** Non-const API signatures (by-value `QString`) and mutable singleton can complicate thread-safety assumptions.
- **Study notes:** Construction hidden; only `instance()` exposed.

### `SolidActions.cpp`
- **Purpose:** Main KCM controller for listing, adding, editing, deleting/reverting device actions.
- **Important symbols/config:** plugin registration macro; setup of `ActionModel`, add/edit dialogs, selection wiring; handlers `addAction/editAction/deleteAction/fillActionsList/toggleEditDelete`.
- **Dependencies:** KCModule/plugin infra, KDE UI helpers, KIO filename encoding, sycoca rebuild dialog, local models/editors.
- **Integration role:** User-facing entrypoint in System Settings (“Device Actions”).
- **Risks:** `selectedAction()` called in delete/edit paths assumes valid current index; delete behavior bifurcates between custom vs override and may surprise users (discard vs remove semantics).
- **Study notes:** After edits, rebuilds KSycoca to reflect service/action changes.

### `SolidActions.h`
- **Purpose:** Declares KCM class and its slots/state.
- **Important symbols/config:** override lifecycle (`load/save/defaults`), UI action slots, members for main/add/edit UIs.
- **Dependencies:** `KCModule`, local UI/model/editor headers.
- **Integration role:** Glue between generated UI and action data flow.
- **Risks:** `save/defaults` are no-ops; persistence is immediate via action operations rather than standard KCM apply flow.
- **Study notes:** `setButtons(KCModule::Help)` confirms nonstandard KCM button model.

### `SolidActions.ui`
- **Purpose:** Defines main KCM layout: action list + Add/Remove/Edit buttons.
- **Important symbols/config:** `TvActions`, `PbAddAction`, `PbDeleteAction`, `PbEditAction`.
- **Dependencies:** Qt Designer widgets.
- **Integration role:** Backing form for `SolidActions`.
- **Risks:** UI itself does not encode state constraints; controller must keep button enablement correct.
- **Study notes:** TreeView is used even though data is table-like (2 columns).

### `kcm_solid_actions.json`
- **Purpose:** Plugin metadata and localization payload for the KCM.
- **Important symbols/config:** `KPlugin` name/description/icon/bug URL; extensive translated strings; keywords; parent category `removable-storage`; doc path.
- **Dependencies:** KDE plugin metadata loader.
- **Integration role:** Controls discoverability, categorization, and translated presentation in System Settings.
- **Risks:** Large translation surface; keyword drift can affect settings search quality.
- **Study notes:** Metadata is purely declarative; no runtime logic here.

### `solid-action-template.desktop`
- **Purpose:** Template used when creating new custom actions.
- **Important symbols/config:** `[Desktop Entry]` with `X-KDE-Action-Custom=true`, default predicate `[ IS StorageVolume AND StorageVolume.ignored == false ]`, one `open` action group with empty `Exec`.
- **Dependencies:** Consumed by `SolidActions::addAction()`.
- **Integration role:** Seed file copied into user writable `solid/actions` path before user edits.
- **Risks:** Empty `Exec` and placeholder icon require immediate editing; invalid template predicate would block editor acceptance.
- **Study notes:** Custom flag drives later delete/write behavior in `ActionItem` and UI semantics.

