# Research: sources/desktop/plasma-workspace/kcms/users/src/org.freedesktop.DBus.Properties.xml

Source group: `group-012611-3b4b6c9c69ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/users/src/CMakeLists.txt`
- **Purpose:** Build definition for the Users KCM backend/QML plugin, including generated DBus bindings and logging category setup.
- **Important symbols/config:** `qt_add_dbus_interface(...)` generates C++ wrappers from AccountsService/fprint/DBus Properties XML; `kcmutils_add_qml_kcm(kcm_users)` defines the module target; `NO_NAMESPACE TRUE` avoids namespace wrapping in generated classes.
- **Dependencies:** Qt Quick/QuickWidgets/Concurrent/DBus, KF6 CoreAddons/I18n/KCMUtilsQuick/KWallet, `PW::KWorkspace`, and `crypt`.
- **Integration role:** Central wiring point that ties handwritten sources (`kcm`, `user`, `usermodel`, `fprint*`, `maskmousearea`) with generated DBus interfaces.
- **Risks:** Tight coupling to XML interface compatibility; adding/removing DBus methods/properties can break compile/runtime expectations if wrappers and code drift.
- **Study notes:** Track generated files (`accounts_interface`, `user_interface`, `fprint_*_interface`, `properties_interface`) first when tracing cross-module calls.

### `sources/desktop/plasma-workspace/kcms/users/src/fingerprintmodel.cpp`
- **Purpose:** UI-facing fingerprint workflow controller (device discovery, enrollment lifecycle, deletion, status/feedback mapping).
- **Important symbols/config:** `FingerprintModel`, `DialogState`, `claimDevice()`, `startEnrolling()`, `stopEnrolling()`, handlers for `enroll*` signals from `FprintDevice`.
- **Dependencies:** `NetReactivatedFprintManagerInterface` for default device lookup; `FprintDevice` for per-device operations; i18n strings for user-facing errors/feedback.
- **Integration role:** Exposed to QML via `KCMUser::fingerprintModel`; mediates DBus events into QML properties/signals (`enrollProgress`, `scanSuccess`, `scanFailure`).
- **Risks:** Many blocking `waitForFinished()` calls on UI path; repeated `enrolledFingerprintsRaw()` calls inside list builders cause redundant DBus traffic; not all fprint statuses are handled (for example duplicate enrollment).
- **Study notes:** State transitions are split across methods and signal handlers; verify `DialogState` + `m_currentlyEnrolling` consistency when debugging UI stuck states.

### `sources/desktop/plasma-workspace/kcms/users/src/fingerprintmodel.h`
- **Purpose:** Declares QML-facing fingerprint model and a `Finger` value type.
- **Important symbols/config:** Q_PROPERTY surface (`currentError`, `enrollFeedback`, `enrolledFingerprints`, `dialogState`, etc.); `FINGERS` constant mapping internal names to localized labels.
- **Dependencies:** `FprintDevice` API and generated `fprint_manager_interface`.
- **Integration role:** Defines the contract consumed by QML fingerprint pages and buttons.
- **Risks:** `deviceFound` notifies via `devicesFoundChanged`, but emission points are limited; UI may miss updates in edge cases.
- **Study notes:** `m_username` uses empty string as “current user” convention aligned with fprintd docs.

### `sources/desktop/plasma-workspace/kcms/users/src/fprintdevice.cpp`
- **Purpose:** Thin DBus wrapper around one fprint device object path.
- **Important symbols/config:** `claim/release`, `EnrollStart/EnrollStop`, `DeleteEnrolledFinger`, property reads via `OrgFreedesktopDBusPropertiesInterface::Get`, `enrollStatus(...)` signal translation.
- **Dependencies:** Generated `NetReactivatedFprintDeviceInterface` and generic DBus Properties interface.
- **Integration role:** Low-level adapter used exclusively by `FingerprintModel`.
- **Risks:** Blocking DBus calls; error returns in `fingerPresent()/fingerNeeded()` use `return ""` in bool functions (works as false but unclear/bug-prone); partial mapping of status strings.
- **Study notes:** `num-enroll-stages` validity depends on claimed state per DBus spec.

### `sources/desktop/plasma-workspace/kcms/users/src/fprintdevice.h`
- **Purpose:** Declares device-level fingerprint operations and Qt signals.
- **Important symbols/config:** `ScanType` enum (`Press`, `Swipe`), enrollment lifecycle methods, translated signals (`enrollCompleted`, `enrollRetryStage`, etc.).
- **Dependencies:** Generated DBus interface headers.
- **Integration role:** Stable boundary between DBus transport and higher-level fingerprint UX model.
- **Risks:** Members like `m_username`/`m_devicePath` are stored but largely unused in current logic, indicating possible dead state.
- **Study notes:** Slot `enrollStatus` is the canonical point for mapping DBus status tokens to app semantics.

### `sources/desktop/plasma-workspace/kcms/users/src/kcm.cpp`
- **Purpose:** Main KCM module implementation and plugin entrypoint.
- **Important symbols/config:** `K_PLUGIN_CLASS_WITH_JSON`, `OrgFreedesktopAccountsInterface`, `UserModel`, `FingerprintModel`, QML type registrations, avatar discovery, helper utilities (`initializeString`, `recolorSVG`, temp image helper).
- **Dependencies:** KDE KCM framework, AccountsService DBus, Qt Quick/QML utilities, filesystem paths.
- **Integration role:** Owns model objects exposed to QML and user management actions (create/delete).
- **Risks:** `createUser()` sets password through a transient `User` object without explicit error propagation; `recolorSVG()` only replaces exact `fill:#000000`, so many SVGs will not recolor fully.
- **Study notes:** `save()`/`load()` emit custom apply/reset signals rather than doing heavy persistence directly.

### `sources/desktop/plasma-workspace/kcms/users/src/kcm.h`
- **Purpose:** Public interface for the Users KCM module class.
- **Important symbols/config:** QML-exposed properties (`userModel`, `avatarFiles`, `fingerprintModel`) and scriptable methods for account operations and image utilities.
- **Dependencies:** `KQuickConfigModule`, `UserModel`, `FingerprintModel`.
- **Integration role:** Defines what QML can call/read from backend.
- **Risks:** Scriptable API includes privileged actions; callers must rely on DBus/polkit enforcement and proper UI gating.
- **Study notes:** `save()` and `load()` are overridden slots used by KCM lifecycle.

### `sources/desktop/plasma-workspace/kcms/users/src/kcm_users.json`
- **Purpose:** Plugin metadata and localization manifest for System Settings integration.
- **Important symbols/config:** `KPlugin` block (`Name`, `Description`, `Icon`, `FormFactors`, bug URL), search keywords, parent category, weight.
- **Dependencies:** KDE plugin discovery and translation infrastructure.
- **Integration role:** Controls discoverability, categorization, and search indexing in System Settings.
- **Risks:** Large translated keyword lists are maintenance-heavy and prone to drift/typos.
- **Study notes:** `X-KDE-Weight` affects ordering among sibling KCMs.

### `sources/desktop/plasma-workspace/kcms/users/src/maskmousearea.cpp`
- **Purpose:** Custom `QQuickItem` for mask-based hit testing and tap/hover signaling.
- **Important symbols/config:** `updateMask()` grabs parent rendering to image; `contains()` checks corresponding pixel; `tapped` and `hoveredChanged` signals.
- **Dependencies:** Qt Quick item grabbing (`QQuickItemGrabResult`), image pixel inspection.
- **Integration role:** Enables non-rectangular interactive regions in the Users UI (likely avatar interactions).
- **Risks:** Mask may become stale when parent visual content changes without geometry change; repeated `grabToImage()` can be expensive; `pixel != 0` is a coarse transparency test.
- **Study notes:** Uses `Qt::SingleShotConnection` explicitly to avoid connection buildup.

### `sources/desktop/plasma-workspace/kcms/users/src/maskmousearea.h`
- **Purpose:** Declaration for mask-based mouse area item.
- **Important symbols/config:** Overrides for geometry/mouse/hover/contains; `hovered` property; `tapped` signal.
- **Dependencies:** `QQuickItem` and Qt event system.
- **Integration role:** Reusable QML type registered by `KCMUser`.
- **Risks:** Behavior correctness depends on `updateMask()` trigger coverage.
- **Study notes:** Pimpl-style `Private` keeps image/event state out of header ABI.

### `sources/desktop/plasma-workspace/kcms/users/src/net.reactivated.Fprint.Device.xml`
- **Purpose:** DBus introspection/spec for fprint device operations, statuses, and properties.
- **Important symbols/config:** Methods for claim/release/enroll/verify/delete/list; status string vocab (`enroll-*`, `verify-*`); properties (`num-enroll-stages`, `scan-type`, `finger-present`, `finger-needed`); polkit policy semantics.
- **Dependencies:** fprintd service contract and PolicyKit authorizations.
- **Integration role:** Source of generated Qt DBus client stubs used by `FprintDevice`.
- **Risks:** Client code currently implements only a subset of documented statuses/errors; potential mismatch if interface expands. Also `&FINGER_ALREADY_ENROLLED;` appears referenced but not declared in this snippet.
- **Study notes:** Empty username convention is explicitly documented for “current calling user”.

### `sources/desktop/plasma-workspace/kcms/users/src/net.reactivated.Fprint.Manager.xml`
- **Purpose:** DBus introspection for fprint manager-level device discovery.
- **Important symbols/config:** `GetDevices`, `GetDefaultDevice`, `NoSuchDevice` error.
- **Dependencies:** fprintd manager service.
- **Integration role:** Used at `FingerprintModel` startup to pick a default reader.
- **Risks:** Default-device assumption can hide multi-device selection needs.
- **Study notes:** Empty array from `GetDevices` is valid; UI should gracefully represent no hardware.

### `sources/desktop/plasma-workspace/kcms/users/src/org.freedesktop.Accounts.User.xml`
- **Purpose:** AccountsService per-user DBus contract.
- **Important symbols/config:** Mutators (`SetUserName`, `SetRealName`, `SetEmail`, `SetPassword`, etc.), `Changed` signal, user property set (`Uid`, `AccountType`, `IconFile`, `AutomaticLogin`, etc.).
- **Dependencies:** org.freedesktop.Accounts daemon.
- **Integration role:** Generates `user_interface` consumed by `User` and `UserApplyJob`.
- **Risks:** Backend writes are split across multiple methods; no transaction primitive.
- **Study notes:** Most mutators are async-annotated, but caller often waits synchronously.

### `sources/desktop/plasma-workspace/kcms/users/src/org.freedesktop.Accounts.xml`
- **Purpose:** AccountsService daemon-level DBus contract.
- **Important symbols/config:** User enumeration/lookup/create/delete/caching methods and user add/delete signals.
- **Dependencies:** org.freedesktop.Accounts daemon.
- **Integration role:** Generates `accounts_interface` used by `KCMUser` and `UserModel`.
- **Risks:** `CreateUser` carries duplicated async annotation in XML (harmless but noisy).
- **Study notes:** `ListCachedUsers` is the model bootstrap source.

### `sources/desktop/plasma-workspace/kcms/users/src/org.freedesktop.DBus.Properties.xml`
- **Purpose:** Generic DBus Properties interface definition.
- **Important symbols/config:** `Get`, `GetAll`, `Set`, and `PropertiesChanged`; Qt type annotations for map marshalling.
- **Dependencies:** Standard DBus properties semantics.
- **Integration role:** Used by `FprintDevice` to read device properties not exposed as direct methods.
- **Risks:** Property names are raw strings; typos only fail at runtime.
- **Study notes:** Useful when extending fingerprint UI with additional runtime properties.

### `sources/desktop/plasma-workspace/kcms/users/src/user.cpp`
- **Purpose:** User-domain model plus apply job logic for persisting profile/account changes through AccountsService.
- **Important symbols/config:** `User::setPath/loadData/apply/setPassword`, `UserApplyJob::start`, password salting via `crypt`/`crypt_gensalt`, avatar crop/resize handling, KWallet password helpers.
- **Dependencies:** Generated `OrgFreedesktopAccountsUserInterface`, KDE config/wallet/display manager APIs, libc `crypt`, filesystem/temp files.
- **Integration role:** Core per-user state object surfaced in `UserModel` and consumed by QML editing flows.
- **Risks:** Heavy synchronous DBus usage on UI thread; no true rollback for partial multi-call apply failures; logged-in detection path does not clearly reset `mLoggedIn` before session scan; some path manipulation around `file://` is brittle.
- **Study notes:** `UserApplyJob` intentionally front-loads `SetAccountType` to trigger auth first and avoid “half-committed” UX surprises.

### `sources/desktop/plasma-workspace/kcms/users/src/user.h`
- **Purpose:** Declarations for `User` and transactional-ish `UserApplyJob`.
- **Important symbols/config:** Extensive Q_PROPERTY surface for QML (`displayPrimaryName`, `loggedIn`, `administrator`, `faceCrop`, etc.); `UserApplyJob::Error` classification.
- **Dependencies:** `KJob`, DBus object path/interface pointer types, Qt core types.
- **Integration role:** Defines model contract and error signaling for account editor UI.
- **Risks:** Many mutable fields and “original vs current” mirrors increase state complexity and regression surface.
- **Study notes:** `mError` optional is used to propagate user-facing pre-validation failures into job result flow.

### `sources/desktop/plasma-workspace/kcms/users/src/usermodel.cpp`
- **Purpose:** List model of accounts for QML views, backed by AccountsService.
- **Important symbols/config:** DBus signal handlers for `UserAdded/UserDeleted`, role mapping in `roleNames()`, `getCurrentUser()`, admin-count derived property.
- **Dependencies:** `OrgFreedesktopAccountsInterface`, `User`, Qt model/view framework.
- **Integration role:** Primary collection model shown in Users KCM list/detail UI.
- **Risks:** Removed users are detached from list but not explicitly deleted (retained as QObject children until model destruction); role-update lambdas depend on `lastIndexOf(user)` and can become invalid if timing races.
- **Study notes:** Current user is moved to front via stable partition, and section headers are computed per-row.

### `sources/desktop/plasma-workspace/kcms/users/src/usermodel.h`
- **Purpose:** Declaration of user list model roles and API.
- **Important symbols/config:** `Roles` enum (including `SectionHeaderRole` and `UserRole`), `moreThanOneAdminUser` property, `getCurrentUser()`.
- **Dependencies:** `QAbstractListModel`, `User`.
- **Integration role:** Type contract for QML delegates and sectioning logic.
- **Risks:** Role stability matters for QML bindings; changing enum ordering/names can break UI silently.
- **Study notes:** `hasMoreThanOneAdminUser()` is private but surfaced reactively through model signals.

