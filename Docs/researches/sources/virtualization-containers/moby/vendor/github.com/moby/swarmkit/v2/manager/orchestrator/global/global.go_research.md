# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/global/global.go

Source group: `group-033810-71d4d60dac5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/global/global.go`

### Purpose
Implements SwarmKit’s global-service orchestrator: maintain exactly one task per eligible node for each global service, react to cluster/service/node/task events, and reconcile drift by creating, shutting down, deleting, updating, or restarting tasks.

### Important Symbols / Configuration
- `type Orchestrator`: in-memory control state (`nodes`, `globalServices`, `restartTasks`) plus `store`, `updater`, `restarts`, `cluster`, and stop/done channels.
- `type globalService`: wraps `*api.Service` with precompiled placement constraints.
- `NewGlobalOrchestrator`: wires `restart.Supervisor` and `update.Supervisor`.
- `Run(ctx)`: main event loop; bootstraps cluster/nodes/services/tasks, then handles `api.Event*` updates and calls `tickTasks`.
- `reconcileServices`: cluster-wide reconciliation per service.
- `reconcileOneNode`: node-scoped reconciliation on node create/update.
- `FixTask` + `handleTaskChange`: initialization and runtime task-state handlers, mainly feeding `restartTasks`.
- `tickTasks`: executes pending restarts or shuts down tasks when node/constraints no longer allow running.
- `updateNode`: treats `Drain` or `DOWN` as ineligible; `Pause` remains tracked but won’t get new/updated tasks.
- `updateService`: parses `service.Spec.Task.Placement.Constraints` into compiled constraints.
- `IsRelatedService` / `SlotTuple`: adapter methods for orchestration helpers.

### Dependencies
- `store.MemoryStore` + batch/view APIs: authoritative state read/write and event watch queue.
- `orchestrator` package: global-service detection, task creation, dirty-task detection, task-removal flags, slot tuple types.
- `restart.Supervisor`: restart-policy decisions and restart execution.
- `update.Supervisor`: rolling updates for selected task slots.
- `constraint` package: node-placement matching.
- `taskinit.CheckTasks`: startup task validation/repair path via `FixTask`.

### Integration Role
This file is the global-mode reconciliation engine inside manager orchestration. It bridges persistent state (`store`), policy engines (`restart`, `update`), and runtime events to keep global services converged with node availability and placement constraints.

### Risks / Edge Cases
- Constraint parse errors are ignored (`constraints, _ := constraint.Parse(...)`), which can silently degrade placement behavior.
- `Stop()` closes `stopChan` unguarded; repeated calls would panic.
- Startup may proceed with `g.cluster == nil` when default cluster lookup doesn’t return exactly one cluster; later task/restart paths still pass `g.cluster`.
- `reconcileOneNode` filters `tasks` inside an outer service loop and calls `UpdatableTasksInSlot` using the current outer `service`, which can apply the wrong service spec to other entries in `tasks`.
- Event handlers run synchronously in one loop; heavy reconciliation/update work can delay subsequent event handling (the code even notes missing context time limits).

### Study Notes
- Read in this order: `Run` -> `reconcileServices` -> `reconcileOneNode` -> `tickTasks`.
- Track state-transition gates: `DesiredState > Running`, `Status.State > Running`, node `Drain/Pause/DOWN`.
- Cross-check behavior with `restart.Supervisor.UpdatableTasksInSlot` and `update.Supervisor.Update` to understand when tasks are kept vs replaced.

