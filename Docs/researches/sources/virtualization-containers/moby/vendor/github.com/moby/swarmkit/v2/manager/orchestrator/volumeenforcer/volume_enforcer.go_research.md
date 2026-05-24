# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/volumeenforcer/volume_enforcer.go

Source group: `group-033819-7b845cc8efc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/volumeenforcer/volume_enforcer.go`

### Purpose
`VolumeEnforcer` is a Swarm manager-side enforcement loop that reacts to volume availability changes. If a volume is set to `DRAIN`, it finds attached tasks and marks still-live ones as `REJECTED` so orchestration can replace/reschedule them instead of force-setting desired state.

### Important Symbols / Configuration
- `type VolumeEnforcer struct`
  - `store *store.MemoryStore`: authoritative in-memory state backend.
  - `stopChan`, `doneChan`: lifecycle signaling for goroutine shutdown.
- `New(s *store.MemoryStore)`: constructor wiring store + channels.
- `Run()`
  - Seeds current volumes via `store.ViewAndWatch(...)`.
  - Watches `api.EventUpdateVolume` and enforces on each update.
  - Performs initial full pass across existing volumes.
- `Stop()`
  - Closes `stopChan`, blocks until `doneChan` closes.
- `rejectNoncompliantTasks(v *api.Volume)`
  - No-op unless `v.Spec.Availability == api.VolumeAvailabilityDrain`.
  - Finds tasks by `store.ByVolumeAttachment(v.ID)`.
  - Uses `store.Batch` + per-task `batch.Update` transaction.
  - Double-checks task liveness before mutation.
  - Sets:
    - `t.Status.State = api.TaskStateRejected`
    - `t.Status.Message = "task rejected by volume enforcer"`
    - `t.Status.Err = "attached to volume which is being drained"`

### Dependencies
- `github.com/moby/swarmkit/v2/api`
  - Task/volume models, states, event types.
- `github.com/moby/swarmkit/v2/manager/state/store`
  - Read/watch/query/update APIs (`ViewAndWatch`, `FindVolumes`, `FindTasks`, `Batch`, `UpdateTask`).
- `github.com/moby/swarmkit/v2/log`
  - Error logging for per-task and per-volume failures.

### Integration Role
- Acts as a policy enforcer adjacent to orchestrator logic (explicitly modeled after `ConstraintEnforcer`).
- Uses status mutation (observed state) rather than desired-state mutation, preserving orchestrator ownership and restart/reschedule behavior.
- Trigger path is event-driven for volume updates plus startup reconciliation pass.

### Risks / Edge Cases
- `event := <-watcher` assumes received events are always `api.EventUpdateVolume`; malformed/closed channel behavior is not guarded.
- Task list is read outside transaction, then revalidated inside transaction (correctness favored; possible extra work under churn).
- Per-task update errors are logged and loop continues; partial enforcement is possible.
- If watcher setup returns error (ignored third return from `ViewAndWatch`), failures may be silent here.
- Race windows are mitigated by second liveness check, but repeated rejections across events may still occur (idempotent-ish via state checks).

### Study Notes
- Compare behavior with SwarmKit `ConstraintEnforcer` to understand shared pattern and rationale for using `Status.State=REJECTED`.
- Trace where `TaskStateRejected` is consumed by scheduler/orchestrator to confirm replacement semantics.
- Inspect `store.ViewAndWatch` error/channel contract to assess whether missing error handling is intentional.


