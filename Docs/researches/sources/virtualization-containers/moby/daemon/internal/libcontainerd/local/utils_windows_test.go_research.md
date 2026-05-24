# Research: sources/virtualization-containers/moby/daemon/internal/libcontainerd/local/utils_windows_test.go

Source group: `group-032464-e2121ca285a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `local_windows.go`
**Purpose**
Implements the Windows-specific in-proc libcontainerd backend for Docker/Moby using HCS v1 (`hcsshim`): container creation, task/exec lifecycle, stats, pause/resume, kill/delete, and event emission to daemon backend.

**Important symbols / configuration**
- `type client`, `type container`, `type task`, `type process`: core state model.
- Locking invariant: `process.mu` must be locked before `container.mu` to avoid deadlocks.
- `container.ociSpec == nil` marks restored containers that cannot be started.
- `defaultOwner = "docker"` passed to HCS.
- `createWindows`: builds `hcsshim.ContainerConfig` from OCI Windows spec.
- Spec validation:
  - Rejects Linux spec on Windows.
  - Requires `spec.Windows.LayerFolders` length >= 2.
  - Hyper-V: forbids explicit `UtilityVMPath`, discovers `UtilityVM` layer, requires empty `Root.Path`.
  - Process isolation: `Root.Path` must match volume GUID format.
  - Rejects `Root.Readonly`.
  - Mount `Type` must be empty; named pipes detected via `\\.\pipe\`.
  - Device assignment allowed only for non-Hyper-V and only `class`/`vpci-class-guid`.
- Resource mapping:
  - CPU count clamped to `runtime.NumCPU()`.
  - CPU shares/maximum and memory limit mapped to HCS fields.
  - Storage IOPS/BPS mapped if set.
- Process launch:
  - `NewTask` for init process, `Exec` for extra processes.
  - Command setup via `setCommandLineAndArgs` + `escapeArgs(windows.EscapeArg)`.
  - Environment via `setupEnvironmentVariables`.
- Lifecycle/event sequencing:
  - Uses `eventQ.Append` to serialize per-container events.
  - Sends create/start/exec/exit/pause/resume events to `backend.ProcessEvent`.
  - `reap()` waits, captures exit code/time, closes HCS process, publishes exit.
- Delete/stop behavior:
  - `Kill(SIGKILL)` uses HCS `Terminate`; others use `Shutdown`.
  - `shutdownContainer` falls back to `terminateContainer` on failure/pending.
  - `ForceDelete` kill-waits-delete flow.

**Dependencies**
- External: `github.com/Microsoft/hcsshim`, `containerd` client/cio/status types, `google.golang.org/protobuf/types/known/timestamppb`, `x/sys/windows`.
- Internal: libcontainerd backend/types, event queue, moby errdefs, logging.

**Integration role**
Bridges Docker daemon’s libcontainerd abstraction to Windows HCS primitives, normalizing OCI input into HCS config and translating runtime state transitions into daemon-consumable events.

**Risks / edge cases**
- Race-prone lifecycle surfaces are mutex-protected but complex (`task` identity, nilled `hcsProcess`, async reap).
- Event ordering correctness depends on `eventQ` and deferred goroutine timing.
- `LoadContainer` always terminates opened container (restore semantics are destructive by design here).
- Exit code fallback to `-1` on HCS read/close errors may obscure true process status.
- Parsing/validation is strict; malformed Windows OCI fields fail early.

**Study notes**
- Focus first on `createWindows`, `NewTask`, `Exec`, `reap`, `Delete`.
- Trace lock ownership and `waitCh` synchronization; they define safe state transitions.
- Compare `Pause/Resume` behavior: only Hyper-V supported.
- `Summary()` is Windows-specific support path for `docker top`.

---

## `process_windows.go`
**Purpose**
Provides small IO adapters around HCS process pipes for reliable stream closure semantics.

**Important symbols / configuration**
- `autoClosingReader.Read`: closes underlying `ReadCloser` once any read error occurs.
- `createStdInCloser(pipe, process)`: wrapper that closes pipe, then calls `process.CloseStdin()`, suppressing expected shutdown-related HCS errors (`IsNotExist`, `IsAlreadyClosed`, invalid state).

**Dependencies**
- `hcsshim` for process/error classification.
- `moby/pkg/ioutils` for write-closer wrapper utility.

**Integration role**
Used by `newIOFromProcess` in `local_windows.go` to ensure stdin/stdout/stderr behave safely during process teardown and container shutdown races.

**Risks / edge cases**
- Error filtering is intentionally permissive; unexpected HCS error types still propagate.
- Auto-close on read error assumes EOF/error boundary is the right cleanup trigger.

**Study notes**
- This file is critical for avoiding leaked handles and noisy errors during abrupt container stop/terminate flows.

---

## `utils_windows.go`
**Purpose**
Converts OCI-style env list (`[]string{"k=v"}`) to HCS-required `map[string]string`.

**Important symbols / configuration**
- `setupEnvironmentVariables(a []string) map[string]string`.
- Uses `strings.Cut(s, "=")`:
  - Keeps only entries containing `=`.
  - Splits on first `=`, preserving remaining value content.

**Dependencies**
- Standard library `strings`.

**Integration role**
Called from both `NewTask` and `Exec` when populating `hcsshim.ProcessConfig.Environment`.

**Risks / edge cases**
- Silently drops malformed env entries lacking `=`.
- Duplicate keys overwrite previous values (last one wins).

**Study notes**
- Behavior is simple but important for command reproducibility inside container exec/init process creation.

---

## `utils_windows_test.go`
**Purpose**
Unit test validating Windows env parsing behavior.

**Important symbols / configuration**
- `TestEnvironmentParsing` checks:
  - Standard key/value parsing (`foo=bar`).
  - Multiple vars.
  - First-`=` split behavior (`a=b=c` -> `a: b=c`).

**Dependencies**
- Go `testing` package.
- `setupEnvironmentVariables`.

**Integration role**
Regression guard for env handling relied on by process/task launch paths.

**Risks / edge cases**
- Test does not cover malformed entries without `=`, empty keys/values, or duplicate keys.

**Study notes**
- Good candidate for extension if env-parsing semantics change or stricter validation is introduced.

