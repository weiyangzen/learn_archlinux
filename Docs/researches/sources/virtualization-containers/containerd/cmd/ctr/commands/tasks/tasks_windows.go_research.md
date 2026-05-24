# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/tasks/tasks_windows.go

Source group: `group-028343-b24587db834c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attach.go`
- **Purpose:** Implements `ctr tasks attach`, attaching current terminal/stdin/stdout/stderr to an already running task.
- **Key symbols/config:** `attachCommand`; TTY detection via `container.Spec().Process.Terminal`; IO attach via `cio.NewAttach(cio.WithStdio)`.
- **Dependencies:** `commands.NewClient`, `container.Task`, `task.Wait`, `HandleConsoleResize`, `commands.ForwardAllSignals`, `console.Current`.
- **Integration role:** Runtime-interaction path for existing tasks (distinct from `start`/`exec` creation paths), reusing shared signal/resize helpers from the `tasks` package.
- **Risks:** `defer task.Delete(ctx)` on an attached running task is notable; behavior depends on containerd semantics and could surprise if interpreted as full task removal on exit path.
- **Study notes:** Compare lifecycle handling with `start.go` and `exec.go` to understand when delete is cleanup-only vs destructive.

### `checkpoint.go`
- **Purpose:** Implements `ctr tasks checkpoint`, producing checkpoint data (CRIU-oriented) for a task.
- **Key symbols/config:** `checkpointCommand` flags: `--exit`, `--image-path`, `--work-path`; `withCheckpointOpts`.
- **Dependencies:** `container.Info` for runtime name, `task.Checkpoint`, runc options type `options.CheckpointOptions`.
- **Integration role:** Bridges CLI flags into `containerd.CheckpointTaskInfo.Options`; prints checkpoint image name when no `image-path` is provided.
- **Risks:** Comment says runc-only, but `rt` arg is currently unused in `withCheckpointOpts`; runtime mismatch validation is absent.
- **Study notes:** Review how non-runc runtimes consume `CheckpointTaskInfo.Options` to confirm compatibility expectations.

### `delete.go`
- **Purpose:** Implements `ctr tasks delete` for main task(s) or specific exec process via `--exec-id`.
- **Key symbols/config:** `deleteCommand` flags `--force` (`containerd.WithProcessKill`) and `--exec-id`; helper `loadTask`.
- **Dependencies:** `client.LoadContainer`, `container.Task(cio.Load)`, `task.Delete`, `task.LoadProcess`, `process.Delete`, structured logging.
- **Integration role:** Cleanup endpoint for task/process resources; supports batch deletion with partial-failure behavior.
- **Risks:** Batch mode logs and continues, returning only first error (`exitErr`), so later failures may be easy to miss in automation unless logs are captured.
- **Study notes:** `cio.Load` is important here to reconnect to existing IO metadata rather than creating new pipes.

### `exec.go`
- **Purpose:** Implements `ctr tasks exec` to launch an additional process inside an existing task.
- **Key symbols/config:** `execCommand` flags `--exec-id` (required), `--tty`, `--detach`, `--cwd`, `--fifo-dir`, `--log-uri`, `--user`.
- **Dependencies:** OCI user resolution (`oci.WithUser`), IO creators (`cio.NewCreator`, `cio.LogURI`), process lifecycle (`task.Exec`, `process.Start/Wait/Delete`), signal forwarding and console resize.
- **Integration role:** Secondary process-management path complementing `start`; reuses `stdinCloser` pattern for stdin EOF-triggered close.
- **Risks:** Mutual exclusion checks for `tty/log-uri` and `log-uri/fifo-dir` are explicit, but argument validation for missing `CMD` is not explicit (relies on runtime behavior).
- **Study notes:** `stdinCloser` prevents lingering stdin by invoking `CloseIO(...WithStdinCloser)` on EOF; this is key for non-tty command completion.

### `kill.go`
- **Purpose:** Implements `ctr tasks kill`, sending signals to main task, exec process, or all processes.
- **Key symbols/config:** `killCommand` flags `--signal`, `--exec-id`, `--all`; `defaultSignal` = `SIGTERM`; `RemoveCniNetworkIfExist`.
- **Dependencies:** `moby/sys/signal` parsing, `containerd.GetStopSignal`, container extension metadata (`typeurl`), `go-cni` removal.
- **Integration role:** Signal dispatch plus optional CNI teardown using container extension `commands.CtrCniMetadataExtension`.
- **Risks:** CNI cleanup occurs before `task.Kill`; if network removal fails, signal is not sent. Also assumes extension unmarshals to `*commands.NetworkMetaData` without type guard.
- **Study notes:** This file couples process signaling with network lifecycle, unlike other task commands; check caller expectations around that coupling.

### `list.go`
- **Purpose:** Implements `ctr tasks list` to enumerate all tasks from TaskService.
- **Key symbols/config:** `listCommand`; `--quiet` output mode.
- **Dependencies:** Low-level API `client.TaskService().List` (`tasks/v1`), tabwriter formatting.
- **Integration role:** Read-only inventory command; uses service API directly rather than container/task object wrappers.
- **Risks:** No filtering/pagination exposed at CLI level; large task sets may produce heavy output.
- **Study notes:** Good reference for direct gRPC service usage inside `ctr` commands.

### `metrics.go`
- **Purpose:** Implements `ctr tasks metrics`, fetching one metrics snapshot and rendering `table` or `json`.
- **Key symbols/config:** format constants (`table`, `json`), dispatch helpers `printCgroupMetricsTable`, `printCgroup2MetricsTable`, Windows printers.
- **Dependencies:** Runtime metric payload typing via `typeurl`, Linux cgroup stats packages (`v1`, `v2`), Windows stats (`hcsshim`).
- **Integration role:** Cross-platform observability bridge from opaque `Any` metric payload to human-readable output.
- **Risks:** Type support is explicit and finite; unknown metric types hard-fail. Table output includes selected fields only, not full metric surface.
- **Study notes:** JSON mode serializes the decoded stats object only (not top-level metric ID/timestamp), while table mode shows ID/timestamp header.

### `pause.go`
- **Purpose:** Implements `ctr tasks pause`.
- **Key symbols/config:** `pauseCommand` minimal `CONTAINER` arg path.
- **Dependencies:** `commands.NewClient`, `LoadContainer`, `container.Task`, `task.Pause`.
- **Integration role:** Thin lifecycle wrapper for runtime pause operation.
- **Risks:** No pre-check messaging; errors are passed through raw.
- **Study notes:** Symmetric counterpart to `resume.go`.

### `ps.go`
- **Purpose:** Implements `ctr tasks ps`, listing PIDs and per-process info for a container task.
- **Key symbols/config:** `psCommand`; tabular output `PID` + `INFO`.
- **Dependencies:** `task.Pids`, `typeurl.UnmarshalAny` for optional `ps.Info`.
- **Integration role:** Process introspection endpoint for primary + exec processes.
- **Risks:** Fails entire command if any single `ps.Info` unmarshal fails.
- **Study notes:** `INFO` is runtime-dependent structured payload rendered with `%+v`; output stability is not guaranteed across runtimes.

### `resume.go`
- **Purpose:** Implements `ctr tasks resume`.
- **Key symbols/config:** `resumeCommand` minimal `CONTAINER` arg path.
- **Dependencies:** `commands.NewClient`, `LoadContainer`, `container.Task`, `task.Resume`.
- **Integration role:** Lifecycle unpause counterpart to `pause`.
- **Risks:** Same as pause: thin wrapper, no extra state handling.
- **Study notes:** Useful to compare with pause for command pattern consistency.

### `start.go`
- **Purpose:** Implements `ctr tasks start`, creating and starting the initial task for a created container.
- **Key symbols/config:** flags include platform-specific `platformStartFlags` plus `--null-io`, `--log-uri`, `--fifo-dir`, `--pid-file`, `--detach`; helpers `GetNewTaskOpts`, `NewTask`.
- **Dependencies:** container spec for TTY decision, IO wiring through `NewTask`, wait/start/delete lifecycle, `errdefs.IsNotFound`, signal forwarding, console resize.
- **Integration role:** Primary entrypoint from container object to running task, coordinating IO, start semantics, and foreground/daemon modes.
- **Risks:** Dual-delete behavior (`defer task.Delete(...WithProcessKill)` and later explicit `task.Delete`) is subtle; relies on error filtering for idempotency.
- **Study notes:** Core orchestration file for task lifecycle; platform behavior delegated to `tasks_unix.go`/`tasks_windows.go`.

### `tasks.go`
- **Purpose:** Defines the `tasks` top-level CLI command and shared `resizer` interface.
- **Key symbols/config:** exported `Command` with subcommands registration order; `resizer.Resize(ctx,w,h)` abstraction.
- **Dependencies:** `urfave/cli/v2`; local command vars from sibling files.
- **Integration role:** Command wiring hub for the entire task-management CLI surface.
- **Risks:** None significant; mostly declarative routing.
- **Study notes:** Manifest order here reflects user-facing subcommand availability.

### `tasks_unix.go`
- **Purpose:** Unix-specific task helpers: start flags, PTY resize handling, new-task creation details, and start options.
- **Key symbols/config:** build tag `!windows`; `platformStartFlags` includes `--no-pivot`; `HandleConsoleResize`; `NewTask`; `GetNewTaskOpts`.
- **Dependencies:** `os/signal` + `SIGWINCH`, `container.Spec` UID/GID mappings, checkpoint image resolution (`client.GetImage`), CIO creators, `containerd.WithNoPivotRoot`.
- **Integration role:** Platform backend for `start` and shared console handling used by `start/attach/exec`.
- **Risks:** Resize goroutine has no explicit shutdown path (lifetime tied to process). UID/GID owner selection uses first mapping only.
- **Study notes:** Important runtime-specific behavior: checkpoint restore hook and ID-mapping ownership adjustments exist only on Unix path.

### `tasks_windows.go`
- **Purpose:** Windows-specific analog of Unix helpers for task creation and console resize.
- **Key symbols/config:** empty `platformStartFlags`; polling-based `HandleConsoleResize` (250ms); simplified `NewTask`; `GetNewTaskOpts` no-op.
- **Dependencies:** periodic `time.Sleep` loop for console size checks, CIO creators, optional `log-uri` parsing.
- **Integration role:** Windows backend for `start`/TTY behavior, ensuring same high-level command API with different internals.
- **Risks:** Infinite polling goroutine without cancellation; could outlive command scope if not naturally terminated.
- **Study notes:** No checkpoint parameter usage and no UID/GID mapping logic here, highlighting intentional platform divergence.

