# Research: sources/desktop/sddm/src/helper/waylandsocketwatcher.cpp

Source group: `group-017540-0b854c9e547c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/src/helper/Backend.cpp`
- **Purpose**: Base helper backend runtime logic shared by concrete auth backends; currently factory always returns `PamBackend`.
- **Key symbols/config**: `Backend::get()`, `openSession()`, flags `m_autologin/m_displayServer/m_greeter`; reads `mainConfig.GreeterEnvironment`.
- **Dependencies**: `HelperApp`, `UserSession`, `PamBackend`, POSIX `getpwnam`, Qt `QProcessEnvironment`; FreeBSD `login_cap` APIs.
- **Integration role**: After auth, mutates session env (`HOME`, `PWD`, `SHELL`, `USER`, `LOGNAME`), injects greeter env vars, then triggers `UserSession::start()`.
- **Risks**: FreeBSD branch temporarily mutates process-wide system environment (global side effects risk); TODO notes possible incorrect env handling for PAM sessions; malformed `GreeterEnvironment` entries only logged, not fatal.
- **Study notes**: Greeter path forces `QT_NO_XDG_DESKTOP_PORTAL=1` to avoid early portal init in non-functional session context.

## `sources/desktop/sddm/src/helper/Backend.h`
- **Purpose**: Abstract interface for authentication/session backends used by helper process.
- **Key symbols/config**: Pure virtuals `start()`, `authenticate()`, `userName()`; overridable `openSession()/closeSession()`; static backend selector `get()`.
- **Dependencies**: Qt `QObject`; forward refs to `HelperApp`.
- **Integration role**: Contracts backend lifecycle invoked by `HelperApp::doAuth()`.
- **Risks**: Backend selection currently hardwired in implementation (not dynamic despite interface intent).
- **Study notes**: State flags imply one backend instance handles multiple modes (autologin/display-server/greeter).

## `sources/desktop/sddm/src/helper/CMakeLists.txt`
- **Purpose**: Build/install definitions for helper executables.
- **Key symbols/config**: Targets `sddm-helper`, `sddm-helper-start-wayland`, `sddm-helper-start-x11user`; conditional links for `PAM_FOUND`, `UTMPS_FOUND`, `JOURNALD_FOUND`, FreeBSD `libutil/setusercontext`.
- **Dependencies**: Qt Network/DBus/Qml/Core, `LIBXAU`, PAM or `crypt`, optional UTMPS/journald.
- **Integration role**: Assembles core auth helper plus display-server wrappers used by `UserSession`.
- **Risks**: Feature behavior differs materially by platform/optional libs (runtime parity issues if dependencies absent).
- **Study notes**: `sddm-helper` includes both auth and session/process wrapper sources; wrappers are separate executables in libexec.

## `sources/desktop/sddm/src/helper/HelperApp.cpp`
- **Purpose**: Main privileged helper app orchestrating IPC with daemon, auth backend flow, and user session launch/teardown.
- **Key symbols/config**: `setUp()`, `doAuth()`, IPC methods (`request/info/error/authenticated/sessionOpened/displayServerStarted`), utmp methods (`utmpLogin/utmpLogout`), `m_cookie`.
- **Dependencies**: `Backend`, `UserSession`, `SafeDataStream`, `AuthMessages`, `QLocalSocket`, `SignalHandler`, `utmpx`/Linux `updwtmpx`.
- **Integration role**: Parses CLI contract (`--socket`, `--id`, `--start`, `--user`, `--display-server`, `--autologin`, `--greeter`), negotiates with main SDDM process, starts session, records login/logout accounting.
- **Risks**: Strict assumption of root (`Q_ASSERT(getuid()==0)`); many hard exits on protocol/arg failures; utmp/wtmp writes can fail silently except warnings; btmp/wtmp path hardcoded on Linux.
- **Study notes**: Failed start/auth paths still report AUTHENTICATED empty and write btmp entry; destructor performs cleanup and logout accounting using cached PID.

## `sources/desktop/sddm/src/helper/HelperApp.h`
- **Purpose**: Public API and slots for helper app’s IPC and lifecycle.
- **Key symbols/config**: Slots mirror protocol operations; private members `m_backend/m_session/m_socket/m_user/m_cookie`; utmp helper declarations.
- **Dependencies**: Qt core types, `AuthMessages`.
- **Integration role**: Type contract used by backend/session components via parent pointer.
- **Risks**: Header guard name `Auth_H` is generic and inconsistent with filename (collision readability risk).
- **Study notes**: `cookie()` retained as transitional X11 auth mechanism (`TODO` comment).

## `sources/desktop/sddm/src/helper/HelperStartWayland.cpp`
- **Purpose**: Unprivileged wrapper to start Wayland compositor then greeter.
- **Key symbols/config**: `WaylandHelper`, SIGTERM handling, arg contract `argc==3`, returns `Auth::HELPER_*` codes.
- **Dependencies**: Qt Core, `waylandhelper`, `SignalHandler`, `Auth.h`, custom message handler prefix.
- **Integration role**: Used by `UserSession` when launching Wayland greeter with display server command.
- **Risks**: If compositor readiness protocol fails, exits with session/display errors; expects non-root runtime.
- **Study notes**: `aboutToQuit` always calls `helper.stop()` to terminate child processes.

## `sources/desktop/sddm/src/helper/HelperStartX11User.cpp`
- **Purpose**: Unprivileged wrapper to start rootless Xorg and launch greeter client after display is ready.
- **Key symbols/config**: `XOrgUserHelper`, signal-driven launch on `displayChanged`, command parsing via `QProcess::splitCommand`.
- **Dependencies**: Qt Core/Process, `xorguserhelper`, `SignalHandler`.
- **Integration role**: Invoked by `UserSession` when X11 display server must be started in user context.
- **Risks**: Error code `33` on bad args is magic number; relies on helper-emitted display signal timing.
- **Study notes**: Greeter process environment comes from `XOrgUserHelper::sessionEnvironment()` (DISPLAY/XAUTHORITY/QPA).

## `sources/desktop/sddm/src/helper/UserSession.cpp`
- **Purpose**: Session process wrapper handling command launch, privilege drop, tty/session setup, namespaces, logging redirection.
- **Key symbols/config**: `start()`, `stop()`, `childModifier/setupChildProcess()`, `m_displayServerCmd`, `m_xauthFile`, `m_cachedProcessId`.
- **Dependencies**: `HelperApp`, `VirtualTerminal`, `XAuth`, `Configuration` (`mainConfig.X11/Wayland/Namespaces`), POSIX user/group/session syscalls, optional FreeBSD `setusercontext`.
- **Integration role**: Central execution layer after auth: selects X11 vs Wayland paths, optionally uses helper wrappers, drops to target user, sets up environment and IO.
- **Risks**: Complex privilege/TTY/group logic has high failure surface; manual memory (`new[]`) and multiple `exit()` calls in child path; group list concatenation may include duplicates (relies on kernel behavior); `/tmp` xauth handling sensitive.
- **Study notes**: For X11 without display-server cmd, writes cookie to temp file and exports `XAUTHORITY`; Wayland greeter startup tolerates initial `waitForStarted` failure due to compositor-first sequencing.

## `sources/desktop/sddm/src/helper/UserSession.h`
- **Purpose**: Interface for session launcher process object.
- **Key symbols/config**: `start/stop`, display-server command setters/getters, `path`, `cachedProcessId`, custom `finished(int)` signal.
- **Dependencies**: Qt `QProcess`, `QTemporaryFile`.
- **Integration role**: Owned by `HelperApp`; backend writes env then triggers `start()`.
- **Risks**: Behavior differs Qt5 vs Qt6 via overridden child setup mechanism.
- **Study notes**: `cachedProcessId` exists specifically for post-exit utmp logout handling.

## `sources/desktop/sddm/src/helper/waylandhelper.cpp`
- **Purpose**: Manages Wayland compositor process and greeter process, synchronized via socket watcher.
- **Key symbols/config**: `startCompositor()`, `startGreeter()`, `startProcess()`, `stop()`, `m_environment`, `WaylandSocketWatcher`.
- **Dependencies**: Qt `QProcess`, `QCoreApplication`, `QProcessEnvironment`; `waylandsocketwatcher`.
- **Integration role**: Used by `sddm-helper-start-wayland` wrapper to perform two-phase startup.
- **Risks**: `stopProcess(QProcess *process)` sets local pointer to null only (doesn’t clear member in caller), so member stale-pointer semantics depend on object deletion timing; compositor/greeter stdout/stderr forwarded into logs may be noisy.
- **Study notes**: Greeter starts immediately if socket already found, otherwise deferred on watcher `started` signal; watcher `failed` propagates `failed()`.

## `sources/desktop/sddm/src/helper/waylandhelper.h`
- **Purpose**: Declaration of Wayland startup coordinator.
- **Key symbols/config**: `failed()` signal; member processes for server/greeter and socket watcher.
- **Dependencies**: Qt `QProcess`; forward declaration of `WaylandSocketWatcher`.
- **Integration role**: Encapsulates runtime orchestration details away from `main`.
- **Risks**: Raw `QProcess*` lifecycle correctness depends on stop/start ordering.
- **Study notes**: Environment is captured from system env at construction and then amended (e.g., `WAYLAND_DISPLAY`).

## `sources/desktop/sddm/src/helper/waylandsocketwatcher.cpp`
- **Purpose**: Detects compositor readiness by watching runtime dir for `wayland-?` socket owned by current UID.
- **Key symbols/config**: `start()/stop()`, timeout timer 15s, status enum updates (`Started/Stopped/Failed`), `socketName()`.
- **Dependencies**: `QFileSystemWatcher`, `QTimer`, `QStandardPaths::RuntimeLocation`, POSIX `getuid()`.
- **Integration role**: Readiness gate for launching greeter in Wayland helper.
- **Risks**: Name filter only matches single-char suffix (`wayland-?`), may miss multi-digit/nonstandard socket names; directory watch race still possible between startup and first scan.
- **Study notes**: Emits `failed()` on watch setup failure or timeout, enabling upper-layer fallback/exit.

## `sources/desktop/sddm/src/helper/waylandsocketwatcher.h`
- **Purpose**: API for async Wayland socket readiness watcher.
- **Key symbols/config**: `Status` enum, signals `started/stopped/failed`, runtime dir and watcher state fields.
- **Dependencies**: Qt `QDir`, `QFileSystemWatcher`, `QPointer`, `QTimer`.
- **Integration role**: Lightweight observable state component consumed by `WaylandHelper`.
- **Risks**: Status must be externally checked; no automatic reset besides explicit `stop()/start()`.
- **Study notes**: `QPointer` guards deleted watcher object safely across async callbacks.

## `sources/desktop/sddm/src/helper/xorguserhelper.cpp`
- **Purpose**: Rootless Xorg startup manager: create xauth, launch server, discover display, run display setup/teardown scripts.
- **Key symbols/config**: `startServer()`, `startDisplayCommand()`, `displayFinished()`, `sessionEnvironment()`, `m_xauth`, `m_display`.
- **Dependencies**: Qt Process/Core, `XAuth`, `Configuration` (`Theme.CursorTheme/Size`, `X11.DisplayCommand/DisplayStopCommand`), POSIX pipe/fcntl.
- **Integration role**: Used by `sddm-helper-start-x11user`; emits `displayChanged` so caller can spawn greeter on live display.
- **Risks**: Command strings assembled and split (quoting edge cases); relies on X server `-displayfd` behavior and readable pipe output; external tools `xsetroot`/`xrdb` may fail.
- **Study notes**: Sets `XORG_RUN_AS_USER_OK=1` for Fedora-patched Xorg; applies cursor resources via `xrdb` because xcb-util-cursor behavior differs from libXcursor.

## `sources/desktop/sddm/src/helper/xorguserhelper.h`
- **Purpose**: Declaration for user-space Xorg helper and environment provider.
- **Key symbols/config**: `display` property with `displayChanged`; `start/stop`; private server/display script helpers.
- **Dependencies**: Qt `QProcess`, `XAuth`.
- **Integration role**: Abstraction boundary for X11 wrapper main program.
- **Risks**: Initial default display `:0` may be stale until server reports actual display.
- **Study notes**: `sessionEnvironment()` standardizes required vars (`DISPLAY`, `XAUTHORITY`, `QT_QPA_PLATFORM=xcb`) for downstream greeter/session launch.

