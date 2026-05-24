# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/restart/restart.go

Source group: `group-033815-5a3c60db6c9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/restart/restart.go`

- **Purpose:** Implements SwarmKit’s restart supervisor for task replacement, restart throttling/delay, and restart-attempt accounting against service restart policy (`condition`, `max_attempts`, `window`).
- **Core types/symbols:**
- `Supervisor`: owns restart state (`delays`, `historyByService`, `TaskTimeout`) and exposes orchestration entry points.
- `SupervisorInterface`: abstraction for testing/mocking restart behavior.
- `instanceRestartInfo`: per service-instance restart counters + optional time-window list + tracked `specVersion`.
- `delayedStart`: cancellation + completion channel for pending delayed starts.
- `defaultOldTaskTimeout` / `TaskTimeout`: max wait for old task shutdown before starting replacement.
- **Key flows:**
- `Restart(...)`: shuts down old task, evaluates `shouldRestart`, creates replacement task (replicated/global and job/service aware), records history, then schedules `DelayStart`.
- `shouldRestart(...)`: enforces restart condition and `max_attempts`/`window` logic, including job-specific behavior and spec-version reset semantics.
- `DelayStart(...)`: asynchronously waits for restart delay and optionally old-task stop (or node down/delete/timeout), then `StartNow`.
- `StartNow(...)`: transitions replacement task out of delayed state (`RUNNING` for services, `COMPLETED` desired state path for job tasks).
- `UpdatableTasksInSlot(...)`: helps updater include stopped tasks that won’t restart (except rollback special-case).
- `Cancel`, `CancelAll`, `ClearServiceHistory`: lifecycle cleanup hooks.
- **Important configuration/policy behavior:**
- Restart delay defaults to `defaults.Service.Task.Restart.Delay`; invalid proto durations fallback to default.
- Delay is skipped on drained nodes.
- Wait-for-old-task is skipped if old task already beyond running or node is down.
- Restart history is reset when `SpecVersion` changes so old failures don’t penalize new specs.
- For global services, restart history key includes `NodeID` (slot alone is insufficient).
- **Dependencies:**
- State/store primitives: `store.MemoryStore`, tx updates, task/node/service CRUD.
- Event watch path: `state.Watch` + `go-events` for task/node transition waits.
- Orchestrator helpers: service type checks, `NewTask`, slot tupleing/sorting, restart condition.
- Protobuf time/duration conversion via `gogo/protobuf/types`.
- **Integration role:**
- Sits in manager/orchestrator pipeline between task state transitions and updater behavior, ensuring restart policy compliance while avoiding tight restart loops and coordinating with rolling updates/rollback semantics.
- **Risks/edge cases:**
- `DelayStart` uses `context.WithCancel(context.Background())`, not parent `ctx`; parent cancellation does not directly propagate unless explicit `Cancel`/`CancelAll` is called.
- `historyByService` cleanup depends on explicit service-history clearing; missed cleanup could grow memory.
- Timestamp parsing fallbacks can change attempt-window precision (`time.Now()` fallback).
- Concurrency is mutex-protected but behavior depends on correct `doneCh`/cancel sequencing; misuse outside tx boundaries could cause ordering bugs.
- **Study notes:**
- Trace callers of `Restart`, `CancelAll`, and `ClearServiceHistory` to confirm lifecycle guarantees.
- Compare with updater/rollback logic where `UpdatableTasksInSlot` affects convergence.
- Validate job-task semantics (`JobIteration` + `StartNow`) against job controller expectations.

