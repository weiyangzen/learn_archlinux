# Research: sources/desktop/libkscreen/src/backendlauncher/org.kde.kscreen.service.cmake

Source group: `group-011519-d8a7a3ec500d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/CMakeLists.txt`
- **Purpose:** Builds and installs the `kscreen_backend_launcher` DBus-activated helper executable and its service/unit metadata.
- **Important symbols/configuration:** `backendlauncher_SRCS`, `ecm_qt_declare_logging_category` (`KSCREEN_BACKEND_LAUNCHER`), `qt_add_dbus_adaptor` for `org.kde.KScreen.Backend` and `org.kde.KScreen`, `KDE_INSTALL_FULL_LIBEXECDIR_KF`, `KDE_INSTALL_DBUSSERVICEDIR`, `KDE_INSTALL_SYSTEMDUSERUNITDIR`.
- **Dependencies:** KDE ECM macros, Qt Core/Gui/DBus, KF6Screen, DBus XML interfaces under `${CMAKE_SOURCE_DIR}/interfaces/`.
- **Integration role:** Connects C++ wrapper/loader classes to generated DBus adaptor code and wires DBus + systemd user activation files into install tree.
- **Risks:** Interface XML path is hard-coupled to source tree layout; adaptor class names must stay in sync with headers/classes; install dirs rely on KDE packaging variables being correct.
- **Study notes:** This file is the build-time map of runtime DBus API exposure; inspect referenced XML files next for API contract details.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/backenddbuswrapper.cpp`
- **Purpose:** Exposes a loaded `KScreen::AbstractBackend` instance over DBus (`org.kde.KScreen.Backend`) and mediates config get/set/change notifications.
- **Important symbols/configuration:** `BackendDBusWrapper::init()`, `getConfig()`, `setConfig()`, `getEdid()`, `backendConfigChanged()`, `doEmitConfigChanged()`, `mChangeCollector` timer (200ms single-shot debounce), `configChanged` signal.
- **Dependencies:** `AbstractBackend`, `ConfigSerializer` (`serializeConfig`/`deserializeConfig`), `QDBusConnection`, generated `BackendAdaptor`, Qt meta-object queued invoke.
- **Integration role:** Runtime bridge between plugin backend internals and external DBus clients; emits normalized `QVariantMap` payloads for config state changes.
- **Risks:** `Q_ASSERT` guards vanish in release builds; `setConfig()` assumes returned async result is already finished; immediate queued emit plus backend-driven emit can duplicate notifications; empty/invalid config maps return silent empty result.
- **Study notes:** Debounce logic is central for change storms; compare with backend signal behavior to confirm no lost/duplicate updates under rapid mode changes.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/backenddbuswrapper.h`
- **Purpose:** Declares DBus-facing wrapper object for backend operations and change signaling.
- **Important symbols/configuration:** `Q_CLASSINFO("D-Bus Interface", "org.kde.KScreen.Backend")`, public DBus-callable methods (`getConfig`, `setConfig`, `getEdid`), signal `configChanged`, slots for internal coalescing.
- **Dependencies:** Qt `QObject`/`QTimer`/`QVariant`; KScreen `types.h` for `ConfigPtr`; forward-declared `AbstractBackend`.
- **Integration role:** Defines API shape consumed by generated DBus adaptor and implemented in `.cpp`.
- **Risks:** Raw pointer ownership assumptions (`mBackend` non-null for lifetime) are implicit; header alone does not enforce thread affinity expectations.
- **Study notes:** Keep this header aligned with DBus XML and generated adaptor signatures; mismatches can break runtime method export.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/backendloader.cpp`
- **Purpose:** Hosts top-level `org.kde.KScreen` DBus interface that loads/reuses backend plugins and publishes backend wrapper object.
- **Important symbols/configuration:** `requestBackend()`, `loadBackend()`, `backend()`, `quit()`, `pluginDeleter()`, `mLoader`, `mBackend`.
- **Dependencies:** `QPluginLoader`, `BackendManager::loadBackendPlugin`, generated `BackendLoaderAdaptor`, `QDBusContext` for `sendErrorReply`, Qt app object (`qApp`).
- **Integration role:** Entry point clients call first; enforces single active backend policy and creates `/backend` object via `BackendDBusWrapper`.
- **Risks:** Manual lifetime management with raw pointers; backend mismatch returns DBus error but only after initial load; no explicit locking (assumes single-threaded DBus handling); plugin unload timing sensitive to app teardown.
- **Study notes:** Key control-flow: `requestBackend` short-circuits reuse, otherwise load plugin then export wrapper; verify behavior for repeated calls with differing arguments.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/backendloader.h`
- **Purpose:** Declares top-level loader/service DBus object (`org.kde.KScreen`).
- **Important symbols/configuration:** `Q_INVOKABLE` methods `backend()`, `requestBackend(...)`, `quit()`, private `loadBackend(...)`, members `mLoader` and `mBackend`.
- **Dependencies:** Qt DBus context/object model; forward declarations for plugin loader and wrapper.
- **Integration role:** Contract for generated loader DBus adaptor and `main.cpp` bootstrap.
- **Risks:** API does not expose detailed failure diagnostics beyond boolean and DBus error side channel.
- **Study notes:** `Q_INVOKABLE` indicates method export path through adaptor; check DBus XML for exact signatures and client expectations.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/main.cpp`
- **Purpose:** Process bootstrap for the backend launcher daemon.
- **Important symbols/configuration:** `KScreen::Log::instance()`, `QGuiApplication::setDesktopSettingsAware(false)`, `Qt::AA_DisableSessionManager`, DBus service registration `org.kde.KScreen`, loader init and explicit delete before exit.
- **Dependencies:** Qt GUI + DBus runtime, `BackendLoader`, KScreen logging infra.
- **Integration role:** Owns event loop and global service name; ensures backend/plugin are torn down before GUI app object destruction.
- **Risks:** Exits with negative codes on startup conflicts/failures only; no retry/backoff for DBus service contention; GUI app requirement may be heavier than core app but likely backend-dependent.
- **Study notes:** Comment documents intentional destruction order to avoid unloading backend after Qt/XCB teardown.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/org.kde.kscreen.service.cmake`
- **Purpose:** Template for DBus activation file.
- **Important symbols/configuration:** `Name=org.kde.KScreen`, `Exec=@KDE_INSTALL_FULL_LIBEXECDIR_KF@/kscreen_backend_launcher`, `SystemdService=plasma-kscreen.service`.
- **Dependencies:** DBus session service loader and CMake variable substitution.
- **Integration role:** Enables on-demand activation via DBus and links activation to systemd user service where supported.
- **Risks:** Incorrect substituted exec path breaks activation; dependency on systemd service naming consistency.
- **Study notes:** This file pairs with the systemd unit; both must reference the same bus name and executable.

## FILE: `sources/desktop/libkscreen/src/backendlauncher/plasma-kscreen.service.cmake`
- **Purpose:** Template for systemd user unit running the DBus service.
- **Important symbols/configuration:** `Type=dbus`, `BusName=org.kde.KScreen`, `ExecStart=@KDE_INSTALL_FULL_LIBEXECDIR_KF@/kscreen_backend_launcher`, `TimeoutSec=5sec`, `Restart=no`, `PartOf=graphical-session.target`.
- **Dependencies:** systemd user session, DBus bus-name activation semantics.
- **Integration role:** Provides managed lifecycle and session scoping for launcher process in Plasma/graphical session.
- **Risks:** `TimeoutSec=5sec` may be tight under heavy startup conditions; `Restart=no` assumes DBus activation fully covers crash recovery scenarios.
- **Study notes:** Unit is intentionally non-restarting because DBus activation is the recovery path; validate this assumption against real crash behavior.

