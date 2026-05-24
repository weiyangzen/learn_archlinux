# Research: sources/desktop/plasma-workspace/startkde/plasma-shutdown/org.kde.Shutdown.xml

Source group: `group-013157-ad22a644e15e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/startkde/plasma-shutdown/CMakeLists.txt`
- **Purpose:** Build and install the `plasma-shutdown` helper, generate its DBus bindings/adaptor, and register a DBus service file.
- **Important symbols/config:**
  - `plasma_shutdown_SRCS` defines compilation units (`main.cpp`, `shutdown.cpp`) plus generated DBus code.
  - `configure_file(config.h.cmake .../config.h)` injects install-path constants at build time.
  - `ecm_qt_declare_logging_category(... IDENTIFIER PLASMA_SESSION ...)` creates logging category glue.
  - `qt_add_dbus_adaptor/interface` generate C++ from `org.kde.Shutdown.xml` and KSMServer/KWin XMLs.
- **Dependencies:** `Qt::Core`, `Qt::DBus`, `KF6::ConfigCore`, `PW::KWorkspace`, KDE ECM/DBus tooling.
- **Integration role:** Publishes executable + DBus service `org.kde.Shutdown`, making shutdown/logout actions callable over session bus.
- **Risks:** Build tightly depends on relative XML paths (`../../ksmserver/...`), so tree layout changes can break generation.
- **Study notes:** This file is the source of truth for generated DBus classes (`shutdown_interface`, `ksmserver_interface`, `kwin_interface`).

### `sources/desktop/plasma-workspace/startkde/plasma-shutdown/config.h.cmake`
- **Purpose:** Template for compile-time constant(s) used by runtime code.
- **Important symbols/config:**
  - `PLASMA_FALLBACK_SESSION_SAVE_BIN` -> `${CMAKE_INSTALL_FULL_LIBEXECDIR}/plasma-fallback-session-save`.
- **Dependencies:** CMake install dir variables.
- **Integration role:** Provides absolute path used by `shutdown.cpp` when saving fallback session state.
- **Risks:** If install layout/package changes and this binary is missing, session-save fallback silently degrades (only warning logged).
- **Study notes:** No logic; only path injection.

### `sources/desktop/plasma-workspace/startkde/plasma-shutdown/main.cpp`
- **Purpose:** Minimal process entrypoint for DBus shutdown service.
- **Important symbols/config:** Instantiates `QCoreApplication`, creates `Shutdown`, enters event loop via `app.exec()`.
- **Dependencies:** `Shutdown` class, Qt Core event loop.
- **Integration role:** Keeps a long-lived headless daemon process alive to serve DBus methods.
- **Risks:** None significant in this unit; behavior is delegated entirely to `Shutdown`.
- **Study notes:** Lifetime pattern (`new Shutdown(&app)`) ties service object to app object for cleanup.

### `sources/desktop/plasma-workspace/startkde/plasma-shutdown/org.kde.Shutdown.xml`
- **Purpose:** DBus interface contract exposed as `org.kde.Shutdown`.
- **Important symbols/config:** Methods: `logout`, `logoutAndShutdown`, `logoutAndReboot`, `saveSession`.
- **Dependencies:** Qt DBus codegen consumes this XML.
- **Integration role:** Defines public API clients call; adaptor/interface code is generated from this.
- **Risks:** No args/return values means limited error signaling to callers.
- **Study notes:** Method naming maps directly to `Shutdown` member methods.

### `sources/desktop/plasma-workspace/startkde/plasma-shutdown/shutdown.cpp`
- **Purpose:** Core logout/shutdown orchestration across KSMServer, KWin, systemd session, and fallback scripts.
- **Important symbols/config:**
  - Constructor registers DBus object `/Shutdown` and service `org.kde.Shutdown`.
  - `startLogout(KWorkSpace::ShutdownType)` calls `org.kde.ksmserver` `closeSession()` asynchronously with effectively infinite timeout.
  - `saveSession()` checks `ksmserverrc` `General/loginMode`; conditionally triggers KSMServer save + fallback saver binary.
  - `ksmServerComplete()` optionally runs fallback saver, then asks KWin `/Session` `closeWaylandWindows()`.
  - `usingSystemdManagedSession()` probes `org.freedesktop.systemd1` (`GetUnit`, `ActiveState`) for `plasma-workspace.target`.
  - `logoutComplete()` runs shutdown scripts, then either `StopUnit(graphical-session.target)` (systemd path) or quits ksmserver+kwin directly; finally performs reboot/halt via `SessionBackend`.
  - `runShutdownScripts()` executes files in `plasma-workspace/shutdown` config dirs, skipping common backup/temp patterns.
- **Dependencies:** Qt DBus/Core/Process/Paths, generated DBus interfaces for KSMServer/KWin, KDE config (`KSharedConfig/KConfigGroup`), `SessionBackend`, compile-time `PLASMA_FALLBACK_SESSION_SAVE_BIN`.
- **Integration role:** Central bridge between user-facing DBus API and actual session termination/reboot behavior in Plasma.
- **Risks:**
  - Uses very long/infinite DBus timeouts and one synchronous wait (`kwinInterface.quit().waitForFinished()`), which can stall flow if services misbehave.
  - Many DBus calls are fire-and-forget or weakly checked; failures can leave partial logout state.
  - Shutdown script execution runs all files found (no permission/ownership policy enforcement beyond name filters).
  - Behavior depends on mutable external config (`ksmserverrc loginMode`) and external binaries.
- **Study notes:** Control flow is staged: `startLogout` → `ksmServerComplete` → `logoutComplete`; cancellation paths call `resetLogout()` and clear `m_shutdownType`.

### `sources/desktop/plasma-workspace/startkde/plasma-shutdown/shutdown.h`
- **Purpose:** Declares `Shutdown` QObject API and internal state/methods.
- **Important symbols/config:**
  - Public callable methods align with DBus methods: `logout`, `logoutAndShutdown`, `logoutAndReboot`, `saveSession`.
  - Slots: `logoutCancelled`, `logoutComplete`, `ksmServerComplete`.
  - Internal helpers: `startLogout`, `runShutdownScripts`, `usingSystemdManagedSession`.
  - State: `KWorkSpace::ShutdownType m_shutdownType`.
- **Dependencies:** Qt object system (`Q_OBJECT`), `kworkspace.h` shutdown enum.
- **Integration role:** Contract for adaptor exposure and orchestration implementation in `shutdown.cpp`.
- **Risks:** `m_shutdownType` has no in-class initializer; correctness relies on methods setting it before use.
- **Study notes:** Class is intentionally small; most complexity is in async DBus choreography in the `.cpp`.

