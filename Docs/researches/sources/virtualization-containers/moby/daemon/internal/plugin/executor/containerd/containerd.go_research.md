# Research: sources/virtualization-containers/moby/daemon/internal/plugin/executor/containerd/containerd.go

Source group: `group-032481-c81a9d3bc830`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/plugin/executor/containerd/containerd.go`

**Purpose**
- Implements a plugin executor backed by containerd for Moby plugins.
- Manages plugin lifecycle (`Create`, `Restore`, `IsRunning`, `Signal`) and reacts to containerd events via `ProcessEvent`.
- Wires plugin stdout/stderr into Docker-managed writers through a custom stdio callback.

**Important symbols / configuration**
- `New(...)`: constructs `Executor`, creates a `libcontainerd` client bound to `rootDir` + namespace `ns`, and registers executor as event processor.
- `Executor`: holds runtime config (`shim`, `shimOpts`), containerd client, exit callback, and in-memory plugin registry (`plugins` guarded by `mu`).
- `c8dPlugin`: per-plugin state (`ctr`, `tsk`, logger); `deleteTaskAndContainer` force-deletes task then container, ignoring NotFound.
- `Create(...)`: replaces/creates container, creates task with stream attach callback, starts task, records plugin.
- `Restore(...)`: tries to load+attach existing task; returns `(false, nil)` for not-found/stopped cases; records plugin when alive.
- `ProcessEvent(...)`: only handles `EventExit`; cleanup + delegates to `exitHandler.HandleExitEvent`.
- `attachStreamsFunc(...)` + `rio`: async copies stdout/stderr and closes them; `Wait()` waits for copy goroutines and underlying IO.

**Dependencies**
- containerd client/types (`github.com/containerd/containerd/v2/...`, `cio`, `errdefs`).
- Moby internal containerd abstraction (`libcontainerd`, `libcontainerd/types`).
- Moby error mapping (`github.com/moby/moby/v2/errdefs`), OCI runtime spec, logging, and `pkg/errors`.

**Integration role**
- Acts as the bridge between Docker plugin management and containerd task/container primitives.
- Depends on an external `ExitHandler` to propagate plugin-exit behavior into higher-level plugin manager logic.
- Uses `libcontainerd.ReplaceContainer` and event callback path to keep plugin runtime state aligned with containerd.

**Risks / edge cases**
- `ProcessEvent` does not remove entries from `e.plugins`; stale map entries can remain after exit cleanup.
- `Restore` loads `ctr` but never assigns `p.ctr = ctr`; subsequent cleanup from that restored state may skip container deletion.
- `attachStreamsFunc` panics if stdin exists; unexpected stdin creation could crash daemon path.
- `io.Copy` errors are ignored; output truncation/failures are silent.
- `IsRunning` returns status comparison even when `Status()` errors; callers must inspect error to trust boolean.

**Study notes**
- Verify where `ExitHandler.HandleExitEvent` is implemented and whether it expects `ei.ContainerID` vs `id`.
- Check surrounding plugin manager code for explicit map removal to confirm whether stale-entry handling is delegated elsewhere.
- Review libcontainerd event semantics for ordering/races around `AttachTask` + `Status` in `Restore`.

