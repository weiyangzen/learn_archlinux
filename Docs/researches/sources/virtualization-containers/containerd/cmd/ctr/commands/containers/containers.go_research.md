# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/containers/containers.go

Source group: `group-028327-d4746617460a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/containers/checkpoint.go`

- **Purpose**: Implements `ctr containers checkpoint`, creating a checkpoint image for a container, with optional runtime/task/RW/image data.
- **Important symbols/config**:
  - `checkpointCommand` (`cli.Command`): args `CONTAINER REF`; flags `--rw`, `--image`, `--task`.
  - Always includes `containerd.WithCheckpointRuntime` in `opts`.
  - Optional opts: `WithCheckpointImage`, `WithCheckpointRW`, `WithCheckpointTask`.
- **Dependencies**:
  - `commands.NewClient` for containerd client/context lifecycle.
  - `client.LoadContainer`, `container.Task`, `container.Checkpoint`.
  - `errdefs.IsNotFound` to tolerate missing task.
- **Integration role**:
  - Registered as subcommand in `containers.Command` (see `containers.go`).
  - Bridges CLI flags to `containerd.CheckpointOpts`.
  - Performs task pause/resume around checkpoint for running tasks.
- **Risks / edge cases**:
  - Deferred resume logs via `fmt.Println(fmt.Errorf(...))` rather than structured logging.
  - If pause succeeds but resume fails, checkpoint still returns success unless other errors occur.
  - Behavior when no task exists depends on checkpoint opts/runtime support.
- **Study notes**:
  - Checkpoint flow is container-centric; task handling is best-effort for consistency.
  - Good example of translating CLI toggles into option slices.

## FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/containers/containers.go`

- **Purpose**: Defines top-level `ctr containers` command group and core container lifecycle/info subcommands (`create`, `list`, `delete`, `label`, `info`) plus checkpoint/restore registration.
- **Important symbols/config**:
  - `Command` includes subcommands: `createCommand`, `deleteCommand`, `infoCommand`, `listCommand`, `setLabelsCommand`, `checkpointCommand`, `restoreCommand`.
  - `createCommand`:
    - Dual mode via `--config`: either only `CONTAINER` id, or `Image|RootFS CONTAINER ...`.
    - Uses shared flag sets (`RuntimeFlags`, snapshotter/container flags).
    - Delegates actual creation to `run.NewContainer`.
  - `listCommand`:
    - Filters from positional args; `--quiet` prints IDs only.
    - Uses `container.Info(...WithoutRefreshedMetadata)` and tabular output.
  - `deleteCommand` + `deleteContainer`:
    - `--keep-snapshot` toggles `WithSnapshotCleanup`.
    - Deletes task first only if status is `Stopped` or `Created`; otherwise rejects.
    - Aggregates per-container failures, logs each, returns first error.
  - `setLabelsCommand`:
    - Parses labels via `commands.ObjectWithLabelArgs`, applies with `container.SetLabels`.
  - `infoCommand`:
    - `--spec` prints decoded spec only.
    - Otherwise prints container info, embedding unmarshaled spec when present via `typeurl.UnmarshalAny`.
- **Dependencies**:
  - containerd client APIs for container/task lifecycle and metadata.
  - `run` package for container creation.
  - `cio` in deletion path (`container.Task(ctx, cio.Load)`).
  - `typeurl` for unpacking protobuf `Any` specs.
- **Integration role**:
  - Main CLI aggregation point for container operations in `ctr`.
  - Encapsulates argument validation and maps UX choices to containerd APIs.
- **Risks / edge cases**:
  - `createCommand` computes `id/ref` but relies on `run.NewContainer` to enforce/use them; local vars are mainly validation guards.
  - `deleteContainer` returns immediately on task status lookup errors, potentially leaving container undeleted.
  - Label output order is map-iteration order (non-deterministic).
- **Study notes**:
  - Good reference for containerd CLI command composition and error-style consistency.
  - Demonstrates selective metadata refresh avoidance for faster read paths.

## FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/containers/restore.go`

- **Purpose**: Implements `ctr containers restore`, restoring a container from checkpoint image and optionally restoring live task state.
- **Important symbols/config**:
  - `restoreCommand` (`cli.Command`): args `CONTAINER REF`; flags `--rw`, `--live`.
  - Checkpoint image acquisition:
    - `client.GetImage(ref)` first.
    - On not found: fallback `client.Fetch(ref)` then `containerd.NewImage`.
  - Base restore opts: `WithRestoreImage`, `WithRestoreSpec`, `WithRestoreRuntime`; optional `WithRestoreRW`.
  - Live task restore uses `WithTaskCheckpoint(checkpoint)` when `--live`.
  - TTY flow inferred from OCI spec (`spec.Process.Terminal`), with raw console mode and resize handling.
- **Dependencies**:
  - `commands.NewClient`, containerd restore/task APIs.
  - `tasks.NewTask` and `tasks.HandleConsoleResize`.
  - `console` package for terminal raw/reset.
  - `errdefs.IsNotFound` for fetch fallback.
- **Integration role**:
  - Complements checkpoint command in same command group.
  - Converts checkpoint artifact back into container + task execution context.
- **Risks / edge cases**:
  - Assumes `spec.Process` is non-nil before reading `spec.Process.Terminal` (potential nil panic if malformed/missing process section).
  - Non-TTY path starts task and exits immediately without waiting for exit status.
  - Console reset is deferred; failures during raw-mode setup/start may still affect UX if terminal state handling fails unexpectedly.
- **Study notes**:
  - Illustrates split between container restore and task instantiation.
  - Shows pragmatic remote checkpoint resolution (local image lookup, then fetch).

