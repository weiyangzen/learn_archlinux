# Research: sources/desktop/plasma-workspace/applets/devicenotifier/devicenotifications.notifyrc

Source group: `group-012436-05b251a46929`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/CMakeLists.txt`
- **Purpose:** Build and install the `org.kde.plasma.devicenotifier` Plasma applet (QML + C++).
- **Important symbols/config:** `TRANSLATION_DOMAIN`, `plasma_add_applet(...)`, logging category `org.kde.applets.devicenotifier`, installed files `devicenotifications.notifyrc` and `openWithFileManager.desktop`.
- **Dependencies:** Qt (`DBus`, `Qml`), Plasma, KF6 (`Solid`, `I18n`, `Service`, `KIO*`, `Notifications`, etc.), KSysGuard `ProcessCore`.
- **Integration role:** Central wiring point for all implementation units and runtime resources.
- **Risks:** `add_definitions(...)` is directory-scoped and can leak defines to sibling targets if reused patterns spread.
- **Study notes:** Compare linked libraries to actual includes to identify removable deps and potential build-time tightening.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/Messages.sh`
- **Purpose:** Extract i18n strings from `*.qml` and `*.cpp` into POT.
- **Important symbols/config:** `$XGETTEXT`, output `plasma_applet_org.kde.plasma.devicenotifier.pot`.
- **Dependencies:** Standard KDE l10n extraction environment (`$XGETTEXT`, `$podir`).
- **Integration role:** Localization pipeline hook for translators.
- **Risks:** Backtick `find` usage is shell-fragile (whitespace paths), though typical KDE tree layout avoids this.
- **Study notes:** Confirm parity with modern KDE translation scripts if moving to newer extraction helpers.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/actioninterface.cpp`
- **Purpose:** Base execution path for device actions, including deferred mount-then-run behavior.
- **Important symbols/config:** `MacroExpander` (`%f/%d/%i/%j`), `ActionInterface::triggered()`, `storageSetupDone()`, `delayedExecute()`, `X-KDE-SkipMount`.
- **Dependencies:** Solid (`StorageAccess`, `Block`), KService/KDesktopFile, KIO `CommandLauncherJob`, `KApplicationTrader`, `KNotificationJobUiDelegate`.
- **Integration role:** Shared action backend used by concrete action classes (`DefaultAction`, mount/unmount/open/check).
- **Risks:** Async state coupling to `StateInfo::stateChanged` can race with unrelated state changes; service/action resolution assumes exactly one action in desktop file.
- **Study notes:** Trace concrete subclasses to see where `predicate()` is overridden vs fully custom `triggered()`.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/actioninterface.h`
- **Purpose:** Abstract interface for device actions exposed to action list/model logic.
- **Important symbols/config:** Virtual API (`name/icon/text/isValid/predicate/triggered`), signals for icon/text/validity changes.
- **Dependencies:** `StorageInfo`, `StateInfo`, `KServiceAction`.
- **Integration role:** Contract between action producers and `ActionsInfo` model/UI.
- **Risks:** Default `isValid()` returns false; subclasses that forget override silently disappear.
- **Study notes:** Verify all action subclasses emit `isValidChanged` consistently when state changes.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/actionsinfo.cpp`
- **Purpose:** Builds and maintains per-device action list model plus default/unmount action state.
- **Important symbols/config:** `updateActionsForPredicates`, `addActions`, `blockActions`, predicate-driven `DefaultAction` creation, `m_notValidActions`.
- **Dependencies:** Solid `Predicate`, `PredicatesMonitor`, concrete action classes, Qt model reset/insert/remove flow.
- **Integration role:** Bridges dynamic `.desktop` action predicates and QML-consumable action list.
- **Risks:** `onActionIconChanged/onActionTextChanged` emit `dataChanged` for all rows without checking action name; possible over-updates. Mixed index bookkeeping in `m_notValidActions` can drift after inserts/removes.
- **Study notes:** Inspect behavior when predicates change rapidly (dir watch churn) to ensure model reset correctness.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/actionsinfo.h`
- **Purpose:** QAbstractListModel declaration for action entries and default action properties.
- **Important symbols/config:** Roles `Name/Icon/Text`, QML-exposed `actionTriggered`, default action Q_PROPERTYs, `unmountActionIsValidChanged`.
- **Dependencies:** `ActionInterface`, `StorageInfo`, `StateInfo`, `PredicatesMonitor`.
- **Integration role:** Surface area used from QML and from device filter/controller for unmount-all behavior.
- **Risks:** Raw pointers for `m_defaultAction/m_unmountAction` rely on QObject ownership patterns; safe in-context but worth tracking.
- **Study notes:** Map role names to QML usage in `qml/*` to verify UI assumptions.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/devicecontrol.cpp`
- **Purpose:** Core singleton device model: discovers devices, tracks lifecycle, exposes rich roles to UI.
- **Important symbols/config:** `DeviceControl::instance`, roles in `data()`, delayed remove (`REMOVE_INTERVAL=5s`), parent-child removable tracking, `deviceAboutToBeRemoved`.
- **Dependencies:** Solid `DeviceNotifier`, `StorageInfo/StateInfo/SpaceInfo/MessageInfo/ActionsInfo`, `KFormat`, `QTimer`.
- **Integration role:** Primary source model behind filtering/proxy (`DeviceFilterControl`) and applet UI.
- **Risks:** Complex remove timing/state transitions can cause stale references if assumptions break; repeated linear scans may scale poorly with many devices (likely acceptable in practice).
- **Study notes:** Validate edge cases around rapid remove/add (formatting) and parent removal paths (`m_parentDevices`, `m_removeTimers`).

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/devicecontrol.h`
- **Purpose:** Public model API and internal device/timer bookkeeping structures.
- **Important symbols/config:** `DeviceModels` enum roles, `DeviceInfo` aggregate, `RemoveTimerData`.
- **Dependencies:** Model component classes (`ActionsInfo`, `MessageInfo`, `SpaceInfo`, `StateInfo`, `StorageInfo`).
- **Integration role:** Defines the role contract consumed by proxy model and QML delegates.
- **Risks:** Role expansion must stay synchronized with `roleNames()` and QML bindings.
- **Study notes:** Cross-check role semantics with all consumers before changing enum order or names.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/devicefiltercontrol.cpp`
- **Purpose:** Proxy model for filtering/sorting devices and tracking UI-level aggregate state.
- **Important symbols/config:** `filterType` (`All/Removable/Unremovable`), bindable last-added fields, `unmountAllRemovables()`, DBus dismissal call.
- **Dependencies:** `DeviceControl`, `SpaceUpdateMonitor`, Qt bindable properties, DBus.
- **Integration role:** UI-facing model that drives popup state, counts, and filtered list behavior.
- **Risks:** `m_usageCount` adjustments delegated to visibility toggles upstream; repeated connects to `ActionsInfo` rely on QObject cleanup to avoid dangling callbacks.
- **Study notes:** Review sort logic (`lessThan`) and timestamp origin for UX consistency.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/devicefiltercontrol.h`
- **Purpose:** Proxy-model interface and QML property surface for applet presentation logic.
- **Important symbols/config:** Q_PROPERTY bindables (`deviceCount`, `unmountableCount`, `last*`), invokables (`unmountAllRemovables`, notification dismiss).
- **Dependencies:** Qt bindable property system (`Q_OBJECT_BINDABLE_PROPERTY`), proxy model base.
- **Integration role:** Main object QML binds to for visible list and popup metadata.
- **Risks:** Private getters/setters imply QML access only through properties; behavior depends on correct bindable updates in slots.
- **Study notes:** Ensure property defaults and change notifications match first-load UX expectations.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/devicenotifications.notifyrc`
- **Purpose:** Notification metadata/config for applet events (notably safe-removal status).
- **Important symbols/config:** `[Global]` app name/icon, `[Event/safelyRemovable]`, `Sound=dialog-information`.
- **Dependencies:** KDE notification system (`KNotification` event id mapping).
- **Integration role:** Provides localized names and event registration used by runtime notifications.
- **Risks:** Event id mismatch with code would silently degrade notification UX.
- **Study notes:** Confirm `MessageInfo` event key (`safelyRemovable`) matches this file exactly.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/main.xml`
- **Purpose:** KConfigXT schema for applet settings.
- **Important symbols/config:** `General` entries: `removableDevices`, `nonRemovableDevices`, `allDevices`, `popupOnNewDevice`.
- **Dependencies:** KDE config generation/runtime.
- **Integration role:** Defines persisted preference flags likely mapped to proxy filter/popup behavior.
- **Risks:** “only one should be set” is policy in labels, not enforced by schema.
- **Study notes:** Find where these flags are enforced in QML/C++ to verify mutual exclusivity logic.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/messageinfo.cpp`
- **Purpose:** Converts device operation results into user-facing status/error messages and notifications.
- **Important symbols/config:** `onStateChanged()`, deferred `DeviceBusy` handling via `queryBlockingApps(lsof)`, `KNotification::event("safelyRemovable", ...)`.
- **Dependencies:** `StateInfo`, `StorageInfo`, Solid error/state enums, `QProcess`, KSysGuard process lookup.
- **Integration role:** Message backend for `DeviceControl::Message` role and safe-remove user notification.
- **Risks:** External `lsof` dependency and async process completion timing; capture/connection lifecycle handled carefully but still sensitive code.
- **Study notes:** Check fallback behavior when `lsof` missing or permission-limited and localization quality of pluralized app list strings.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/messageinfo.h`
- **Purpose:** Interface for per-device message tracking and blocking-app lookup signals.
- **Important symbols/config:** `messageChanged(udi)`, `blockingAppsReady(apps)`, private slots for state and query flow.
- **Dependencies:** `StateInfo`, `StorageInfo`, Solid namespace types.
- **Integration role:** Decouples message generation from model rendering.
- **Risks:** `notify` is private slot but used internally as setter; signal ordering matters for UI updates.
- **Study notes:** Track where `clearPreviousMessage()` is intended to be called (currently private and not visible in provided files).

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/metadata.json`
- **Purpose:** Plasma applet plugin metadata, localization, identity, and capability declarations.
- **Important symbols/config:** Plugin id context (`KPackageStructure`, `KPlugin`), `X-Plasma-API-Minimum-Version: 6.0`, provides `org.kde.plasma.removabledevices`.
- **Dependencies:** Plasma package/plugin loader.
- **Integration role:** Discovery/install/runtime manifest for the widget in Plasma shell.
- **Risks:** Metadata drift (name/category/provides) can affect discoverability and compatibility.
- **Study notes:** Cross-check `Website`, bug component, and API minimum when upgrading Plasma target versions.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/openWithFileManager.desktop`
- **Purpose:** Solid action definition for opening matched devices in a file manager.
- **Important symbols/config:** `X-KDE-Solid-Predicate`, action id `open`, `Exec=kde-open "%f"`.
- **Dependencies:** Solid action loading, default file manager resolution in action execution path.
- **Integration role:** One of predicate-discovered default actions consumed by `ActionsInfo`/`ActionInterface`.
- **Risks:** Predicate breadth may include unexpected devices; command depends on `kde-open` availability/behavior.
- **Study notes:** Validate action is intentionally unblocked in `ActionsInfo::blockActions()`.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/predicatesmonitor_p.cpp`
- **Purpose:** Watches `solid/actions` dirs and rebuilds desktop-file predicate map on changes.
- **Important symbols/config:** Singleton `instance()`, `KDirWatch` hooks (`created/deleted/dirty`), `m_predicates` keyed by desktop filename.
- **Dependencies:** `QStandardPaths`, `KDesktopFile`, `Solid::Predicate::fromString`.
- **Integration role:** Dynamic action availability source for `ActionsInfo`.
- **Risks:** Filename key collisions across multiple data dirs may override entries; reload is full rebuild each change.
- **Study notes:** Understand precedence intent from `files.prepend(...)` order if user/system dirs both provide same file names.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/predicatesmonitor_p.h`
- **Purpose:** Private monitor interface for predicate map and change signaling.
- **Important symbols/config:** `predicatesChanged(const QHash<QString, Solid::Predicate>&)`.
- **Dependencies:** Solid predicate type, `KDirWatch`.
- **Integration role:** Internal observer-style service.
- **Risks:** Shared singleton lifetime assumptions; consumers must tolerate full-map refresh semantics.
- **Study notes:** Confirm thread affinity expectations (appears main-thread QObject usage).

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/spaceinfo.cpp`
- **Purpose:** Tracks free/total space for mounted devices and emits updates.
- **Important symbols/config:** `updateSize()`, KIO `fileSystemFreeSpace`, 2-stage device handling via `Solid::GenericInterface::propertyChanged`.
- **Dependencies:** `StateInfo`, `StorageInfo`, `SpaceUpdateMonitor`, KIO job API.
- **Integration role:** Supplies size roles (`Size`, `FreeSpace`, text variants) in `DeviceControl`.
- **Risks:** Frequent updates if visibility toggling is noisy; 2-stage handling relies on vendor/property behavior.
- **Study notes:** Verify whether additional throttling is needed beyond global minute timer for large device counts.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/spaceinfo.h`
- **Purpose:** Interface for space monitoring state and update signal.
- **Important symbols/config:** optional sizes (`std::optional<double>`), `sizeChanged(udi)`.
- **Dependencies:** KIO job types, `StateInfo`, `StorageInfo`.
- **Integration role:** Per-device storage metrics component.
- **Risks:** Optional-to-UI conversion policy lives in caller; must remain consistent to avoid ambiguous zeros.
- **Study notes:** Check precision/units expectations in UI formatting (`KFormat` in model).

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/spaceupdatemonitor_p.cpp`
- **Purpose:** Global timer service that emits periodic `updateSpace`.
- **Important symbols/config:** `UPDATE_INTERVAL = 1min`, visibility refcount `m_usageCount`, timer singleShot toggling.
- **Dependencies:** `QTimer`.
- **Integration role:** Coordinates periodic refreshes only when relevant UI is visible.
- **Risks:** `m_usageCount` can go negative if visibility transitions are unbalanced; no guard/assert.
- **Study notes:** Confirm all `setIsVisible` call sites are paired and idempotent.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/spaceupdatemonitor_p.h`
- **Purpose:** Private singleton declaration for periodic space updates.
- **Important symbols/config:** `setIsVisible(bool)`, signal `updateSpace()`.
- **Dependencies:** Qt object model.
- **Integration role:** Shared scheduler consumed by `SpaceInfo` and driven by `DeviceFilterControl`.
- **Risks:** Broad singleton lifecycle; misuse could keep timer active unexpectedly.
- **Study notes:** Consider documenting refcount semantics near API to prevent caller misuse.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/stateinfo.cpp`
- **Purpose:** Tracks and transitions per-device operational state (mount/unmount/check/repair/not present).
- **Important symbols/config:** State machine slots (`setMountingState`, `setIdleState`, etc.), `isSafelyRemovable()`, `operationResult/info`.
- **Dependencies:** Solid interfaces/signals (`StorageAccess`, `OpticalDrive`, `StorageDrive`), helper `getAncestorAs`.
- **Integration role:** Canonical runtime state consumed by actions, messages, and device model roles.
- **Risks:** `m_deviceTimeStamp` initialized but not updated in shown code, which may weaken “recent first” sorting assumptions.
- **Study notes:** Audit all state transitions for impossible-but-received signal sequences from Solid backends.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/stateinfo.h`
- **Purpose:** State machine API and enum exposure to QML.
- **Important symbols/config:** `State` enum (`NotPresent` .. `RepairDone`), getters for busy/mounted/check/repair/result/info.
- **Dependencies:** Solid types, Qt datetime.
- **Integration role:** Shared status contract between backend components and UI layers.
- **Risks:** Enum semantics are richer than the old comment wording (“Working/Successful/Unsuccessful”), so docs may be stale.
- **Study notes:** Keep comment synchronized with actual enum/state transitions to reduce maintenance confusion.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/storageinfo.cpp`
- **Purpose:** Classifies and snapshots Solid devices relevant to the applet (type/removable/encrypted/remote/icon/description).
- **Important symbols/config:** static `m_types`, encrypted predicate, `predicate()`, heuristics for volumes/drives/cameras/media players/loop devices.
- **Dependencies:** Solid device interfaces, helper `getAncestorAs`.
- **Integration role:** Entry filter and metadata source used by all per-device subsystems.
- **Risks:** Policy-heavy filtering can hide devices unexpectedly; loop-device special case may have edge behaviors.
- **Study notes:** Reconcile “in our interest” rules with product expectations, especially for non-hotpluggable but user-relevant media.

## FILE: `sources/desktop/plasma-workspace/applets/devicenotifier/storageinfo.h`
- **Purpose:** Storage/device metadata interface plus ancestor helper template.
- **Important symbols/config:** getters for validity/encryption/removability/remote/type/icon/description/device; `getAncestorAs` utility.
- **Dependencies:** Solid core types and predicates.
- **Integration role:** Foundation object passed to `StateInfo`, `SpaceInfo`, `MessageInfo`, and actions.
- **Risks:** `getAncestorAs` returns raw interface pointers tied to Solid object lifetimes; callers must avoid stale use.
- **Study notes:** Template helper is marked TODO for libsolid2; future upstream replacement could simplify ownership/lifetime guarantees.

