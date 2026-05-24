# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/taskreaper/task_reaper.go

Source group: `group-033817-7c650138538f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/taskreaper/task_reaper.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/taskreaper/task_reaper.go)

### Purpose
`TaskReaper` is SwarmKit manager-side garbage collection for task objects. It enforces per-service task history retention and aggressively removes:
- serviceless orphaned tasks
- tasks with `DesiredState=REMOVE` that are already terminal or never assigned

It batches cleanup to reduce store churn and reacts to task/service/cluster updates.

### Important symbols and configuration
- `maxDirty = 1000`: immediate cleanup threshold based on `len(dirty)+len(cleanup)`.
- `reaperBatchingInterval = 250ms`: debounce window before periodic cleanup tick.
- `TaskReaper` fields:
- `taskHistory`: default retention, loaded from cluster `TaskHistoryRetentionLimit`.
- `dirty map[SlotTuple]struct{}`: service-slot/node keys needing history evaluation.
- `cleanup []string`: direct task IDs queued for deletion.
- `tickSignal`: test-only hook to observe tick execution.
- `Run(ctx)`: event loop over `EventCreateTask`, `EventUpdateTask`, `EventUpdateCluster`.
- `tick()`: computes delete set from `cleanup` + history pruning and deletes via store batch.
- `taskInTerminalState` / `taskWillNeverRun`: eligibility predicates for historical deletion.
- `Stop()`: idempotent shutdown (`sync.Once`) + wait for `doneChan`.

### Dependencies
- SwarmKit API/event/state/store packages:
- `state.Watch(...)` for event stream.
- `store.MemoryStore`, `View`, `Batch`, `FindTasks`, `DeleteTask`, `GetService`, `FindClusters`.
- `orchestrator.SlotTuple` and `orchestrator.TasksByTimestamp` for keying/sorting history.
- Standard libs: `time` (timer batching), `sort`, `sync`, `context`.

### Integration role
- Lives in manager orchestrator path; acts as background lifecycle maintenance.
- Uses service mode semantics:
- replicated service: history keyed by `(service, slot)`
- global service: history keyed by `(service, node)`
- Integrates cluster-level retention with service restart policy:
- if `Restart.MaxAttempts > 0`, retention becomes `MaxAttempts+1` (overrides cluster limit) to preserve restart history across orchestrator restarts.

### Risks and edge cases
- Watcher channel closure handling is implicit. `event := <-watcher` has no `ok` check; if channel closes unexpectedly, loop may spin on zero-value events and consume CPU.
- Deletion ordering is timestamp-based wall clock sort (`TasksByTimestamp`); comments note Lamport time would be safer for distributed ordering.
- Cleanup cost scales with full sort of historical tasks; TODO suggests non-running filtering/quickselect optimization.
- `taskHistory < 0` disables pruning entirely; can cause unbounded task growth if configured.
- For global services, lookup is `ByNodeID` then filter by `ServiceID`, which may be expensive on busy nodes.

### Study notes
- The retention loop intentionally increments a local `taskHistory` while marking deletable tasks; this preserves the required number of retained tasks after deletions.
- Slot remains dirty only when `runningTasks > 1`, so future ticks can retry once tasks settle.
- Startup path performs one-time scan for orphaned/remove tasks from prior manager life, then immediate tick.
- Batching strategy is hybrid: size-triggered immediate cleanup + timer-triggered debounce cleanup.

