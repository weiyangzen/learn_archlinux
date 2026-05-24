# Research: sources/virtualization-containers/podman/pkg/pidhandle/pidhandle_linux_test.go

Source group: `group-034765-e5ea24330ef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/pkg/pidhandle/pidhandle.go`
- **Purpose**: Defines the cross-platform `PIDHandle` contract and the baseline non-pidfd implementation (`pidHandle`) for safe process targeting across PID reuse.
- **Important symbols/config**:
  - `PIDHandle` interface: `PID()`, `Close()`, `Kill(unix.Signal)`, `IsAlive()`, `String()`.
  - `noSuchProcessID = "no-proc"` sentinel.
  - `startTimePrefix = "start-time:"` serialized identity format.
  - `pidHandle{pid, pidData}` stores PID plus identity material.
- **Dependencies**:
  - `golang.org/x/sys/unix` for signals and `Kill`.
  - `github.com/shirou/gopsutil/v4/process` for `CreateTime()` identity check.
  - `logrus` for debug fallback logging.
- **Integration role**:
  - Common safety layer used when pidfd/path-handle mechanisms are unavailable.
  - Serialization via `String()` allows reconstructing a handle later (`NewPIDHandleFromString`) while attempting to keep identity stable.
- **Risks**:
  - If `CreateTime()` fails in `String()`, it returns `""` and degrades to raw PID behavior; PID reuse can then target the wrong process.
  - Start-time comparison is only as reliable as process metadata availability/race timing.
- **Study notes**:
  - `Kill(0)` is used as liveness probe with identity check.
  - `ESRCH` is normalized as “not alive / not same process.”

---

### FILE: `sources/virtualization-containers/podman/pkg/pidhandle/pidhandle_linux.go`
- **Purpose**: Linux specialization using `pidfd` and `name_to_handle_at` for stronger process identity guarantees than PID/start-time alone.
- **Important symbols/config**:
  - `pidfdHandle{pidfd, normalHandle}` combines strong fd-based path with fallback logic.
  - Mockable syscall vars: `pidfdOpen`, `newFileHandle`, `openByHandleAt`, `nameToHandleAt`, `pidfdSendSignal`.
  - `nameToHandlePrefix = "name-to-handle:"` serialized pidfd handle format.
- **Dependencies**:
  - `golang.org/x/sys/unix` for pidfd/file-handle syscalls and signals.
  - `os`, `hex`, `strconv`, `strings`, `fmt`, `logrus`.
- **Integration role**:
  - Primary Linux path for robust signaling/liveness checks (`PidfdSendSignal`) and cross-restart handle reconstruction from serialized fd-handle metadata.
  - Falls back to baseline `pidHandle` start-time logic when kernel features are unavailable.
- **Risks**:
  - `Close()` condition `if h.pidfd != 0` is suspicious:
    - `pidfd == -1` (fallback mode) will still call `close(-1)` and return error.
    - `pidfd == 0` (valid fd in edge cases) will not be closed.
  - Serialization/reconstruction depends on kernel support for `NameToHandleAt`/`OpenByHandleAt`; partial support downgrades safety.
  - Parsing of `pidData` is strict and can reject malformed persisted values (expected, but operationally relevant).
- **Study notes**:
  - Error mapping is intentional: `ENOSYS` fallback, `ESRCH`/`EINVAL` persisted as `no-proc`.
  - `ESTALE` on reopen is treated as process no longer matching original identity.

---

### FILE: `sources/virtualization-containers/podman/pkg/pidhandle/pidhandle_linux_test.go`
- **Purpose**: Unit tests for Linux-specific behavior, especially syscall-path selection, serialization formats, fallback logic, and error handling.
- **Important symbols/config**:
  - Monkeypatches syscall wrapper vars to simulate kernel/system responses.
  - Validates both prefixes: `nameToHandlePrefix` and `startTimePrefix`.
  - Exercises `NewPIDHandle`, `NewPIDHandleFromString`, `Kill`, `IsAlive`.
- **Dependencies**:
  - `testing`, `os`, `github.com/stretchr/testify/assert`, `golang.org/x/sys/unix`.
- **Integration role**:
  - Guards compatibility across kernels with and without pidfd/name_to_handle support.
  - Ensures persisted `pidData` round-trip behavior.
- **Risks/gaps**:
  - `defer h.Close()` errors are mostly ignored, so `Close()` edge-case regressions (e.g., `pidfd == -1`) may not fail tests.
  - Heavy mocking may miss some real kernel interaction subtleties.
- **Study notes**:
  - Good examples of expected downgrade behavior when features are unsupported.
  - `WrongPidData` table captures parser robustness expectations.

---

### FILE: `sources/virtualization-containers/podman/pkg/pidhandle/pidhandle_unix.go`
- **Purpose**: Non-Linux Unix constructor implementations that rely on baseline `pidHandle`.
- **Important symbols/config**:
  - Build tag: `!linux && !windows`.
  - `NewPIDHandle(pid)` initializes via `String()` to capture initial identity (`start-time` or `no-proc`/empty fallback).
  - `NewPIDHandleFromString(pid, pidData)` restores serialized state directly.
- **Dependencies**:
  - No additional imports; relies on types/logic from `pidhandle.go`.
- **Integration role**:
  - Provides portability for Unix platforms lacking Linux pidfd flow.
- **Risks**:
  - Inherits baseline limitations (notably fallback-to-empty identity on create-time failures).
- **Study notes**:
  - This file is intentionally thin; key behavior lives in shared `pidhandle.go`.

