# Research: sources/virtualization-containers/moby/daemon/logger/etwlogs/etwlogs_windows.go

Source group: `group-032607-7303cc4deb62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/logger/etwlogs/etwlogs_windows.go`

### Purpose
Implements the Windows-only `etwlogs` Docker/Moby log driver that forwards each container log line to ETW (Event Tracing for Windows) using provider GUID `a3693192-9ed6-46d2-a981-f8226c8363bd`.

### Important symbols / configuration
- `type etwLogs`: per-container logger metadata (`containerName`, `imageName`, `containerID`, `imageID`).
- `const name = "etwlogs"`: driver registration key.
- Win32 bindings via `x/sys/windows`:
  - `EventRegister`, `EventWriteString`, `EventUnregister` loaded from `Advapi32.dll`.
- Global provider lifecycle state:
  - `providerHandle`, `refCount`, `mu`.
- `New(info logger.Info)`: registers ETW provider (ref-counted), returns logger instance.
- `Log(msg *logger.Message)`: formats enriched message and sends through `EventWriteString`.
- `Close()`: decrements refcount and conditionally unregisters provider.
- `createLogMessage(...)`: flattened key/value string including container/image IDs and source/log payload.
- `callEventRegister()`: hardcoded provider GUID registration.
- `callEventWriteString(message string)`: UTF-16 conversion + ETW write.
- `callEventUnregister()`: unregister syscall wrapper.

### Dependencies
- `github.com/moby/moby/v2/daemon/logger`: logger interfaces/types, message lifecycle (`logger.PutMessage`).
- `github.com/containerd/log`: emits internal driver errors/debug logs.
- `golang.org/x/sys/windows`: Win32 GUID/handle/UTF16/syscall interop.
- `unsafe`: pointer marshaling for Win32 calls.

### Integration role
Acts as an adapter between Moby’s logging framework and Windows ETW. It allows external ETW consumers (`logman`, `tracerpt`, custom listeners) to observe container logs with basic container context.

### Risks / edge cases
- Concurrency: `Log()` reads `providerHandle` without lock while `Close()` may unregister/reset it; potential race window.
- Refcount safety: repeated or mismatched `Close()` calls could drive `refCount` down unexpectedly (no lower-bound guard).
- Unregister failure is intentionally ignored; can leave provider state inconsistent but keeps runtime logging path from hard-failing close.
- Message format is plain string, not structured ETW schema; downstream parsing is brittle.
- Potentially sensitive IDs/names/log content are emitted to ETW; depends on host ETW access controls.

### Study notes
- Compare this with other Moby log drivers for lifecycle/thread-safety patterns.
- Verify how `logger.Message.Line` is typed/encoded in caller path; this influences ETW payload fidelity.
- If extending: consider structured ETW events (not just `EventWriteString`) and tighter synchronization around provider handle usage.

---

## FILE: `sources/virtualization-containers/moby/daemon/logger/etwlogs/register.go`

### Purpose
Registers `etwlogs` with the Moby logger registry during package init on Windows builds.

### Important symbols / configuration
- `//go:build windows`: file only compiled on Windows.
- `init()`: `logger.RegisterLogDriver(name, New)`; panics on registration error.

### Dependencies
- `github.com/moby/moby/v2/daemon/logger`: global log-driver registration API.

### Integration role
Bootstraps discoverability so daemon config can select `etwlogs` by name and instantiate via `New`.

### Risks / edge cases
- `panic` in `init()` makes registration failures fatal at process startup (intentional but high impact).
- Compile-time OS gating means no-op on non-Windows platforms, preventing accidental cross-platform linkage.

### Study notes
- Registration is minimal and conventional for Moby drivers; behavior is fully dependent on `etwlogs_windows.go` implementation correctness.

