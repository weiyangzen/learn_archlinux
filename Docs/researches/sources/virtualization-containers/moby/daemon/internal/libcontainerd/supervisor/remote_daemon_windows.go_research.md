# Research: sources/virtualization-containers/moby/daemon/internal/libcontainerd/supervisor/remote_daemon_windows.go

Source group: `group-032468-50589905e249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/supervisor/remote_daemon.go`
- **Purpose:** Core cross-platform supervisor for launching, health-checking, restarting, and stopping a managed `containerd` daemon process.
- **Important symbols/config:** `remote` (state + config + lifecycle channels), `Start`, `monitorDaemon`, `startContainerd`, `WaitTimeout`; startup/health/shutdown constants (`startupTimeout`, `healthCheckTimeout`, `shutdownTimeout`, `maxConnectionRetryCount`); generated config/pid files (`containerd.toml`, `containerd.pid`).
- **Dependencies:** containerd client/config/defaults/dialer, gRPC interceptors (`buildkit/grpcerrors`), `pidfile`, `process`, TOML encoder, OS process APIs (`exec`, `runtime.LockOSThread`, env filtering).
- **Integration role:** Bridges dockerd/libcontainerd to a locally supervised containerd instance: writes runtime config, starts daemon, verifies serving status via containerd API, and performs restart logic on failure.
- **Risks:** stale pidfile can attach to wrong process if PID reused; restart loop/backoff is simple and may flap under persistent failures; socket cleanup (`os.RemoveAll`) errors are only logged; `cmd.Env` rebuild drops `NOTIFY_SOCKET` intentionally but may hide env-related issues; correctness depends on channel lifecycle (`daemonStartCh`, `daemonWaitCh`, `daemonStopCh`) and thread-lock behavior for Linux `Pdeathsig`.
- **Study notes:** Trace callers of `Start(...opts)` to see which options are active in production; inspect how context cancellation is driven during dockerd shutdown; compare with containerd upgrade/migration codepaths that may interact with existing pid/socket files.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/supervisor/remote_daemon_linux.go`
- **Purpose:** Linux-specific daemon naming, socket paths, and stop/kill/cleanup behavior.
- **Important symbols/config:** `binaryName="containerd"`, unix socket files, `stopDaemon` (`SIGTERM` then timeout then `SIGKILL`), `killDaemon` (`SIGUSR1` for stack dump hint, then hard kill), `platformCleanup` removes socket path.
- **Dependencies:** `syscall`, `time`, `process.Alive`/`process.Kill`, filesystem path utilities.
- **Integration role:** Provides OS-specific implementations used by shared supervisor loop (`monitorDaemon`) for lifecycle enforcement.
- **Risks:** signal errors are mostly ignored; PID reuse race is possible when checking/alive+signaling; forced kill after fixed 15s may truncate in-flight cleanup.
- **Study notes:** Validate expected `SIGUSR1` diagnostics in containerd builds used by this repo; check whether shutdown timeout should be configurable.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/supervisor/remote_daemon_options.go`
- **Purpose:** Option layer (`DaemonOpt`) for mutating supervisor/containerd startup config before daemon launch.
- **Important symbols/config:** `WithLogLevel`, `WithLogFormat`, `WithCRIDisabled`, `WithDetectLocalBinary`; special-case drops `"info"` level to empty default; CRI disable plugin key is hardcoded (`io.containerd.grpc.v1.cri`).
- **Dependencies:** `os.Executable`, `os.Stat`, `filepath`, containerd log format type, wrapped errors.
- **Integration role:** Allows dockerd startup wiring to tailor embedded containerd behavior without changing supervisor core.
- **Risks:** local-binary detection trusts neighbor binary path and only checks existence/type (not permissions/version); plugin ID string drift would silently break CRI disable intent.
- **Study notes:** Find where these opts are assembled to understand default runtime posture (CRI on/off, log format/level, local binary override usage).

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/supervisor/remote_daemon_windows.go`
- **Purpose:** Windows-specific daemon binary/address constants and lifecycle actions.
- **Important symbols/config:** `binaryName="containerd.exe"`, named pipe addresses (`\\.\pipe\...`), `stopDaemon` (find process -> kill -> wait), `killDaemon` hard kill, `platformCleanup` no-op.
- **Dependencies:** `os.FindProcess`/`Process.Kill`/`Wait`, shared `process.Kill` helper.
- **Integration role:** Implements platform hooks consumed by shared supervisor code for Windows daemon management.
- **Risks:** no graceful termination equivalent (immediate kill) can increase abrupt shutdown side effects; cleanup no-op means shared code must tolerate stale/non-filesystem endpoints.
- **Study notes:** Review Windows-specific behavior of `os.RemoveAll` on pipe-style addresses in shared loop logs; confirm whether service-mode containerd needs different stop semantics.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/supervisor/utils_linux.go`
- **Purpose:** Linux process attribute setup for spawned containerd.
- **Important symbols/config:** `containerdSysProcAttr` returns `Setsid: true` and `Pdeathsig: SIGKILL`.
- **Dependencies:** `syscall.SysProcAttr`.
- **Integration role:** Ensures child process is session-isolated and tied to parent-thread death semantics, matching the thread-locking logic in startup path.
- **Risks:** `Pdeathsig` behavior is subtle and thread-lifetime dependent; incorrect goroutine/thread handling can kill child unexpectedly.
- **Study notes:** Keep this file mentally paired with `startContainerd`’s `runtime.LockOSThread` block; changes in one require reviewing the other.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/supervisor/utils_windows.go`
- **Purpose:** Windows process attribute hook for containerd spawn.
- **Important symbols/config:** `containerdSysProcAttr` returns `nil`.
- **Dependencies:** `syscall` type reference only.
- **Integration role:** Satisfies shared startup API with no extra Windows process attributes.
- **Risks:** no explicit creation flags/job-object constraints here; behavior relies on defaults and external process management.
- **Study notes:** If Windows lifecycle issues appear, this is a likely extension point for adding process-group/job controls.

