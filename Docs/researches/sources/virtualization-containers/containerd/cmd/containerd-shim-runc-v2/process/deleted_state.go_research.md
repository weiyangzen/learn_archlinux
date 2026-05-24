# Research: sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/deleted_state.go

Source group: `group-028315-e022dc6d10df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/deleted_state.go`
- **Purpose:** Terminal state implementation for both init and exec process state machines on non-Windows builds.
- **Important symbols/config:** `deletedState` methods reject all mutating actions; `Delete`/`Kill` wrap with `errdefs.ErrNotFound`; `Status` returns `"stopped"`.
- **Dependencies:** `errdefs`, `console.WinSize`, protobuf `Any`, standard `errors`/`fmt`.
- **Integration role:** Shared sink state used by `init_state.go` and `exec_state.go` transitions (`... -> deleted`).
- **Risks:** Behavior intentionally lossy: once deleted, only generic errors are exposed; callers must rely on `ErrNotFound` classification rather than rich context.
- **Study notes:** Confirm higher layers depend on `"stopped"` for deleted tasks and not a distinct `"deleted"` status string.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/exec.go`
- **Purpose:** Concrete implementation of an exec’d process lifecycle (start/kill/wait/delete/stdio/console).
- **Important symbols/config:** `execProcess`, `execState`, `waitBlock`, `safePid`, `wg`; `start()` uses `runc.ExecOpts` + pidfile + optional console socket; 30s IO/console setup timeout; `delete()` drains IO with `waitTimeout(...,10s)`.
- **Dependencies:** `go-runc`, `unix.Kill`, `fifo`, `stdio.Platform` via parent `Init`, `errdefs`, `specs.Process`.
- **Integration role:** Child process object created by `Init.exec`; delegates state transitions to `exec_state.go`; status is overridden by parent container paused/pausing state.
- **Risks:** `close(e.waitBlock)` in both `start()` error path and `setExited()` can panic if both happen; lifecycle correctness depends on external sequencing/reaper behavior. Also kill semantics rely on string/time checks for “already finished”.
- **Study notes:** Trace reaper/event path to verify single-close guarantee for `waitBlock` under exec start failures and exit races.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/exec_state.go`
- **Purpose:** State machine for exec processes (`created`, `running`, `stopped`, `deleted`).
- **Important symbols/config:** `execState` interface; per-state structs with `transition(name)` guards; `SetExited` triggers transition to stopped.
- **Dependencies:** `console.WinSize`, shared `deletedState`, helper `stateName`.
- **Integration role:** Enforces legal operations in `execProcess` by routing calls to state-specific behavior (`start/delete/kill/resize/status`).
- **Risks:** Invalid transition causes panic path indirectly via `SetExited` (`panic(err)`), so type/transition drift is fatal rather than recoverable.
- **Study notes:** Compare with `init_state.go` for intentional differences (no pause/resume/checkpoint/exec-on-paused support for exec processes).

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/init.go`
- **Purpose:** Core container init process implementation (create/start/kill/pause/resume/checkpoint/update/exec/delete/wait).
- **Important symbols/config:** `Init` struct fields (`runtime`, `Platform`, IO ownership IDs, checkpoint flags, `pausing` atomic); `NewRunc`; `Create` with terminal/non-terminal IO paths; checkpointed create defers to `createdCheckpointState`; `runtimeError` enriches OCI errors from runtime log.
- **Dependencies:** `go-runc`, containerd `mount`, `fifo`, `stdio`, protobuf `Any`, OCI `specs`, `unix`, shared IO/util helpers.
- **Integration role:** Parent process abstraction used by shim task service; spawns `execProcess` children and owns container-wide state and cleanup.
- **Risks:** `waitBlock` close occurs in `setExited`; as with exec path, duplicated close from multiple callers would panic if invariants break. Delete tolerates runtime “does not exist” via string matching (fragile to message changes).
- **Study notes:** Review callers that invoke `SetExited`/`Delete` to verify close-once and cleanup ordering across checkpoint and abnormal runtime exits.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/init_state.go`
- **Purpose:** State machine for init/container lifecycle including checkpoint-restore and paused state handling.
- **Important symbols/config:** `initState` interface and states `created`, `createdCheckpoint`, `running`, `paused`, `stopped`, `deleted`; `runningState.Pause` toggles `pausing` atomic around runtime pause; `pausedState.SetExited` tries runtime resume before transitioning stopped.
- **Dependencies:** protobuf `Any`, `go-runc`, shared `deletedState`, shared helpers/logging.
- **Integration role:** Guards legal task operations and maps lifecycle transitions to runtime calls; provides policy decisions (e.g., no exec in paused/stopped/checkpoint-created states).
- **Risks:** Transition failures in `SetExited` panic; paused-exit path logs resume failure but still transitions, potentially masking runtime/control-plane divergence.
- **Study notes:** Validate why `createdCheckpointState.Exec` is disallowed while normal `createdState` allows `Exec` creation (likely restore semantics constraint).

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/io.go`
- **Purpose:** IO plumbing for processes, including fifo/file/null modes and pluggable binary logger backends.
- **Important symbols/config:** `processIO`, `createIO`, `copyPipes`, `NewBinaryIO`, `binaryIO.cancel`; schemes: `fifo`, `binary`, `binary-v2`, `file`; `binary-v2` requires readiness byte on fd 5; `binaryIOProcTermTimeout=12s`.
- **Dependencies:** containerd `fifo`, `namespaces`, `stdio`, `go-runc`; OS pipes/process signaling; shared `withConditionalIO`.
- **Integration role:** Used by both init and exec create/start flows to connect shim/runtime pipes to target sinks and external logger processes.
- **Risks:** Scheme parsing treats URI query keys as args (see `NewBinaryCmd`) which is unconventional; readiness protocol mismatch in logging binaries causes startup failure; shutdown depends on SIGTERM/timeout/kill path.
- **Study notes:** Confirm expected URI format docs for `binary`/`binary-v2` and whether argument encoding constraints are intentional.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/io_test.go`
- **Purpose:** Linux tests for `NewBinaryIO` readiness and file-descriptor cleanup behavior.
- **Important symbols/config:** `TestNewBinaryIO*` variants cover normal binary, `binary-v2` ready success, `binary-v2` missing-ready failure, invalid binary cleanup; `descriptorCount()` excludes pidfds for Go 1.23+ compatibility.
- **Dependencies:** `namespaces.WithNamespace`, `/proc/self/fd`, shell utilities (`/bin/sh`, `/bin/echo`, `/bin/true`).
- **Integration role:** Regression guard for resource leaks and handshake semantics in pluggable logging backend.
- **Risks:** FD-count assertions are environment-sensitive; assumes one descriptor remains open from logger side in success cases.
- **Study notes:** If CI flakiness appears, inspect kernel/go-runtime pidfd behavior and spawned process timing around `Close()`.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/io_util.go`
- **Purpose:** Small helpers for binary logger command construction and file cleanup.
- **Important symbols/config:** `NewBinaryCmd` maps URI query entries to positional args (`key`, optional first value), sets `CONTAINER_ID` and `CONTAINER_NAMESPACE`; `CloseFiles` best-effort closes.
- **Dependencies:** `net/url`, `os/exec`, `os`.
- **Integration role:** Called by `NewBinaryIO` to launch custom logging binaries with container context env vars.
- **Risks:** Query map iteration order is not deterministic, so arg order can vary; only first value per key is used.
- **Study notes:** Verify downstream logger binaries tolerate unordered args and single-value truncation.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/process.go`
- **Purpose:** Defines the package-level `Process` interface consumed by shim logic.
- **Important symbols/config:** Lifecycle methods (`Start`, `Kill`, `Delete`, `Wait`, `SetExited`), IO exposure (`Stdin`, `Stdio`), status/exit getters.
- **Dependencies:** `context`, `time`, `io`, containerd `stdio`, `console`.
- **Integration role:** Common contract implemented by `Init` and `execProcess`, enabling uniform handling of init and exec tasks.
- **Risks:** Interface includes mutating `SetExited`, so external misuse can violate state invariants if not restricted by caller discipline.
- **Study notes:** Track where `Process` is stored as interface to ensure only trusted lifecycle owners call mutation methods.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/types.go`
- **Purpose:** Transport/config structs for create/exec/checkpoint flows.
- **Important symbols/config:** `CreateConfig`, `ExecConfig`, `CheckpointConfig`, `Mount`; protobuf `Any` carries runtime-specific options and exec spec payload.
- **Dependencies:** protobuf types package.
- **Integration role:** Input boundary types used by shim/task RPC handlers and consumed by `Init` methods/state transitions.
- **Risks:** Opaque `Any` payloads defer validation until deep in lifecycle methods (`json.Unmarshal`), producing late runtime errors.
- **Study notes:** Identify upstream validation layers to reduce invalid `Any` failures during process startup.

## `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/process/utils.go`
- **Purpose:** Shared utilities for runtime error extraction, pid files, kill error normalization, file copy, wait timeout, and state-name mapping.
- **Important symbols/config:** constants `RuncRoot`, `InitPidFile`; `safePid`; `getLastRuntimeError` scans JSON runtime log for last `"error"`; `checkKillError` maps common kill failures to `errdefs.ErrNotFound`; `stateName` panics on unknown type.
- **Dependencies:** `go-runc`, `errdefs`, `unix`, shared `bufPool`.
- **Integration role:** Used across init/exec and state-machine code to unify error semantics and lifecycle helpers.
- **Risks:** `checkKillError` relies partly on string matching, fragile to runtime message changes; `stateName` panic makes unrecognized future states fail hard.
- **Study notes:** If extending states or runtime backends, update `stateName` and kill-error mapping first to avoid latent panics/misclassification.

