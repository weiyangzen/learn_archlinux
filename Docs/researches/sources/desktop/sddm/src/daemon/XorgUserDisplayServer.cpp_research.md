# Research: sources/desktop/sddm/src/daemon/XorgUserDisplayServer.cpp

Source group: `group-017537-333f1090face`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/sddm/src/daemon/CMakeLists.txt`
- **Purpose:** Builds the `sddm` daemon target and wires generated DBus adaptor/interface code into daemon sources.
- **Important symbols/config:** `DAEMON_SOURCES`, `qt_add_dbus_adaptor(...)`, `qt_add_dbus_interface(...)`, generated `config.h` from `config.h.in`.
- **Dependencies:** Qt DBus/Network/Qml, XAU/XCB, optional PAM, optional journald, DBus XML contracts under `data/interfaces`.
- **Integration role:** Central build manifest for daemon composition (core daemon classes + shared auth/common modules).
- **Risks/study notes:** Build behavior changes with feature flags (`PAM_FOUND`, `JOURNALD_FOUND`); DBus XML/schema drift can break generated bindings silently at compile or runtime.

## FILE: `sources/desktop/sddm/src/daemon/DaemonApp.cpp`
- **Purpose:** Daemon process entrypoint; initializes managers, signal handling, ConsoleKit bootstrap, and starts event loop.
- **Important symbols/config:** `DaemonApp::self`, `m_testing` (`--test-mode`), `--example-config`, `newSessionId()`.
- **Dependencies:** `DisplayManager`, `PowerManager`, `SeatManager`, `SignalHandler`, Qt DBus/system bus, global `mainConfig`.
- **Integration role:** Top-level orchestrator that connects seat lifecycle to DBus exposure and process termination signals.
- **Risks/study notes:** Global singleton pointer and mutable global state (`first`) are coupling points; help flag exits with `EXIT_FAILURE` (intentional but non-zero on help).

## FILE: `sources/desktop/sddm/src/daemon/DaemonApp.h`
- **Purpose:** Declares global daemon application object and accessors for core managers.
- **Important symbols/config:** `daemonApp` macro, singleton `instance()`, `first` flag, `newSessionId` slot.
- **Dependencies:** Qt `QCoreApplication`; forward declarations for manager components.
- **Integration role:** Shared access surface used broadly across daemon modules.
- **Risks/study notes:** `first` is public mutable state; macro-based global access increases hidden dependencies.

## FILE: `sources/desktop/sddm/src/daemon/Display.cpp`
- **Purpose:** Implements per-seat display lifecycle: display server startup, greeter/socket startup, authentication, autologin, session launch/reuse.
- **Important symbols/config:** `DisplayServerType`, `defaultDisplayServerType()`, `fetchAvailableVt()`, `startAuth()`, `handleAutologinFailure()`, static `s_ttyFailures`.
- **Dependencies:** Auth stack, `SocketServer`, `Greeter`, `VirtualTerminal`, logind DBus interfaces, state/config (`mainConfig`, `stateConfig`), Xorg/Wayland display server classes.
- **Integration role:** Core control point between greeter IPC and PAM/session helper path; decides VT/session/env and restart behavior.
- **Risks/study notes:** Complex branching (autologin early/late, X11/Wayland mix, session reuse) is regression-prone; static tty failure counter is process-global; auth prompt handling assumes 1 or 2 prompts.

## FILE: `sources/desktop/sddm/src/daemon/Display.h`
- **Purpose:** Declares display runtime object and signals/slots for login/display-server orchestration.
- **Important symbols/config:** `DisplayServerType` enum, `start()/stop()/login()`, `displayServerFailed`, `reuseSessionId`.
- **Dependencies:** `Auth`, `Session`, Qt object/signals, `QLocalSocket` pointer tracking.
- **Integration role:** Contract used by `Seat`, `Greeter`, and server implementations.
- **Risks/study notes:** Many responsibilities in one class (auth, IPC, VT, theme, restart) make it a high-impact change hotspot.

## FILE: `sources/desktop/sddm/src/daemon/DisplayManager.cpp`
- **Purpose:** Implements `org.freedesktop.DisplayManager` DBus objects for seats/sessions.
- **Important symbols/config:** Service/path constants, `AddSeat/RemoveSeat`, `AddSession/RemoveSession`, per-object adaptors (`DisplayManagerAdaptor`, `SeatAdaptor`, `SessionAdaptor`).
- **Dependencies:** Qt DBus, `SeatManager` via `daemonApp`.
- **Integration role:** External DBus-facing mirror of internal seat/session state.
- **Risks/study notes:** Multiple TODO methods (`SwitchToGuest`, `SwitchToUser`, `Lock`) indicate partial DBus API implementation.

## FILE: `sources/desktop/sddm/src/daemon/DisplayManager.h`
- **Purpose:** Declares DBus-exposed DisplayManager/Seat/Session object model.
- **Important symbols/config:** `Q_PROPERTY` declarations for seats/sessions, `ObjectPath` typedefs, methods matching DBus contract.
- **Dependencies:** Qt DBus object path types and QObject meta-system.
- **Integration role:** Shared type/interface definition for generated DBus adaptors and daemon code.
- **Risks/study notes:** Property defaults (`CanSwitch=true`, `HasGuestAccount=false`) are static assumptions rather than probed capabilities.

## FILE: `sources/desktop/sddm/src/daemon/DisplayServer.cpp`
- **Purpose:** Minimal base implementation for display server backends.
- **Important symbols/config:** Stores parent `Display*`, exposes `display()` string.
- **Dependencies:** `Display`.
- **Integration role:** Common base for Xorg, Xorg-user, Wayland backends.
- **Risks/study notes:** Base class is intentionally thin; lifecycle semantics are entirely in subclasses.

## FILE: `sources/desktop/sddm/src/daemon/DisplayServer.h`
- **Purpose:** Abstract interface for display server lifecycle and session type reporting.
- **Important symbols/config:** Pure virtual `start/stop/finished/setupDisplay/sessionType`, signals `started/stopped`.
- **Dependencies:** Qt signals/slots; `Display` ownership context.
- **Integration role:** Polymorphic boundary used by `Display` and `Greeter`.
- **Risks/study notes:** No explicit error object/channel beyond signals, so failures are inferred indirectly.

## FILE: `sources/desktop/sddm/src/daemon/Greeter.cpp`
- **Purpose:** Launches/stops greeter session, manages greeter environment/theme, and forwards helper status.
- **Important symbols/config:** `greeterPathForQt()`, `setTheme()`, `setDisplayServerCommand()`, test vs non-test execution paths.
- **Dependencies:** `Auth`, `ThemeMetadata`, `ThemeConfig`, display server variants, global config, VT/logind-derived env fields.
- **Integration role:** Bridges display server state to user-visible greeter process/session helper.
- **Risks/study notes:** Two code paths (raw `QProcess` in test mode vs helper-backed prod mode) can diverge; fallback theme/Qt-version compatibility logic is critical for startup robustness.

## FILE: `sources/desktop/sddm/src/daemon/Greeter.h`
- **Purpose:** Declares greeter lifecycle component and failure signals used by `Display`.
- **Important symbols/config:** `ttyFailed`, `displayServerFailed`, `failed`; `isRunning()`.
- **Dependencies:** `Auth`, `QProcess`, theme metadata/config types.
- **Integration role:** Encapsulated greeter runner with display-aware configuration surface.
- **Risks/study notes:** Internal state spans auth/process/theme/socket, so sequencing bugs can be subtle.

## FILE: `sources/desktop/sddm/src/daemon/LogindDBusTypes.cpp`
- **Purpose:** Registers DBus metatypes and detects active seat/session manager service (logind or ConsoleKit).
- **Important symbols/config:** `Q_GLOBAL_STATIC(LogindPathInternal, s_instance)`, `Logind::isAvailable/serviceName/...`.
- **Dependencies:** Qt DBus meta-type system, system bus service registration checks.
- **Integration role:** Global compatibility shim for DBus interface names/paths consumed across daemon modules.
- **Risks/study notes:** Service selection is startup-time global; behavior depends on available bus service names and may mask mixed environments.

## FILE: `sources/desktop/sddm/src/daemon/LogindDBusTypes.h`
- **Purpose:** Defines DBus-marshaled structs/lists for sessions, users, seats, inhibitors, plus `Logind` static API.
- **Important symbols/config:** `SessionInfo`, `NamedSeatPath`, `operator<< >>` overloads, `Q_DECLARE_METATYPE`.
- **Dependencies:** Qt DBus argument/object-path types.
- **Integration role:** Shared data model for generated DBus interface calls/replies.
- **Risks/study notes:** Serialization order must stay aligned with DBus signatures; changes here are ABI/protocol sensitive.

## FILE: `sources/desktop/sddm/src/daemon/PowerManager.cpp`
- **Purpose:** Implements power action abstraction across login1, ConsoleKit2, and UPower backends.
- **Important symbols/config:** `Capabilities` aggregation, backend classes (`SeatManagerBackend`, `UPowerBackend`), config-driven halt/reboot commands in UPower backend.
- **Dependencies:** Qt DBus, `QProcess`, `mainConfig`, daemon test mode.
- **Integration role:** Handles power requests from greeter IPC (`SocketServer`) and executes first capable backend.
- **Risks/study notes:** Capability probing is dynamic and backend-order dependent; UPower backend mixes DBus checks with shell command execution for halt/reboot.

## FILE: `sources/desktop/sddm/src/daemon/PowerManager.h`
- **Purpose:** Declares `PowerManager` API and backend container.
- **Important symbols/config:** Slots for `capabilities`, `powerOff`, `reboot`, `suspend`, `hibernate`, `hybridSleep`.
- **Dependencies:** `Messages.h` capability flags.
- **Integration role:** Facade used by socket protocol handling and potentially DBus-facing layers.
- **Risks/study notes:** Behavior fully relies on runtime-constructed backend list; empty list means no-op capabilities/actions.

## FILE: `sources/desktop/sddm/src/daemon/Seat.cpp`
- **Purpose:** Manages displays within one seat, including creation, retry, fallback, cleanup, and VT switching after stop.
- **Important symbols/config:** `createDisplay()`, `startDisplay(..., tryNr)`, fallback to `X11UserDisplayServerType`, `canTTY()`.
- **Dependencies:** `Display`, `VirtualTerminal`, logind seat DBus API, `mainConfig`.
- **Integration role:** Seat-local supervisor around `Display` instances.
- **Risks/study notes:** Retry/fallback policy influences user-visible black-screen recovery; `canTTY()` falls back to `seat0` + device existence heuristic.

## FILE: `sources/desktop/sddm/src/daemon/Seat.h`
- **Purpose:** Declares seat object that owns a vector of display instances.
- **Important symbols/config:** `createDisplay`, `removeDisplay`, `canTTY`, `displayStopped` slot.
- **Dependencies:** `Display` type and Qt containers/signals.
- **Integration role:** Internal runtime unit inserted/removed by `SeatManager`.
- **Risks/study notes:** Multiple concurrent displays per seat are possible by design; logic must preserve VT/session consistency.

## FILE: `sources/desktop/sddm/src/daemon/SeatManager.cpp`
- **Purpose:** Tracks system seats via logind/ConsoleKit DBus and maps graphical-capable seats to internal `Seat` objects.
- **Important symbols/config:** internal `LogindSeat` helper, `initialize()`, handlers for `SeatNew/SeatRemoved/SecureAttentionKey`.
- **Dependencies:** logind DBus manager/session interfaces, `LogindDBusTypes`, `Seat`.
- **Integration role:** Source of truth for daemon seat lifecycle; emits `seatCreated/seatRemoved` consumed by `DisplayManager`.
- **Risks/study notes:** Async DBus watcher captures reply by value; seat graph depends on `CanGraphical` property updates and may lag transiently.

## FILE: `sources/desktop/sddm/src/daemon/SeatManager.h`
- **Purpose:** Declares seat manager public lifecycle/switch API and DBus event slots.
- **Important symbols/config:** `m_seats` (graphical only), `m_systemSeats` (all seats), `switchToGreeter`.
- **Dependencies:** Qt hash/object path types.
- **Integration role:** Bridge between system session manager signals and internal seat objects.
- **Risks/study notes:** Dual-map model is correct but easy to misuse if future code assumes both maps are synchronized one-to-one.

## FILE: `sources/desktop/sddm/src/daemon/SocketServer.cpp`
- **Purpose:** Implements local socket IPC protocol between greeter and daemon.
- **Important symbols/config:** random socket naming (`sddm-<display>-<suffix>`), message dispatch on `GreeterMessages`, `SocketWriter` responses.
- **Dependencies:** `QLocalServer/QLocalSocket`, `Messages.h`, `PowerManager`, session serialization.
- **Integration role:** Primary command/control channel for login requests and power actions.
- **Risks/study notes:** Stream framing assumes complete message reads in loop over `bytesAvailable`; malformed or partial payload handling is minimal.

## FILE: `sources/desktop/sddm/src/daemon/SocketServer.h`
- **Purpose:** Declares socket server lifecycle and IPC signals for login flow.
- **Important symbols/config:** `start/stop`, `login` signal, `informationMessage/loginFailed/loginSucceeded` slots.
- **Dependencies:** `Session` type, Qt local socket classes.
- **Integration role:** Contract used by `Display` to receive greeter actions and send status.
- **Risks/study notes:** Single `QLocalServer*` field implies one active socket endpoint per `Display` instance.

## FILE: `sources/desktop/sddm/src/daemon/Utils.h`
- **Purpose:** Provides helper `generateName(int)` for random alphabetic IDs.
- **Important symbols/config:** `std::random_device`, `std::mt19937`, alphabet source string.
- **Dependencies:** C++ `<random>`.
- **Integration role:** Used for unique-ish socket name suffix generation.
- **Risks/study notes:** Non-cryptographic randomness is fine for naming but not security tokens.

## FILE: `sources/desktop/sddm/src/daemon/WaylandDisplayServer.cpp`
- **Purpose:** Minimal `DisplayServer` implementation for wayland-backed greeter/session model.
- **Important symbols/config:** `sessionType() => "wayland"`, `setDisplayName()`, trivial `start/stop`.
- **Dependencies:** Base `DisplayServer`.
- **Integration role:** Placeholder backend where actual compositor startup is delegated through helper/greeter command path.
- **Risks/study notes:** `setupDisplay()`/`finished()` no-op means behavior relies on external helper flow, not backend-local process control.

## FILE: `sources/desktop/sddm/src/daemon/WaylandDisplayServer.h`
- **Purpose:** Declares Wayland display server backend interface.
- **Important symbols/config:** overrides for lifecycle and `setDisplayName`.
- **Dependencies:** `DisplayServer`.
- **Integration role:** Type used by `Display` and `Greeter::onDisplayServerReady`.
- **Risks/study notes:** Thin API suggests intended indirection via `Auth` helper rather than direct compositor management.

## FILE: `sources/desktop/sddm/src/daemon/XorgDisplayServer.cpp`
- **Purpose:** Full rootful Xorg/Xephyr server lifecycle, Xauthority handling, display setup/teardown scripts.
- **Important symbols/config:** `m_xauth`, `-displayfd` pipe handshake, dynamic `m_display`, `setupDisplay()` cursor/xrdb/display command, `changeOwner()` to `sddm`.
- **Dependencies:** Qt `QProcess`, config (`X11.ServerPath`, args, setup/stop commands), UNIX APIs (`pipe`, `chown`, `passwd`), Xauth helper.
- **Integration role:** Main X11 backend used when `DisplayServer=x11`.
- **Risks/study notes:** Startup depends on external binaries and scripts; pipe/displayfd handling is critical; partial failures can leave state inconsistent if not fully cleaned.

## FILE: `sources/desktop/sddm/src/daemon/XorgDisplayServer.h`
- **Purpose:** Declares rootful Xorg backend with auth/cookie exposure for greeter/session helper.
- **Important symbols/config:** `authPath()`, `cookie()`, lifecycle slots.
- **Dependencies:** `DisplayServer`, `XAuth`.
- **Integration role:** Supplies X11 credentials and process control to higher layers.
- **Risks/study notes:** Security-sensitive boundary (xauth cookie ownership/propagation).

## FILE: `sources/desktop/sddm/src/daemon/XorgUserDisplayServer.cpp`
- **Purpose:** Implements user-managed Xorg backend that mostly delegates real startup to helper command string.
- **Important symbols/config:** static `command(Display*)`, flags like `-keeptty -novtswitch`, testing path via Xephyr.
- **Dependencies:** config (`X11.ServerPath`, args), `Display`/`Seat`, daemon test mode.
- **Integration role:** Fallback/alternate backend (`x11-user`) used for robustness when rootful paths fail.
- **Risks/study notes:** Backend lifecycle is logical only (no direct process handle); correctness depends on helper respecting generated command.

## FILE: `sources/desktop/sddm/src/daemon/XorgUserDisplayServer.h`
- **Purpose:** Declares x11-user backend and command generation API.
- **Important symbols/config:** `command(Display*)`, `setDisplayName`, lifecycle overrides.
- **Dependencies:** `DisplayServer`.
- **Integration role:** Companion type for x11-user mode integration in `Display`/`Greeter`.
- **Risks/study notes:** Interface symmetry with other backends can hide the fact that process ownership differs.

## FILE: `sources/desktop/sddm/src/daemon/config.h.in`
- **Purpose:** Template for compile-time constant `SDDM_INITIAL_VT`.
- **Important symbols/config:** `static const int SDDM_INITIAL_VT = @SDDM_INITIAL_VT@;`
- **Dependencies:** CMake `configure_file`.
- **Integration role:** Used in VT selection/fallback paths (`Display` logic).
- **Risks/study notes:** Misconfigured initial VT affects seat0 startup and tty recovery behavior.

