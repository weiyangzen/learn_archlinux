# Research: sources/virtualization-containers/containerd/pkg/imageverifier/bindir/processes_windows.go

Source group: `group-028522-24d4d0847a89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/imageverifier/bindir/bindir.go`

- **Purpose**
  - Implements a `bindir`-based `imageverifier.ImageVerifier` that executes external verifier binaries from a configured directory and aggregates their allow/deny judgments.

- **Important symbols / configuration**
  - `Config`:
    - `BinDir`: directory scanned for verifiers (`os.ReadDir`, name-sorted).
    - `MaxVerifiers`: cap on number executed (`-1` means unlimited).
    - `PerVerifierTimeout`: per-binary timeout via `context.WithTimeout`.
  - `ImageVerifier.VerifyImage(...)`:
    - Missing/empty verifier dir is treated as **allow** with explanatory reason.
    - Executes verifiers sequentially; first non-zero exit code returns `OK=false`.
    - Success path concatenates per-verifier reasons.
  - `runVerifier(...)`:
    - Invokes binary with args `-name`, `-digest`, `-stdin-media-type`.
    - Sends full OCI descriptor JSON on stdin.
    - Captures stdout as reason (limited to `outputLimitBytes = 32KiB`).
    - Streams stderr lines to debug logs (also limited/truncated safely).
    - Uses custom pipes + deadlines to avoid parent hangs on timeout/truncation paths.

- **Dependencies**
  - Internal: `tomlext` duration conversion, `imageverifier` interface/judgement.
  - External: `github.com/containerd/log`, OCI descriptor type (`ocispec`), `os/exec`, `os.Pipe`, `io`, `bufio`, `encoding/json`.
  - Platform hook: `startProcess` / `process.cleanup` from OS-specific files.

- **Integration role**
  - Adapter layer between containerd image verification flow and arbitrary verifier executables.
  - Encodes contract for verifier binaries:
    - Input: descriptor JSON on stdin + image metadata args.
    - Output: exit code + stdout reason; stderr is diagnostic only.

- **Risks / edge cases**
  - Verifier execution order is filename-dependent; operational behavior can change with naming.
  - If stdout read fails, `reason` may be empty while exit code still drives decision.
  - Any runtime error starting/waiting verifier returns hard error (not deny), affecting caller behavior.
  - Truncation may hide full verifier output; only first 32KiB retained.
  - Sequential execution can increase latency with many verifiers.

- **Study notes**
  - `MaxVerifiers=0` effectively skips all verifiers and returns allow.
  - Asynchronous stdin write prevents blocking on large descriptors when child ignores stdin.
  - Explicit discard of remaining stdout/stderr avoids broken-pipe side effects.

---

## `sources/virtualization-containers/containerd/pkg/imageverifier/bindir/bindir_test.go`

- **Purpose**
  - End-to-end tests for verifier process orchestration, I/O contract, truncation, timeout, max-verifier limits, and failure modes.

- **Important symbols / configuration**
  - Helpers:
    - `buildGoVerifiers`: compiles test verifier programs dynamically.
    - `newBinDir`: copies selected binaries into temp dir with deterministic sorted names (`verifier-<i>`).
    - `exeIfWindows`: platform suffix handling.
  - Main suite `TestBinDirVerifyImage` covers:
    - Correct args/stdin JSON delivery.
    - Large stdout/stderr truncation behavior.
    - Missing/empty dir allow behavior.
    - `MaxVerifiers` semantics (`0`, positive values, `-1`).
    - Reject flow on non-zero exit.
    - Timeout behavior and child-process cleanup checks (`ps ax`/`tasklist`).
    - Exec failure (bad script).
    - Large descriptor > pipe buffer when verifier does not read stdin.

- **Dependencies**
  - `testing`, `os/exec`, `text/template`, `runtime`, `time`.
  - Assertions: `stretchr/testify/assert`, `require`.
  - Same core dependencies as production code (`tomlext`, `ocispec`, logging).

- **Integration role**
  - Serves as contract documentation for external verifier binary behavior and platform differences.
  - Validates that process lifecycle management prevents leaked child processes.

- **Risks / gaps**
  - Relies on local Go toolchain availability for building test fixtures.
  - Timeout expectations differ on Windows vs non-Windows, which can mask portability subtleties.
  - Uses process listing heuristics; zombie handling is explicitly a known limitation (`TODO` around subreaper).

- **Study notes**
  - Tests confirm verifier directory sorting materially defines execution order.
  - Confirms warning-only behavior for partial stdin write (broken pipe) when verifier ignores input.

---

## `sources/virtualization-containers/containerd/pkg/imageverifier/bindir/processes_unix.go`

- **Purpose**
  - Unix-specific process startup strategy ensuring timeout/cancel kills verifier and its descendants.

- **Important symbols / configuration**
  - `startProcess`:
    - Sets `SysProcAttr.Setpgid = true` to isolate verifier in its own process group.
    - Overrides `cmd.Cancel` to `kill(-pid, SIGKILL)` (negative PID => process group kill).
    - Starts command and returns lightweight `process` wrapper.
  - `process.cleanup`: no-op on Unix.

- **Dependencies**
  - `golang.org/x/sys/unix`, `os/exec`, `context`.

- **Integration role**
  - Platform implementation used by `bindir.go` to make cancellation robust for subprocess trees.

- **Risks / edge cases**
  - Uses forceful `SIGKILL`; no graceful shutdown phase for verifier.
  - Cleanup is empty; relies on OS/process semantics and caller `Wait` path.

- **Study notes**
  - Core design choice: process-group kill avoids accidentally terminating parent (`containerd`) while still reaping verifier children.

---

## `sources/virtualization-containers/containerd/pkg/imageverifier/bindir/processes_windows.go`

- **Purpose**
  - Windows-specific process containment using Job Objects so terminating/closing job kills verifier child processes.

- **Important symbols / configuration**
  - `process` tracks:
    - `jobHandle`, `processHandle`, and `cmd`.
  - `startProcess`:
    - `CreateJobObject`.
    - Configures `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`.
    - Starts verifier process.
    - Opens process handle with required rights.
    - Assigns process to job (`AssignProcessToJobObject`).
  - `cleanup`:
    - Closes job/process handles with error logging.

- **Dependencies**
  - `golang.org/x/sys/windows`, `unsafe`, containerd logging.

- **Integration role**
  - Windows counterpart to Unix process-group handling; enables whole-tree termination behavior under timeout/cancel.

- **Risks / edge cases**
  - Handle management errors can reduce cleanup guarantees.
  - Correct rights (`PROCESS_QUERY_INFORMATION|PROCESS_SET_QUOTA|PROCESS_TERMINATE`) are required; environment/policy constraints could break assignment.
  - More stateful than Unix path; failure paths depend on reliable `cleanup`.

- **Study notes**
  - Lifecycle safety hinges on `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`; closing job handle is a key termination mechanism.

