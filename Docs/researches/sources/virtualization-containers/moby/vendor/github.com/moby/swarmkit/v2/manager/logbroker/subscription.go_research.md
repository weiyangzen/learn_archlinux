# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/logbroker/subscription.go

Source group: `group-033806-0b61ce298052`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/logbroker/broker.go`

**Purpose**
Implements the manager-side log broker for SwarmKit: accepts client log subscriptions, distributes subscription work to nodes, receives published logs from nodes, and streams logs back to subscribers.

**Important symbols / configuration**
- `LogBroker`: central coordinator with:
  - lifecycle state: `pctx`, `cancelAll`
  - event queues: `logQueue`, `subscriptionQueue`
  - registries: `registeredSubscriptions`, `subscriptionsByNode`
  - backing state store: `*store.MemoryStore`
- Lifecycle guards:
  - `Start`/`Stop` with `errAlreadyRunning` / `errNotRunning`
- Validation:
  - `validateSelector(*api.LogSelector)` requires non-nil selector and at least one of `ServiceIDs|TaskIDs|NodeIDs`
- Core RPCs:
  - `SubscribeLogs`: client-facing stream of log messages
  - `ListenSubscriptions`: node-facing stream of subscription assignments
  - `PublishLogs`: node->manager log ingestion stream
- Security check:
  - In `PublishLogs`, each log message’s `msg.Context.NodeID` must equal authenticated `remote.NodeID` (anti-impersonation)
- Completion signaling:
  - internal `logMessage{completed, err}` used to terminate subscriber stream with aggregate subscription error state

**Dependencies**
- SwarmKit API / infra: `api`, `ca.RemoteNode`, `identity.NewID`, `store.MemoryStore`, `watch.Queue`
- Eventing: `github.com/docker/go-events`
- gRPC status codes: `codes`, `status`
- Logging: `log`
- Standard concurrency: `context`, `sync`, channels

**Integration role**
- Bridges three actors:
  - external clients (`SubscribeLogs`)
  - worker nodes receiving assignments (`ListenSubscriptions`)
  - worker nodes publishing logs (`PublishLogs`)
- Uses `subscription` objects (from `subscription.go`) as orchestration units and completion trackers.
- Pushes subscription updates via `subscriptionQueue`, log frames via `logQueue`.

**Risks / edge cases**
- `watchSubscriptions` docs note duplicate events; node consumers must dedupe (partially handled with `activeSubscriptions`).
- `subscription.Done` is called on disconnect/error paths; correctness depends on consistent node bookkeeping (`subscriptionsByNode`).
- Stream termination semantics differ:
  - subscriber canceled -> returns context error
  - broker parent context canceled -> returns parent error / nil (method dependent)
- If `PublishLogs` session sends mixed subscription IDs, request is rejected; strict but expected protocol coupling.
- Potential operational noise from frequent connect/disconnect causing many `Done` warnings.

**Study notes**
- Read flow in order: `SubscribeLogs` -> `registerSubscription` -> node `ListenSubscriptions` -> node `PublishLogs` -> `markDone`.
- Track mutex scopes carefully: state maps are lock-protected; queue publish usually under read lock or after unlock.
- Completion behavior for non-follow subscriptions depends on `subscription.Wait()` + broker’s synthetic `completed` message.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/logbroker/subscription.go`

**Purpose**
Represents one logical log subscription: resolves selector to nodes/tasks, optionally follows future task scheduling changes, tracks completion and partial-failure reasons.

**Important symbols / configuration**
- `subscription` fields:
  - `message *api.SubscriptionMessage` (selector/options/close flag)
  - matched node set: `nodes`
  - unscheduled tasks: `pendingTasks`
  - completion/errors: `wg`, `errors`
  - live updates sink: `changed *watch.Queue`
- `follow()`:
  - enabled when `message.Options.Follow == true`
  - follow mode never completes via `Wait` (`nil` channel)
- `match()`:
  - initial selector resolution:
    - direct `NodeIDs`
    - `TaskIDs` via `GetTask`
    - `ServiceIDs` via `FindTasks(ByServiceID)`
  - non-follow mode excludes tasks below `TaskStateRunning`
- `watch()`:
  - in follow mode, listens for `EventCreateTask`/`EventUpdateTask`
  - updates `pendingTasks` and node set; publishes change when a new node appears
- `Done(nodeID, err)`:
  - records errors
  - only decrements completion for non-follow mode and known nodes
- `Err()`:
  - aggregates recorded errors + still-pending tasks into warning-style error text

**Dependencies**
- State/watch infra: `manager/state`, `store`, `watch.Queue`, `go-events`
- SwarmKit API/logging: `api`, `log`
- Standard libs: `context`, `sync`, `fmt`, `strings`

**Integration role**
- Created and owned by `LogBroker`; broker calls:
  - `Run` at registration
  - `Done`/`markDone` per node completion/disconnect
  - `Close` on unregister
  - `Wait` to know when non-follow streams are complete
- Emits change notifications (`changed.Publish(s)`) so nodes can receive newly relevant subscriptions.

**Risks / edge cases**
- `watch()` panics on unexpected event payload (`t == nil`), so malformed watch events crash path.
- `Wait()` returning `nil` in follow mode is intentional; callers must handle nil-channel select behavior correctly.
- `errors` can accumulate multiple causes; final `Err()` is warning-oriented (not hard-fail), which may mask severity unless surfaced clearly.
- `pendingTasks` warnings depend on task scheduling; long-unscheduled tasks produce incomplete-stream warnings.

**Study notes**
- Key semantic split: non-follow = finite collection + completion tracking; follow = open-ended stream.
- Concurrency detail: `watch.add()` unlocks before `changed.Publish` to avoid lock-order deadlocks with readers.
- Selector behavior is additive across nodes/tasks/services; dedup is by node ID in `nodes` map.

