# Research: sources/desktop/plasma-workspace/ksmserver/KSMServerDBusInterfaceConfig.cmake.in

Source group: `group-012637-932e38edbaa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/ksmserver/CMakeLists.txt`
- **Purpose:** Build/install `ksmserver`, generate DBus glue, and install systemd user units + DBus interface config metadata.
- **Important symbols/config:** `TRANSLATION_DOMAIN=ksmserver`, `HAVE__ICETRANSNOLISTEN` probe, generated `config-ksmserver.h`, `CMAKECONFIG_INSTALL_DIR=.../KSMServerDBusInterface`.
- **Dependencies:** Qt DBus codegen, KDE Frameworks (I18n, KIO, Solid, Notifications, DBusAddons, WindowSystem, Crash), Plasma Workspace libs, X11 (`X11`, `SM`, `ICE`), `Qt::Concurrent`.
- **Integration role:** Central wiring point connecting sources, DBus XML contracts, install locations, and startup services.
- **Risks:** Build/runtime behavior differs by `_IceTransNoListen` availability; DBus XML path/install mismatches would break generated interfaces and consumers.
- **Study notes:** Good entrypoint for mapping compile-time feature flags and external linkage expectations.

## `sources/desktop/plasma-workspace/ksmserver/KSMServerDBusInterfaceConfig.cmake.in`
- **Purpose:** Export install-time path to `org.kde.KSMServerInterface.xml` for downstream CMake consumers.
- **Important symbols/config:** `KSMSERVER_DBUS_INTERFACE` set via `@PACKAGE_KDE_INSTALL_DBUSINTERFACEDIR@`.
- **Dependencies:** `configure_package_config_file()` substitution from top-level CMake.
- **Integration role:** Lets external projects locate the canonical DBus interface XML.
- **Risks:** Wrong install prefix substitution breaks consumer discovery.
- **Study notes:** Tiny but important packaging boundary for API contract reuse.

## `sources/desktop/plasma-workspace/ksmserver/LICENSE`
- **Purpose:** MIT license text for this component.
- **Important symbols/config:** Standard grant + warranty disclaimer.
- **Dependencies:** None in code; governance/legal dependency.
- **Integration role:** Defines redistribution/modification terms for ksmserver sources.
- **Risks:** None technically; compliance risk if omitted in distributions.
- **Study notes:** Matches SPDX headers in source files (`MIT`).

## `sources/desktop/plasma-workspace/ksmserver/Messages.sh`
- **Purpose:** Extract translatable strings into `ksmserver.pot`.
- **Important symbols/config:** `$XGETTEXT *.cpp -o $podir/ksmserver.pot`.
- **Dependencies:** KDE translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role:** Localization pipeline hook for source strings.
- **Risks:** Only scans `*.cpp` in this dir; moved strings outside scope may be missed.
- **Study notes:** Build i18n maintenance script, not runtime code.

## `sources/desktop/plasma-workspace/ksmserver/README`
- **Purpose:** Architectural/operational doc for KDE XSMP session management flow.
- **Important symbols/config:** Startup phases (kded, kcminit, autostart), `SESSION_MANAGER`, `KWorkSpace::requestShutDown()`, legacy XSMP rationale.
- **Dependencies:** X11R6 XSMP/ICE, startkde scripts, klauncher/kded/kcminit/KWin interactions.
- **Integration role:** Historical design contract and behavioral expectations for startup/shutdown/session restore.
- **Risks:** Explicitly warns docs may become outdated vs source.
- **Study notes:** Useful conceptual map for reading `main.cpp`, `server.cpp`, `logout.cpp`, `legacy.cpp`.

## `sources/desktop/plasma-workspace/ksmserver/client.cpp`
- **Purpose:** Implement `KSMClient` state/properties handling for one XSMP client connection.
- **Important symbols/config:** `safeSmsGenerateClientID()`, `registerClient()`, property readers (`SmProgram`, `SmRestartCommand`, etc.), state bits reset.
- **Dependencies:** X11 SMlib (`Sms*`, `SmProp`), Qt containers/strings, global `the_server`.
- **Integration role:** Per-client adapter used by server callbacks for registration, save/discard metadata, restart policy.
- **Risks:** Manual memory ownership (`SmFreeProperty`, `malloc/free`, raw `const char* id`); fake ID generation fallback could affect deterministic restore matching.
- **Study notes:** Core for understanding what data gets persisted in session files.

## `sources/desktop/plasma-workspace/ksmserver/client.h`
- **Purpose:** Declare `KSMClient` interface + state fields.
- **Important symbols/config:** Bitfields `saveYourselfDone/pendingInteraction/waitForPhase2/wasPhase2`; `properties` store; accessors for restart/user/program metadata.
- **Dependencies:** `kworkspace.h`, `server.h`, X11 SM types via includes.
- **Integration role:** Shared contract between server callback layer and logout/session persistence logic.
- **Risks:** Public mutable fields make invariants convention-based.
- **Study notes:** Minimal class; behavior mostly lives in `client.cpp` and server state machine.

## `sources/desktop/plasma-workspace/ksmserver/config-ksmserver.h.cmake`
- **Purpose:** Generate compile-time config header.
- **Important symbols/config:** `HAVE__ICETRANSNOLISTEN`, `LOGOUT_GREETER_BIN`.
- **Dependencies:** CMake feature checks and install dirs.
- **Integration role:** Gates platform-specific behavior and embeds logout greeter path.
- **Risks:** Incorrect install path substitution breaks greeter launch expectations.
- **Study notes:** Key for conditional logic in `main.cpp`/`server.cpp`.

## `sources/desktop/plasma-workspace/ksmserver/global.h`
- **Purpose:** Define SM vendor/release strings.
- **Important symbols/config:** `KSMVendorString "KDE"`, `KSMReleaseString "1.0"`.
- **Dependencies:** Used by `SmsInitialize()`.
- **Integration role:** Identifies server in XSMP protocol init.
- **Risks:** Low; protocol identity metadata only.
- **Study notes:** Small but part of handshake in `server.cpp`.

## `sources/desktop/plasma-workspace/ksmserver/legacy.cpp`
- **Purpose:** Legacy X11 window-based session save/restore path (non-XSMP clients).
- **Important symbols/config:** `performLegacySessionSave()`, `storeLegacySession()`, `restoreLegacySessionInternal()`, X atoms (`WM_SAVE_YOURSELF`, `WM_COMMAND`, `SM_CLIENT_ID`).
- **Dependencies:** Xlib/XCB, KX11Extras window list, KConfig/KShell, Qt X11 native interface.
- **Integration role:** Fallback persistence for apps lacking proper XSMP metadata.
- **Risks:** Complex async X11 handling and custom error hooks; timeout-based behavior can miss state; app-specific command hacks (mozilla/firefox variants) are brittle.
- **Study notes:** Wrapped by `#ifndef NO_LEGACY_SESSION_MANAGEMENT`; important for compatibility story in mixed app ecosystems.

## `sources/desktop/plasma-workspace/ksmserver/logout.cpp`
- **Purpose:** Implement logout/checkpoint state machine and client coordination.
- **Important symbols/config:** `performLogout()`, `saveCurrentSession()`, `completeShutdownOrCheckpoint()`, interaction handling, protection timer, `KWinSessionState`.
- **Dependencies:** XSMP `Sms*` APIs, DBus reply context, KWin session DBus interface, KNotification, KConfig.
- **Integration role:** Runtime control plane for graceful shutdown, cancellation, phase-2 save, and eventual client termination.
- **Risks:** Blocking DBus waits (`waitForFinished()`), timer-driven fallback paths, possible race windows with delayed replies and mutable client list.
- **Study notes:** Central operational logic for “close session” behavior exposed over DBus.

## `sources/desktop/plasma-workspace/ksmserver/main.cpp`
- **Purpose:** Process entrypoint: env checks, app init, CLI parsing, server creation, restore/default startup selection.
- **Important symbols/config:** `sanity_check()`, `--restore`, `--nolocal`, `--lockscreen`, `--no-lockscreen`, forced `QT_QPA_PLATFORM=xcb`, `_KDE_RUNNING` selection owner.
- **Dependencies:** Qt GUI/core, KDE config/runtime/crash/dbus services, X11 display FD handling.
- **Integration role:** Bootstraps ksmserver lifecycle and startup policy from CLI + config (`loginMode`).
- **Risks:** Hard X11 dependency via forced xcb; platform feature mismatch around `--nolocal`; fatal exit on ICE auth path access issues.
- **Study notes:** Good place to trace startup flags into `KSMServer::InitFlags`.

## `sources/desktop/plasma-workspace/ksmserver/org.kde.KSMServerInterface.xml`
- **Purpose:** DBus API contract for session manager operations.
- **Important symbols/config:** Methods `isShuttingDown`, `sessionList`, `currentSession`, `saveCurrentSession`, `saveCurrentSessionAs`, `restoreSession`, `closeSession`, `resetLogout`.
- **Dependencies:** Used by Qt DBus adaptor generation in CMake.
- **Integration role:** External control surface for session save/restore/logout orchestration.
- **Risks:** Contract changes are compatibility-sensitive for callers.
- **Study notes:** Maps directly to public DBus slots/methods on `KSMServer`.

## `sources/desktop/plasma-workspace/ksmserver/org.kde.KWin.Session.xml`
- **Purpose:** DBus client interface contract ksmserver uses to coordinate with KWin session state.
- **Important symbols/config:** `setState`, `loadSession`, `aboutToSaveSession`, `finishSaveSession`, `quit`, `closeWaylandWindows`.
- **Dependencies:** Qt DBus interface generation (`kwinsession_interface`).
- **Integration role:** Synchronization boundary with compositor/window manager across save/quit transitions.
- **Risks:** Blocking calls in logout/restore paths can stall flow if KWin is unresponsive.
- **Study notes:** `setState` enum values align with local `KWinSessionState` in `logout.cpp`.

## `sources/desktop/plasma-workspace/ksmserver/org.kde.LogoutPrompt.xml`
- **Purpose:** DBus interface for logout/shutdown/reboot prompting actions.
- **Important symbols/config:** `promptLogout`, `promptShutDown`, `promptReboot`, `promptAll`.
- **Dependencies:** Generated DBus proxy in build.
- **Integration role:** UI prompt trigger contract; consumed where user confirmation UI is integrated.
- **Risks:** This file is interface-only; implementation linkage must exist elsewhere to be effective.
- **Study notes:** Indicates separation between session backend and prompt frontend.

## `sources/desktop/plasma-workspace/ksmserver/plasma-ksmserver.service.in`
- **Purpose:** systemd user unit template for launching ksmserver.
- **Important symbols/config:** `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/ksmserver`, `BusName=org.kde.ksmserver`, dependencies on `plasma-kwin_wayland.service` and `plasma-kcminit.service`.
- **Dependencies:** systemd user session, CMake path substitution.
- **Integration role:** Startup ordering and bus activation identity within Plasma session.
- **Risks:** Ordering assumptions may affect startup race behavior in different session modes.
- **Study notes:** Connects build artifacts to runtime service manager.

## `sources/desktop/plasma-workspace/ksmserver/plasma-restoresession.service.in`
- **Purpose:** systemd oneshot unit template to trigger session restore over DBus.
- **Important symbols/config:** `ExecStart=-@QtBinariesDir@/qdbus org.kde.ksmserver /KSMServer org.kde.KSMServerInterface.restoreSession`, `RefuseManualStart=yes`.
- **Dependencies:** `qdbus`, running ksmserver DBus name.
- **Integration role:** Decouples restore trigger into explicit service phase.
- **Risks:** Leading `-` ignores command failure; restore issues may be masked.
- **Study notes:** Useful for tracing when restore is invoked relative to graphical target.

## `sources/desktop/plasma-workspace/ksmserver/server.cpp`
- **Purpose:** Core XSMP/ICE server implementation, client connection management, auth setup, session store/restore execution, DBus object registration.
- **Important symbols/config:** `KSMServer` ctor/dtor/`cleanUp()`, ICE auth (`SetAuthentication`), callbacks (`KSMNewClientProc` etc.), FD/resource guards (`fileNumberLimit`, `perAppStartLimit`), session methods (`storeSession`, `tryRestore`), global `the_server`.
- **Dependencies:** X11 ICE/SM libs, Qt event/DBus/sockets, KDE config/process/notifications, KIO launcher, KWin DBus interface, KScreenLocker.
- **Integration role:** Hub joining protocol-level XSMP, KDE session policy, DBus API, and process launching.
- **Risks:** High complexity and mixed C/C++ memory ownership; global/static state; synchronous waits; auth file and socket lifecycle sensitivity; resource exhaustion mitigation may still degrade restore quality.
- **Study notes:** Most critical file for behavior and failure analysis; read alongside `server.h`, `logout.cpp`, `client.cpp`.

## `sources/desktop/plasma-workspace/ksmserver/server.h`
- **Purpose:** Public/private class contract for `KSMServer`, states, slots, DBus-facing methods, legacy helpers.
- **Important symbols/config:** `InitFlag` bitmask, `State` enum (`Idle/Restoring/Shutdown/Checkpoint/Killing/WaitingForKNotify`), session constants, `WindowMap` legacy structures, DBus slots/signals.
- **Dependencies:** X11 ICE/SM headers, Qt DBus/QObject, KDE config/workspace headers.
- **Integration role:** Defines architecture boundaries used across main/logout/legacy/client modules.
- **Risks:** Large surface with many responsibilities; some declared methods are not shown in provided snippets (`runShutdownScripts`, `performStandardKilling`) and need cross-file verification.
- **Study notes:** Best index for tracing lifecycle and ownership of session-management flows.

