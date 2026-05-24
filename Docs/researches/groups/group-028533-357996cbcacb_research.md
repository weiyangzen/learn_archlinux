## FILE: `sources/virtualization-containers/containerd/pkg/oom/v2/v2.go`

### Purpose
Implements a Linux-only OOM watcher for cgroup v2 in containerd. It listens to per-container cgroup memory events and publishes `TaskOOM` events when OOM-kill counters increase.

### Important symbols and behavior
- `New(publisher events.Publisher) (oom.Watcher, error)`
  - Constructor returning a `watcher` with internal `itemCh`.
- `type watcher struct`
  - Fields:
    - `itemCh chan item`: internal fan-in channel for events/errors from all tracked cgroups.
    - `publisher events.Publisher`: used to emit containerd runtime events.
- `type item struct`
  - Carries `id`, cgroup event (`cgroupsv2.Event`), or an error.
- `Run(ctx context.Context)`
  - Main loop with `lastOOMMap map[string]uint64` keyed by container ID.
  - On error item: deletes stored counter for that container.
  - On event: publishes `runtime.TaskOOMEventTopic` with `eventstypes.TaskOOM{ContainerID:id}` when `ev.OOMKill` increases.
  - Updates stored counter only when `ev.OOMKill > 0`.
- `Add(id string, cgx any) error`
  - Requires `cgx` to be `*cgroupsv2.Manager`; otherwise returns type error.
  - Subscribes to `cg.EventChan()` (`eventCh`, `errCh`) in a goroutine.
  - Forwards events/errors into `w.itemCh`; exits goroutine after err channel yields (notably on cgroup deletion).
- `Close() error`
  - Currently no-op.

### Dependencies
- `github.com/containerd/cgroups/v3/cgroup2` for cgroup v2 manager/events.
- containerd event APIs:
  - `api/events` (`TaskOOM` payload),
  - `core/events` (`Publisher`),
  - `core/runtime` (`TaskOOMEventTopic`).
- logging via `github.com/containerd/log`.

### Integration role
Bridges low-level cgroup v2 OOM notifications into containerd’s higher-level task event stream, enabling other subsystems (event consumers, observability, orchestration logic) to react to OOM kills by container ID.

### Risks / caveats
- `Close()` does not stop goroutines/channels; lifecycle relies on cgroup error/closure and context cancellation in `Run`.
- Comment notes a known limitation: `cgroupsv2.Manager` lacks explicit event-channel routine shutdown support.
- Potential goroutine/blocking pressure: `w.itemCh` is unbuffered; if `Run` is not active or is slow, producer goroutines block.
- Error handling is coarse: on any error, state for that container is dropped (`delete(lastOOMMap, id)`), which may affect monotonic comparison continuity.

### Study notes
- OOM detection is based on monotonically increasing `OOMKill` counter, not raw OOM pressure.
- Event emission is edge-triggered by counter increase; duplicate publish is avoided via `lastOOMMap`.
- This file is cgroup v2-specific (`package v2`, Linux build tag), likely paired with a different implementation for cgroup v1/other platforms.
