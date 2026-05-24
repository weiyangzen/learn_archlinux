# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/jobs/orchestrator.go

Source group: `group-033811-d07996a11332`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/jobs/orchestrator.go`

### Purpose
Implements the SwarmKit Jobs orchestrator runtime loop for both job modes (`replicated-job` and `global-job`) in a single component. It initializes sub-reconcilers, performs startup reconciliation over all services, watches store events, and triggers targeted reconciliation on service/task changes.

### Important symbols and configuration
- `type Reconciler interface`  
  - Extends `taskinit.InitHandler` and requires `ReconcileService(id string) error`.
- `type Orchestrator struct` key fields:
  - `store *store.MemoryStore`: authoritative state backend.
  - `replicatedReconciler`, `globalReconciler`: per-job-type reconcilers.
  - `restartSupervisor restart.SupervisorInterface`: restart bookkeeping/control.
  - Lifecycle guards: `startOnce`, `stopOnce`, `stopChan`, `doneChan`.
  - Test seams: `checkTasksFunc` (defaults to `taskinit.CheckTasks`), injectable reconcilers/supervisor.
  - Event stream handles: `watchChan`, `watchCancel`.
- `NewOrchestrator(store)` initializes stop/done channels only; most dependencies are lazily initialized in `init`.
- `Run(ctx)` is one-shot (`sync.Once`); passed context is for logging metadata, not cancellation.
- `Stop()` closes `stopChan` once, then blocks until `doneChan` closes.

### Dependencies
- SwarmKit APIs and orchestration helpers:
  - `api` event/task/service types.
  - `orchestrator.IsReplicatedJob`, `orchestrator.IsGlobalJob`, `orchestrator.SetServiceTasksRemove`.
- Job-specific reconcilers:
  - `jobs/replicated.NewReconciler`
  - `jobs/global.NewReconciler`
- Restart/task init:
  - `restart.NewSupervisor`, `restart.SupervisorInterface`
  - `taskinit.CheckTasks`
- Store/event plumbing:
  - `store.ViewAndWatch`, `store.View`, `store.FindServices`, `store.GetService`
  - `github.com/docker/go-events`

### Integration role
- Startup path (`init`):
  - Builds default runtime collaborators if tests didn’t inject fakes.
  - Calls `ViewAndWatch` to snapshot services + subscribe to live events.
  - Runs `checkTasksFunc` for both reconcilers after watch setup to resume interrupted restart handling.
  - Immediately reconciles all existing job services.
- Steady-state path (`run` + `handleEvent`):
  - Reads watch events until stopped.
  - On service create/update: reconcile matching job type.
  - On service delete of job services: mark tasks for removal and clear restart history.
  - On task update: only reconcile when task reached terminal state unexpectedly (`Status.State > Running` and `DesiredState <= Completed`), then resolves service and reconciles.
- This file is the control-plane coordinator; actual desired-state computation is delegated to reconcilers.

### Risks and edge cases
- `Run` context cancellation does not stop loop; callers must invoke `Stop()`.
- `Stop()` waits unconditionally on `doneChan`; if `Run()` was never called, wait can block indefinitely.
- Event loop reads from `watchChan` without explicit closed-channel handling; behavior depends on `ViewAndWatch` contract.
- Startup comment documents a deadlock hazard: `checkTasksFunc` cannot run inside `ViewAndWatch` callback because it performs updates/locks.
- Reconciliation errors are logged and not retried inline; recovery depends on future events/reconciliation passes.

### Study notes
- Concurrency model is intentionally strict:
  - single start (`startOnce`), single stop signal (`stopOnce`), deterministic shutdown barrier (`doneChan`).
- Testability is designed in via dependency injection points (`checkTasksFunc`, reconcilers, supervisor, separated `handleEvent`).
- Jobs orchestration differs from service orchestrators by relying on immediate full reconciliation after init instead of queueing restart work in `checkTasksFunc`.

