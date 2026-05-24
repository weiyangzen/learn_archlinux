# Research: sources/desktop/plasma-workspace/components/sessionsprivate/kscreensaversettings.kcfgc

Source group: `group-012501-636465423f92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/components/sessionsprivate/CMakeLists.txt`
- **Purpose:** Builds a private QML plugin `org.kde.plasma.private.sessions` (v2.0) that exposes session-switching data/logic to QML.
- **Key build symbols/config:**  
  - `sessionsprivateplugin_SRCS` includes `sessionsmodel.*` and `types.h`.  
  - `qt_add_dbus_interface(... ${SCREENSAVER_DBUS_INTERFACE} screensaver_interface)` generates DBus proxy code for screen saver/locker calls.  
  - `kconfig_add_kcfg_files(... kscreensaversettings.kcfgc)` generates strongly-typed settings access (`KScreenSaverSettings`).  
  - `ecm_add_qml_module(... GENERATE_PLUGIN_SOURCE)` registers the module/plugin.
- **Dependencies:** Qt (`Core/DBus/Quick/Qml/Gui`), KDE Frameworks (`CoreAddons/ConfigCore/ConfigGui/I18n`), Plasma Workspace (`PW::KWorkspace`).
- **Integration role:** Connects generated DBus + KConfig code with `SessionsModel` into a loadable QML module for Plasma UI.
- **Risks/notes:** Build depends on external variable `SCREENSAVER_DBUS_INTERFACE`; if unset/mismatched, generated interface will fail.

### `sources/desktop/plasma-workspace/components/sessionsprivate/kscreenlockersettings.kcfg`
- **Purpose:** Declares schema for `kscreenlockerrc` settings used by session locking behavior and greeter theme values.
- **Important config entries:**  
  - Group `Daemon`: `Autolock` (default `true`), `Timeout` (min `1`, default `5`), `Lock`, `LockGrace` (`0..300`, default `5`), `LockOnResume` (default `true`).  
  - Group `Greeter`: `Theme`, `ThemeBackground`.
- **Dependencies:** Consumed via KConfigXT code generation (`.kcfgc`).
- **Integration role:** Provides runtime policy inputs (especially `Autolock`) used by `SessionsModel::reload()` to decide whether lock should be enforced before switching sessions.
- **Risks/notes:** Several entries have empty `label/whatsthis`; weaker self-documentation and settings UX metadata quality.

### `sources/desktop/plasma-workspace/components/sessionsprivate/kscreensaversettings.kcfgc`
- **Purpose:** KConfigXT generation config for typed settings accessor class.
- **Important symbols/config:**  
  - `File=kscreenlockersettings.kcfg`  
  - `ClassName=KScreenSaverSettings`  
  - `Singleton=true` and `Mutators=true`
- **Dependencies:** Requires the referenced `.kcfg` schema and KConfigXT tooling.
- **Integration role:** Produces `KScreenSaverSettings` used in C++ (`KScreenSaverSettings::autolock()`).
- **Risks/notes:** Naming mismatch (`kscreensaver...` vs `kscreenlocker...`) is easy to confuse during maintenance, though technically valid.

### `sources/desktop/plasma-workspace/components/sessionsprivate/sessionsmodel.cpp`
- **Purpose:** Implements QAbstractListModel backing session/user switching UI and optional “New Session” row; coordinates lock-before-switch flow.
- **Important symbols/logic:**  
  - DBus proxy `org::freedesktop::ScreenSaver` on session bus.  
  - `reload()` populates model from `KDisplayManager::localSessions`, filters with `includeOwnSession/includeUnusedSessions`, computes `m_shouldLock` from authorization + `KScreenSaverSettings::autolock()`.  
  - `switchUser()` and `startNewSession()` optionally lock first, then defer action via `m_pendingVt/m_pendingReserve` until `ActiveChanged(true)`.  
  - `checkScreenLocked()` uses async `GetActive()` DBus call.  
  - Caches `KUser` objects in static `QHash<QString, KUser>`.
- **Dependencies:** KAuth (`KAuthorized`), i18n (`i18n`), user metadata (`KUser`), display/session control (`KDisplayManager`), generated screen saver DBus interface, generated KConfig settings.
- **Integration role:** Core runtime bridge between Plasma QML and system session/display manager operations.
- **Risks:**  
  - `data()` bounds check uses `> rowCount()` instead of `>=`; invalid `row == rowCount()` can be treated as valid.  
  - `showNewSessionEntryChanged` signal is declared but not emitted in `setShowNewSessionEntry()`, risking stale QML bindings.  
  - If DBus `GetActive()` errors, callback is skipped silently; requested action may be dropped with no feedback.  
  - Deferred switch/start relies on later `ActiveChanged(true)`; if lock signaling fails, pending state may execute unexpectedly on a future activation event.
- **Study notes:** Verify how callers handle `switchedUser/startedNewSession/aboutToLockScreen` and whether there is UI error handling for DBus failures.

### `sources/desktop/plasma-workspace/components/sessionsprivate/sessionsmodel.h`
- **Purpose:** Declares QML-exposed list model `SessionsModel` compatible with SDDM-style session model roles.
- **Important symbols/config:**  
  - `QML_ELEMENT` export.  
  - Q_PROPERTY surface: capability flags, lock policy, filters, row `count`, and `showNewSessionEntry`.  
  - Roles: `name`, `realName`, `icon`, `iconName`, `displayNumber`, `vtNumber`, `session`, `isTty`.  
  - Invokables: `reload`, `switchUser`, `startNewSession`.
- **Dependencies:** Qt model/QML registration, `kdisplaymanager.h`, generated screen saver DBus interface alias.
- **Integration role:** Defines API contract consumed by QML components in the private sessions module.
- **Risks/notes:** Property NOTIFY includes `showNewSessionEntryChanged`, but implementation currently does not emit it.

### `sources/desktop/plasma-workspace/components/sessionsprivate/types.h`
- **Purpose:** Exposes existing `SessionManagement` type into QML using a foreign wrapper gadget.
- **Important symbols/config:** `SessionManagementForeign` with `QML_NAMED_ELEMENT(SessionManagement)` + `QML_FOREIGN(SessionManagement)`.
- **Dependencies:** `sessionmanagement.h`, Qt QML macros.
- **Integration role:** Lets this module reference/use `SessionManagement` in QML without redefining the class.
- **Risks/notes:** Thin glue file; primary risk is ABI/API drift in upstream `SessionManagement` declarations.

