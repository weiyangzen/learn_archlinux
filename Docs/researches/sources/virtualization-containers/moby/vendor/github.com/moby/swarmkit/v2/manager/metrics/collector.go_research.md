# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/metrics/collector.go

Source group: `group-033807-9e483d23d37c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/metrics/collector.go`

**Purpose**
- Implements a Swarm manager metrics collector that tracks object counts from SwarmKit’s in-memory store.
- Maintains gauges for nodes/tasks by state and total gauges for services/networks/secrets/configs.
- Seeds metrics from current store snapshot, then keeps them updated via watch events.

**Important symbols / configuration**
- `ns = metrics.NewNamespace("swarm", "manager", nil)`: metric namespace root.
- Labeled gauges:
  - `nodesMetric` label: `state`
  - `tasksMetric` label: `state`
- Plain gauges:
  - `servicesMetric`, `networksMetric`, `secretsMetric`, `configsMetric`
- `init()`:
  - Creates/registers metrics and calls `resetMetrics()`.
- `Collector`:
  - Fields: `store *store.MemoryStore`, `stopChan`, `doneChan`.
  - Lifecycle: `NewCollector` → `Run` (event loop) → `Stop` (wait + reset).
- `resetMetrics()`:
  - Pre-initializes all node/task state label values from protobuf enum maps:
    - `api.NodeStatus_State_name`
    - `api.TaskState_name`
  - Resets all gauges to 0.

**Dependencies**
- `github.com/docker/go-events`: event interface/type switching.
- `github.com/docker/go-metrics`: namespace/gauge APIs and registration.
- `github.com/moby/swarmkit/v2/api`: event structs and node/task state enums.
- `github.com/moby/swarmkit/v2/manager/state/store`: snapshot + watch (`ViewAndWatch`) and object queries.

**Integration role**
- Runs inside manager process as a long-lived observer over `MemoryStore`.
- Bootstraps counters by replaying synthetic `EventCreate()` for all current objects.
- Applies incremental changes from watcher channel to avoid full recounts.
- Exposes metrics in Docker metrics namespace for scraping/monitoring pipelines.

**Behavior notes**
- Node/task updates are state-delta based:
  - decrement previous state label, increment new state label.
  - ignores updates where state did not change.
- Service/network/secret/config metrics only react to create/delete (no state dimension).
- `Stop()` resets metrics after loop exit, avoiding stale values after shutdown.

**Risks / edge cases**
- Event handling assumes create/update/delete event payloads are well-formed; unknown event variants are ignored silently.
- No explicit watcher channel close handling (`case event := <-watcher`); behavior depends on `ViewAndWatch` contract.
- Counter correctness depends on event ordering and no missed events between initial snapshot and watch handoff (again delegated to store API guarantees).
- Global metric vars + `init()` side effects can complicate tests if package is loaded multiple times in different contexts.

**Study notes**
- `ViewAndWatch` is the critical consistency primitive; review its implementation to verify snapshot/watch atomicity guarantees.
- Confirm how `go-metrics` handles duplicate `Register(ns)` across tests/processes.
- Check whether manager can host multiple collectors simultaneously; globals suggest singleton expectation.

