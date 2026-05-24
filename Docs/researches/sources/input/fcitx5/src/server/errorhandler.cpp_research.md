# Research: sources/input/fcitx5/src/server/errorhandler.cpp

Source group: `group-022627-a00e7c0fd29f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/server/CMakeLists.txt`
- **Purpose**: Builds and installs the `fcitx5` server executable from `main.cpp` and `errorhandler.cpp`.
- **Important symbols/config**:
  - `add_executable(fcitx5 ...)`
  - Links required libs: `Fcitx5::Core`, `LibIntl::LibIntl`
  - Optional link gates:
    - `ENABLE_KEYBOARD` → link `keyboard`
    - `EXECINFO_FOUND` → link `Execinfo::Execinfo` (for backtrace support)
  - `HAVE_NO_DEPRECATED_DECLARATIONS` applies `-Wno-deprecated-declarations` only to `main.cpp`.
  - Install target: `${FCITX_INSTALL_BINDIR}`.
- **Dependencies**: CMake targets exported by Fcitx5 core, libintl, optional execinfo, optional keyboard addon target.
- **Integration role**: Central wiring point for server binary features at build time; compile/link options here directly control runtime capabilities in `main.cpp`/`errorhandler.cpp`.
- **Risks**:
  - Feature drift if `EXECINFO_FOUND`/`ENABLE_KEYBOARD` differs across environments.
  - Source-local warning suppression on `main.cpp` can hide relevant deprecation migration work.
- **Study notes**: Check top-level CMake where these cache/options are defined to understand feature matrix and platform behavior.

---

### `sources/input/fcitx5/src/server/errorhandler.cpp`
- **Purpose**: Installs process-wide POSIX signal handlers, forwards non-fatal signals through a self-pipe, and records crash diagnostics (signal/time/pid/backtrace).
- **Important symbols/config**:
  - `SetMyExceptionHandler(int pipeFd)`: initializes `signalPipe`, optional `crashlog`, installs handlers for many signals, prewarms `backtrace()` when available.
  - `OnException(int signo)`: special-cases `SIGCHLD`, writes crash info for fatal signals, emits backtrace under `EXECINFO_FOUND`, re-raises fatal signals with default handler.
  - `MinimalBuffer`, `BufferAppendUInt64`: minimal integer formatting avoiding heavier APIs.
  - `crashlog` path from `StandardPathsType::PkgConfig` + `"crash.log"`.
  - `SIGUNUSED` fallback defined as `32` in this file.
- **Dependencies**:
  - POSIX: `signal`, `raise`, `getpid`, `time`, `wait` headers.
  - Fcitx utils: `fs::safeWrite`, `fs::makePath`, `StandardPaths`, `UnixFD`.
  - Optional `execinfo.h` (`backtrace`, `backtrace_symbols_fd`) when `EXECINFO_FOUND`.
  - `config.h` for compile-time feature/version macros.
- **Integration role**: Bridges OS signals to the main event loop via self-pipe (`main.cpp` passes write end). Also provides postmortem diagnostics for severe faults.
- **Risks**:
  - Async-signal-safety: handler calls functions that may not be strictly signal-safe (`signal`, possibly parts of path/open helpers, `backtrace` family), which can be fragile in crash paths.
  - Global mutable state (`signalPipe`, `crashlog`) assumes one-time initialization and process-wide ownership.
  - Broad signal interception range (`SIGHUP` to `SIGUNUSED`) may catch signals with platform-specific semantics.
- **Study notes**:
  - Verify how `Instance` consumes bytes from signal pipe and maps `0` sentinel behavior.
  - Review portability implications of `execinfo` and signal-number iteration per platform/libc.

---

### `sources/input/fcitx5/src/server/errorhandler.h`
- **Purpose**: Public declaration for server-side signal handler setup API.
- **Important symbols/config**:
  - `void SetMyExceptionHandler(int pipeFd);`
  - Header-level `SIGUNUSED` fallback set to `29`.
- **Dependencies**: Minimal; only macro guard and namespace declaration.
- **Integration role**: Exposes initialization entrypoint used by `main.cpp`.
- **Risks**:
  - `SIGUNUSED` fallback differs from `errorhandler.cpp` (`29` vs `32`), which is a consistency hazard if fallback path is used.
- **Study notes**: Confirm whether system headers always define `SIGUNUSED`; if not, unify fallback value/source.

---

### `sources/input/fcitx5/src/server/main.cpp`
- **Purpose**: Entry point for the `fcitx5` server process lifecycle, including setup, instance execution, and restart behavior.
- **Important symbols/config**:
  - Security/setup: `umask(077)`, `StandardPath::global().syncUmask()`, `StandardPaths::global().syncUmask()`.
  - Signal bridge: `safePipe(selfPipe)` + `SetMyExceptionHandler(selfPipe[1])`.
  - Environment precondition: requires `HOME`.
  - Runtime core:
    - `Instance instance(argc, argv);`
    - `instance.setBinaryMode();`
    - `instance.setSignalPipe(selfPipe[0]);`
    - `instance.addonManager().registerDefaultLoader(&getStaticAddon());`
    - `instance.exec();`
  - Addon macros:
    - `FCITX_DEFINE_STATIC_ADDON_REGISTRY(getStaticAddon)`
    - optional `FCITX_IMPORT_ADDON_FACTORY(..., keyboard)` under `ENABLE_KEYBOARD`.
  - Restart logic:
    - Flatpak: `flatpak-spawn <bindir>/fcitx5 -rd`
    - Non-flatpak: `<bindir>/fcitx5 -r`
- **Dependencies**:
  - Fcitx utility/core headers (`Instance`, addon manager, env/process helpers, logging).
  - `errorhandler.h` for signal setup.
- **Integration role**: Top-level orchestration point connecting signal handling, addon registration, event loop execution, and self-restart mechanics.
- **Risks**:
  - Restart command assumes `flatpak-spawn` and resolved `fcitx5` path availability.
  - Self-pipe fd lifetime/closure is implicit; robustness depends on `Instance` ownership/cleanup conventions.
  - `HOME` hard requirement can fail in restricted service environments.
- **Study notes**:
  - Trace `Instance::setSignalPipe` and restart request flow to understand signal-to-shutdown/restart control path.
  - Confirm behavior difference between `-r` and `-rd` flags in downstream argument handling.

