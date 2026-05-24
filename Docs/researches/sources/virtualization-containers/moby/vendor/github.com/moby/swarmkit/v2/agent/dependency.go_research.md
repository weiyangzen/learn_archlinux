# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/dependency.go

Source group: `group-033767-2e07509703ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/agent.go`
- **Purpose:** Core swarm node agent lifecycle: start/stop/leave, session orchestration, assignment intake, status/log/volume reporting, and node metadata/TLS-driven session rebuilds.
- **Important symbols/config:** `Agent` fields (`sessionq`, `worker`, `ready/left/closed` channels), backoff constants, `nodeUpdatePeriod`, `withSession`, `UpdateTaskStatus`, `Publisher`, `handleSessionMessage`, `nodesEqual`.
- **Dependencies:** `Worker` interface implementation, `session` (dispatcher streams), `api` messages/clients, `connectionbroker` via config, executor reconfiguration (`Executor.Configure`, `SetNetworkBootstrapKeys`), status reporter.
- **Integration role:** Central event loop bridging manager streams (`assignments/messages/subscriptions`) to local worker state; serializes session-bound RPC usage via `sessionq`; emits node/root CA changes through `NotifyNodeChange`.
- **Risks:** Heavy channel/concurrency choreography is fragile; log subscription goroutines can outlive useful work; `Publisher` close/send errors are ignored; network key equality checks only `LamportTime`; readiness/session transitions rely on precise ordering.
- **Study notes:** Cross-read with `session.go` for failure/rebuild semantics and with `worker.go` for assignment side effects; trace `NotifyTLSChange` producer to confirm expected restart cadence.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/config.go`
- **Purpose:** Defines agent runtime configuration contract and session lifecycle callback interface.
- **Important symbols/config:** `Config` fields (`ConnBroker`, `Executor`, `DB`, `Credentials`, `NodeTLSInfo`, `NotifyNodeChange`, `NotifyTLSChange`, `SessionTracker`, `FIPS`); `validate()` hard requirements.
- **Dependencies:** `docker/go-events`, `exec.Executor`, swarmkit `api`, gRPC transport credentials, bbolt DB, connection broker.
- **Integration role:** Constructor guardrail for `agent.New`; wiring point for manager connectivity, persistence, and node/session notifications.
- **Risks:** Validation does not require `ConnBroker` or notification channels, so misconfiguration may fail later at runtime.
- **Study notes:** Verify where `NotifyNodeChange` is consumed to ensure channel capacity/consumer presence prevents blocking.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/dependency.go`
- **Purpose:** Builds dependency managers/getters for secrets, configs, and CSI volumes; provides per-task restriction wrappers.
- **Important symbols/config:** `dependencyManager`, `dependencyGetter`, `NewDependencyManager`, `Restrict`.
- **Dependencies:** `agent/secrets`, `agent/configs`, `agent/csi`, `plugin.Getter`, `exec` dependency interfaces.
- **Integration role:** Supplies executor-facing dependency access and narrows visibility to task-scoped dependencies.
- **Risks:** Volume manager depends on secrets manager coupling (`csi.NewManager(pg, d.secrets)`), so secret subsystem issues may affect volume paths.
- **Study notes:** Follow `csi.Restrict` and manager implementations for exact enforcement guarantees.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/errors.go`
- **Purpose:** Central sentinel errors for agent/session/task control flow.
- **Important symbols/config:** `ErrClosed`, `errNodeNotRegistered`, `errAgentStarted`, `errAgentNotStarted`, `errTaskUnknown`.
- **Dependencies:** standard `errors`.
- **Integration role:** Shared branching semantics across lifecycle, storage, task reporting, and session heartbeat logic.
- **Risks:** Reliance on sentinel equality requires consistent wrapping behavior (some paths wrap, some compare directly).
- **Study notes:** Track all comparisons of `errTaskUnknown` and `ErrClosed` to verify callers treat retry/ignore correctly.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/helpers.go`
- **Purpose:** Tiny concurrency helper to run a function and conditionally emit its error.
- **Important symbols/config:** `runctx(ctx, closed, errs, fn)`.
- **Dependencies:** `context`.
- **Integration role:** Used by session goroutines to avoid blocking on error send when session/context closes.
- **Risks:** Drops errors when `closed`/`ctx.Done` wins; intentional but can reduce observability of late failures.
- **Study notes:** Check callsites (`session.run`) to ensure dropped errors are acceptable post-shutdown.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/reporter.go`
- **Purpose:** Reliable in-process retrying reporter that buffers task-status and volume-unpublished updates until upstream accepts them.
- **Important symbols/config:** `Reporter` interface, `statusReporter` fields (`statuses`, `volumes`, `cond`, `closed`), dedupe/ordering logic in `UpdateTaskStatus`.
- **Dependencies:** `api.TaskStatus`, `log`, `sync.Cond`, `reflect.DeepEqual`.
- **Integration role:** Sits between worker events and agent/session RPCs; ensures eventual resend after transient failures.
- **Risks:** Infinite retry loop on persistent upstream failure; close behavior does not flush pending entries; no explicit backoff in retry cycle.
- **Study notes:** Compare with upstream transport retry/backoff to assess compounded retry pressure.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/resource.go`
- **Purpose:** Exposes manager-side network attachment allocation from worker node context.
- **Important symbols/config:** `ResourceAllocator` interface, `AttachNetwork`, `DetachNetwork`, `Agent.ResourceAllocator()`.
- **Dependencies:** `api.ResourceAllocatorClient`, session-gated RPC execution via `withSession`.
- **Integration role:** Thin adapter allowing executor/task components to request network attach/detach through active agent session.
- **Risks:** Naming mismatch (`taskID` local var stores `AttachmentID`) can mislead maintenance; no internal retries/backoff beyond session-level behavior.
- **Study notes:** Confirm callsites handle transient RPC errors and idempotency expectations.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/session.go`
- **Purpose:** Manages one dispatcher session lifecycle: connect/register, heartbeat, assignment stream consumption, log subscription stream, and failure signaling.
- **Important symbols/config:** `session` struct channels (`errs/messages/assignments/subscriptions/registered/closed`), `dispatcherRPCTimeout`, `newSession`, `start`, `heartbeat`, `watch`, `logSubscriptions`, `close`.
- **Dependencies:** dispatcher/log broker gRPC APIs, `connectionbroker.Conn`, gRPC status codes (`NotFound`, `Unimplemented`), helper `runctx`.
- **Integration role:** Feeds agent loop with session events and errors; encapsulates compatibility fallback (`Assignments` → legacy `Tasks`).
- **Risks:** Stream restart logic is intricate (reference mismatch handling, fallback modes); timeout/session goroutine coordination is subtle; some legacy/unused paths (`sendTaskStatuses`) increase maintenance surface.
- **Study notes:** Validate resource cleanup on repeated rebuilds (stream/client closure) and inspect manager-side expectations for stream reference continuity.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/storage.go`
- **Purpose:** BoltDB persistence layer for task records, statuses, and assignment flag state.
- **Important symbols/config:** Bucket layout (`v1/tasks/<id>/{data,status,assigned}`), CRUD helpers (`GetTask`, `PutTask`, `GetTaskStatus`, `PutTaskStatus`, `DeleteTask`, `SetTaskAssignment`), walkers.
- **Dependencies:** bbolt transactions/buckets, protobuf marshal/unmarshal, swarmkit `api`.
- **Integration role:** Durable source of truth for worker restart recovery and status replay.
- **Risks:** Missing/corrupt protobuf blobs propagate errors through walkers; `PutTask` strips status intentionally (must be preserved separately); bucket-level task deletion can race with late status writes.
- **Study notes:** Pair with `worker.updateTaskStatus` comments about accepted race on removed tasks.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/task.go`
- **Purpose:** Per-task state machine wrapper around executor controller; handles updates, retries, cancellation, and status emission.
- **Important symbols/config:** `taskManager` channels (`updateq`, `shutdown`, `closed`), run-loop pump (`run` chan), `exec.Do`, retry handling for `exec.ErrTaskRetry`, stable task equality checks.
- **Dependencies:** `exec.Controller`, `exec.Do`, task equality helper, reporter callback.
- **Integration role:** Execution unit owned by `worker`; persists canonical status and reacts to assignment updates.
- **Risks:** Concurrency is intentionally complex (cancel/run/shutdown interplay); retry path uses fixed 1s delay without jitter; stale update suppression depends on `TasksEqualStable` correctness.
- **Study notes:** Review `exec.Do` contract to fully understand status/error combinations and rerun conditions.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/worker.go`
- **Purpose:** Core reconciliation engine between manager assignments and local executor/controllers, with persistence and listener fanout.
- **Important symbols/config:** `Worker` interface; `worker` fields (`db`, `executor`, `taskManagers`, `listeners`, `taskevents`, `closers`); `Assign`, `Update`, `reconcile*`, `newTaskManager`, `Subscribe`, `Wait`.
- **Dependencies:** storage helpers, `exec` provider interfaces (secrets/configs/volumes/logs), watch queue, bbolt, task manager, agent reporter.
- **Integration role:** Applies COMPLETE/INCREMENTAL assignment streams, starts/updates/stops task managers, persists and broadcasts task/volume state, serves log subscriptions.
- **Risks:** Large critical sections under mutex during reconciliation; best-effort removal/close can leave transient inconsistencies; accepted race when writing status for deleted task; follow-mode subscription can spawn many concurrent log goroutines.
- **Study notes:** Inspect lock contention and transaction duration under high task churn; cross-check reconciler order (secrets/configs/tasks/volumes) against executor dependency requirements.

