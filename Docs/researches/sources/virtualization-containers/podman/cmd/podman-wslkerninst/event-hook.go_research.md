# Research: sources/virtualization-containers/podman/cmd/podman-wslkerninst/event-hook.go

Source group: `group-034562-36c40ac78f20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/cmd/podman-wslkerninst/event-hook.go`

### Purpose
Windows-only logging adapter that routes `logrus` entries into the Windows Event Log (`eventlog.Log`), with a custom text format.

### Important symbols / configuration
- `//go:build windows`: file is compiled only on Windows.
- `type EventLogHook struct { events *eventlog.Log }`: `logrus` hook target wrapper.
- `type LogFormat`: custom formatter carrying `name` (program/source label).
- `(*LogFormat).Format(...)`:
  - Emits lines like `"[LEVEL] <name>: <message> {k = v}..."`.
  - Includes `entry.Data` key/value fields.
- `NewEventHook(events, name)`:
  - Globally sets `logrus` formatter to `LogFormat`.
  - Returns hook bound to a Windows event log handle.
- `(*EventLogHook).Fire(...)`:
  - Converts entry to string via `entry.String()`.
  - Maps `logrus` levels to Windows event APIs and event IDs:
    - `Panic/Fatal/Error` -> `events.Error(...)`
    - `Warn` -> `events.Warning(...)`
    - `Info/Debug/Trace` -> `events.Info(...)`
- `Levels()` returns `logrus.AllLevels` (hook receives all levels).

### Dependencies
- `github.com/sirupsen/logrus`
- `golang.org/x/sys/windows/svc/eventlog`
- stdlib: `bytes`, `fmt`

### Integration role
Provides the logging bridge used by `main.go` (`setupLogging`) so installer status/errors become Windows Event Log entries rather than only console output.

### Risks
- `NewEventHook` mutates global `logrus` formatter; could affect other logging paths if reused.
- `entry.Data` iteration order is map-order (non-deterministic output ordering).
- Event ID mapping is fixed and somewhat coarse (`1000/1001/1002`), limiting diagnostics granularity.

### Study notes
- This is a minimal hook implementation: `Fire` + `Levels` satisfy `logrus.Hook`.
- Uses built formatter + `entry.String()` pipeline, so final event text depends on global formatter state.

---

## `sources/virtualization-containers/podman/cmd/podman-wslkerninst/main.go`

### Purpose
Windows-only helper executable that checks/install WSL kernel update for Podman machine setup, logs progress to Windows Event Log, and shows a warning dialog if installation fails.

### Important symbols / configuration
- `//go:build windows`: Windows-only binary behavior.
- Constants:
  - `MB_ICONWARNING`, `MB_OK`, `MB_DEFBUTTON1`: Win32 MessageBox flags.
  - `KernelWarning`: user-facing fallback guidance (`wsl --update`).
- `setupLogging(name)`:
  - Opens Windows event source `.NET Runtime`.
  - Attaches custom `EventLogHook`.
  - Sets `logrus` level to `Info`.
- `installWslKernel()`:
  - Calls `wutil.SilentExec("--update")`.
  - Retries up to 5 attempts with exponential backoff (`500ms` doubling).
  - Wraps final error with context.
- `warn(title, caption)`:
  - Calls `user32.dll` `MessageBoxW` via `syscall.NewLazyDLL`.
- `main()` flow:
  1. Initialize logging.
  2. If `wutil.IsWSLInstalled()` true, log and exit.
  3. Attempt install.
  4. On failure: log error + show warning popup.
  5. Log `"WSL Kernel update successful"`.

### Dependencies
- Internal Podman package: `go.podman.io/podman/v6/pkg/machine/wsl/wutil`
- Logging/eventing:
  - `github.com/sirupsen/logrus`
  - `golang.org/x/sys/windows/svc/eventlog`
- stdlib: `fmt`, `os`, `path`, `syscall`, `time`, `unsafe`

### Integration role
Acts as setup-time remediation utility in Podman’s Windows/WSL flow: detects missing WSL kernel state, attempts silent update, and provides both machine-readable (Event Log) and user-visible (MessageBox) failure reporting.

### Risks
- `setupLogging` error is ignored in `main` (`_, _ = setupLogging(...)`), so logging backend failures are silent.
- Success log is unconditional at end of `main`; after failure path it still logs `"WSL Kernel update successful"` (potentially misleading).
- `MessageBoxW` string conversion errors are ignored (`UTF16PtrFromString` second return discarded).
- Uses `.NET Runtime` event source; operational dependency on availability/permissions of that source.

### Study notes
- Retry comments imply known transient failure/race conditions during installer activity.
- `wutil.IsWSLInstalled()` naming suggests state check may cover kernel/install readiness, but exact semantics are in `wutil` (worth tracing next).

