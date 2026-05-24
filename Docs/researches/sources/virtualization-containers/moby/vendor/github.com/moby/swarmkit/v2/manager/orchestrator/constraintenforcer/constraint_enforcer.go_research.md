# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/constraintenforcer/constraint_enforcer.go

Source group: `group-033809-27bd69ecc452`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/constraintenforcer/constraint_enforcer.go`

- **Purpose**: Implements `ConstraintEnforcer`, a manager-side watcher that reacts to node updates and rejects tasks that no longer satisfy placement constraints or resource reservations (memory, CPU, generic resources).

- **Important symbols / behavior**
  - `type ConstraintEnforcer`: holds `MemoryStore`, `stopChan`, `doneChan`.
  - `New(store)`: constructor with stop/done channels.
  - `Run()`: watches `api.EventUpdateNode`; does an initial full node scan, then incremental enforcement on node updates.
  - `rejectNoncompliantTasks(node)`:
    - Skips non-`NodeAvailabilityActive` nodes (`drain`/`pause` handled elsewhere).
    - Loads node tasks + related services (deduped by service ID).
    - Chooses constraint source carefully: prefers current `service.Spec.Task.Placement` over potentially stale `task.Spec.Placement`.
    - Enforces:
      - placement constraints (`constraint.Parse`, `constraint.NodeMatches`)
      - scalar reservations (`MemoryBytes`, `NanoCPUs`)
      - generic resources (`genericresource.HasResource`, `ClaimResources`)
    - Marks violating tasks as `TaskStateRejected` by updating **status** (not desired state), with message/error/timestamp.
  - `Stop()`: closes stop channel and waits for loop exit.

- **Dependencies**
  - SwarmKit APIs/state: `api`, `state.Watch`, `store` (`FindNodes`, `FindTasks`, `GetService`, `Batch`, `UpdateTask`).
  - Constraint engine: `manager/constraint`.
  - Generic resource accounting: `api/genericresource`.
  - Timestamp/logging: `ptypes.MustTimestampProto`, `log`.

- **Integration role**
  - Part of orchestrator safety/correction path: when node metadata/resources change, it invalidates assignments that scheduler previously made, enabling orchestrator restart/reschedule flows without directly mutating task desired state.

- **Risks / edge cases**
  - `TODO` acknowledged: removal choice is order-dependent (`FindTasks` order), so which tasks get rejected under overcommit can be nondeterministic.
  - Generic resource failure path uses `break loop` (labeled outer loop), so one failing task stops evaluation of remaining tasks in that pass.
  - `constraint.Parse` errors are ignored (`constraints, _ := ...`), which may silently weaken enforcement if constraint strings are invalid.
  - `Stop()` is not idempotent (`close` on already closed channel would panic if called twice).
  - Resource accounting uses a local snapshot (`available`) from current node description; concurrent store changes between read and batch update may cause transient inconsistencies (partially mitigated by re-fetching task before update).

- **Study notes**
  - Compare with scheduler/orchestrator task-restart path to confirm how `Status=Rejected` is consumed.
  - Verify whether `break loop` is intentional or should be `continue` for full-pass enforcement.
  - Check upstream history for rationale around ignored parse errors and nondeterministic victim selection.

