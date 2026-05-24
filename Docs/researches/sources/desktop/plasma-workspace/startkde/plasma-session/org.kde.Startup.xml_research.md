# Research: sources/desktop/plasma-workspace/startkde/plasma-session/org.kde.Startup.xml

Source group: `group-013155-35e3ec47135a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/startkde/plasma-session/CMakeLists.txt`
- **Purpose**: Defines build graph for `plasma_session` executable and related generated DBus bindings/adaptors.
- **Important symbols/config**:
  - `plasma_session_SRCS`: core source set.
  - `ecm_qt_declare_logging_category(...)`: generates `debug.h` category `org.kde.plasma.session`.
  - `qt_add_dbus_adaptor` for `org.kde.Startup.xml` against `Startup`.
  - `qt_generate_dbus_interface` + `qt_add_dbus_interface` for `kcminit` and `ksmserver`.
- **Dependencies**: `startplasma`, `KF6::KIOCore`, `KF6::KIOGui`, `PlasmaAutostart`, Qt DBus tooling, KDE ECM.
- **Integration role**: Connects startup/session orchestration code with DBus-facing APIs and installs runtime binary.
- **Risks**: Generated DBus interfaces depend on external headers/XML paths; path/layout changes can silently break build/gen steps.

## `sources/desktop/plasma-workspace/startkde/plasma-session/README`
- **Purpose**: Scope statement for `plasma-session`.
- **Key constraints**: Component should only handle executable startup + env setup, avoiding duplication with potential systemd unit implementations.
- **Integration role**: Architectural guardrail separating session boot logic from broader policy/feature logic.
- **Risk**: Scope drift in `startup.cpp` could reintroduce duplicated responsibilities with systemd/plasma startup stack.

## `sources/desktop/plasma-workspace/startkde/plasma-session/autostart.cpp`
- **Purpose**: Builds and schedules XDG autostart `.desktop` entries by phase and `X-KDE-autostart-after`-like dependency (`startAfter`).
- **Important symbols**:
  - `AutoStart::loadAutoStartList()`: scans `GenericConfigLocation/autostart`.
  - `PlasmaAutostart::autostarts("KDE", CheckAll)`: eligibility gate.
  - `m_startList`, `m_started`: pending list + dependency traversal memory.
  - `startService()`: phase-local selection algorithm (dependency-first, then independent, then fallback).
- **Dependencies**: Qt (`QDir`, `QStandardPaths`, containers), internal `PlasmaAutostart`.
- **Integration role**: Feeds `AutoStartAppsJob` in `startup.cpp` with service names to launch.
- **Risks**:
  - No cycle detection; dependency loops degrade to fallback “start something” behavior.
  - Name extraction strips extension/path only; collisions across same basename could affect `startAfter` matching.
  - Ordering relies on hash/list insertion patterns, not explicit stable sort.

## `sources/desktop/plasma-workspace/startkde/plasma-session/autostart.h`
- **Purpose**: Data model and API for autostart scheduling.
- **Important symbols**:
  - `AutoStartItem { name, service, startAfter, phase }`.
  - `AutoStart` lifecycle: `setPhase`, `startService`, `setPhaseDone`, `startList`.
- **Integration role**: Shared contract used by startup jobs; copied into per-phase job instances.
- **Risk**: Mutable phase state inside copied `AutoStart` objects can be subtle; correctness depends on per-job isolation assumptions.

## `sources/desktop/plasma-workspace/startkde/plasma-session/main.cpp`
- **Purpose**: Minimal entrypoint; creates `QCoreApplication`, instantiates `Startup`, runs event loop.
- **Integration role**: Hands off all control to `Startup` orchestration.
- **Risk**: No CLI handling here; behavior customization must come from downstream components/env.

## `sources/desktop/plasma-workspace/startkde/plasma-session/org.kde.Startup.xml`
- **Purpose**: DBus interface contract for `org.kde.Startup`.
- **Important symbols**: `updateLaunchEnv(string key, string value)` method.
- **Integration role**: Enables external components to mutate launch environment of the running session manager process.
- **Risk**: Unrestricted key/value surface (as defined here) could allow unsafe env mutation if caller access is not constrained elsewhere.

## `sources/desktop/plasma-workspace/startkde/plasma-session/sessiontrack.cpp`
- **Purpose**: Tracks spawned processes and enforces cleanup on session termination.
- **Important symbols**:
  - Registers `SIGTERM` via `SignalHandler`.
  - Removes finished processes from internal list.
  - Destructor termination strategy: `terminate()`, then `waitForFinished(500)`, then `kill()`.
  - `QEventLoopLocker` (declared in header) keeps app alive while tracker exists.
- **Dependencies**: Qt core/process/dbus includes, POSIX signals, internal `SignalHandler`.
- **Integration role**: Created at end of startup to own process shutdown semantics.
- **Risks**:
  - Fixed 500ms grace may be too short for clean shutdown.
  - Manual process lifetime management can leak/delete inconsistently if ownership assumptions change.

## `sources/desktop/plasma-workspace/startkde/plasma-session/sessiontrack.h`
- **Purpose**: Declares session process tracker object.
- **Important symbols**:
  - `SessionTrack(const QList<QProcess*>&)`.
  - `QEventLoopLocker m_lock`: prevents premature event-loop exit.
- **Integration role**: Glue between startup-launched detached processes and session exit semantics.
- **Risk**: Raw `QProcess*` container requires strict ownership discipline across `Startup` and tracker.

## `sources/desktop/plasma-workspace/startkde/plasma-session/signalhandler.cpp`
- **Purpose**: Bridges POSIX signals into Qt event loop notifications.
- **Important symbols**:
  - `socketpair` static fds.
  - static `signalHandler(int)` writes signal number to fd.
  - `QSocketNotifier` reads and emits `signalReceived(int)`.
  - singleton `SignalHandler::self()`.
- **Dependencies**: POSIX (`signal`, `socketpair`, `read/write/close`), Qt notifier/signals, logging category.
- **Integration role**: Infrastructure used by `SessionTrack` to react to `SIGTERM`.
- **Risks**:
  - Uses `signal()` API (not `sigaction`), with platform-specific semantics.
  - `read/write` return values are not checked; potential missed/partial signal transport edge cases.
  - Global static fd state makes reuse/testing harder.

## `sources/desktop/plasma-workspace/startkde/plasma-session/signalhandler.h`
- **Purpose**: Singleton interface for registering and receiving translated OS signals.
- **Important symbols**:
  - `addSignal(int)`, `signalReceived(int)`, static `signalFd[2]`.
- **Integration role**: Centralized mechanism for async-safe signal capture and Qt-thread delivery.
- **Risk**: Singleton/static design limits flexibility for multi-instance or isolated test scenarios.

## `sources/desktop/plasma-workspace/startkde/plasma-session/startup.cpp`
- **Purpose**: Core session boot orchestrator; sequences services/jobs across startup phases, DBus registration, session restore, and final cleanup wiring.
- **Important symbols/config**:
  - `Startup` constructor registers `/Startup` object + `org.kde.Startup` service.
  - Session-type branch:
    - X11: start configured WM (`KDEWM` or `KWIN_BIN`) optionally gated by DBus service registration.
    - Wayland: blocking `kwin_wayland_wrapper --xwayland`, optional `ksplashqml` from `ksplashrc`.
  - Job pipeline (`KJob` chain): `kcminit_startup` → `kded6` → WM (X11) → `ksmserver` → phase0 → phase1 → restore session → phase2.
  - Custom jobs: `SleepJob`, `KCMInitJob`, `RestoreSessionJob`, `AutoStartAppsJob`, `StartServiceJob`, `StartProcessJob`.
  - `finishStartup()`: startup sound, handoff to `SessionTrack`, `deleteLater`.
  - DBus slot `updateLaunchEnv()` uses `qputenv`.
- **Dependencies**: KDE Frameworks jobs/config/KIO/KService, Qt DBus/process/timer, generated DBus interfaces, `startplasma` helpers/constants.
- **Integration role**: Central coordinator connecting autostart policy, core plasma daemons, WM bring-up, and lifecycle management.
- **Risks**:
  - `AutoStartAppsJob::start()` launches all eligible apps in a tight loop without waiting for each launch result; may spike startup load.
  - `StartServiceJob` waits for DBus registration; services that start but never register can stall phase progression unless failure paths trigger.
  - `updateLaunchEnv` is global mutable state; late env changes may not affect already-started processes.
  - Mixed detached and owned process patterns increase lifecycle complexity.

## `sources/desktop/plasma-workspace/startkde/plasma-session/startup.h`
- **Purpose**: Declares startup orchestrator and supporting job classes.
- **Important symbols**:
  - `Startup::self()`, `startDetached(QProcess*)`, `updateLaunchEnv`.
  - Job classes encapsulating boot steps and wait semantics (`StartProcessJob` vs `StartServiceJob` distinction is key).
  - `m_processes` + `m_lock` for lifetime/session coupling.
- **Integration role**: Public/compile-time contract for the orchestration implemented in `startup.cpp` and DBus adaptor generation.
- **Risks**:
  - Contains unused-looking private `autoStart(int phase)` declaration (not visible in provided implementation), possible stale API residue.
  - Static singleton pointer requires strict creation ordering; constructor asserts on duplicate instance.

## Study notes
- This module is a **session bootstrap state machine over `KJob` chaining**, not a long-running feature daemon.
- DBus is both control plane (`org.kde.Startup`, `kcminit`, `ksmserver`) and readiness detection (`StartServiceJob`).
- `AutoStart` logic is phase-aware but intentionally lightweight; dependency semantics are best-effort rather than strongly validated DAG execution.
- Good follow-up reading (outside provided files): `plasmaautostart` parsing rules, generated `startupadaptor`, and startplasma helper library to fully map startup guarantees and failure behavior.

