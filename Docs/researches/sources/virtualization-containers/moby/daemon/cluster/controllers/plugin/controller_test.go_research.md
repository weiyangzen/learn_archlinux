# Research: sources/virtualization-containers/moby/daemon/cluster/controllers/plugin/controller_test.go

Source group: `group-032401-f54397e1a3a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/daemon/cluster/controllers/plugin/controller.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/cluster/controllers/plugin/controller.go)

- **Purpose**
  - Implements Swarm task lifecycle handling for Docker/Moby plugins, but as a **singleton desired-state controller** (not per-task process lifecycle like containers).
  - Bridges SwarmKit phases (`Prepare`, `Start`, `Wait`, `Remove`, etc.) to plugin backend operations (`Pull`, `Upgrade`, `Enable`, `Disable`, `Remove`).

- **Important symbols/config**
  - `Controller`: holds `backend`, parsed runtime `spec`, `pluginID`, `serviceID`, logger.
  - `Backend` interface: abstraction over plugin manager operations and event subscription.
  - `readSpec`: unmarshals `runtime.PluginSpec` from task generic payload, converts to API type.
  - `Prepare`:
    - Parses `spec.Remote` via `reference.ParseNormalizedNamed`.
    - Pulls plugin if absent; upgrades if present and owned by same Swarm service.
    - Acquires plugin ref on success (`pl.Acquire()` deferred).
    - Sets swarm metadata during pull (`plugin.WithSwarmService`, `plugin.WithEnv`).
  - `Start`: converges enabled/disabled state to `spec.Disabled`.
  - `Wait`: subscribes to plugin events and fails if observed state diverges from desired state.
  - `Remove`: decrements ref (`Release`), only removes when refcount reaches zero.
  - `convertPrivileges`: maps `[]*swarm.RuntimePrivilege` to plugin privilege type.

- **Dependencies**
  - Containerd/log + errdefs, distribution reference parsing, protobuf decode, Moby plugin APIs/backend types, SwarmKit task API.
  - Internal coupling: `daemon/cluster/internal/runtime` for spec conversion.

- **Integration role**
  - This is the cluster-side plugin runtime controller used by Swarm’s task runtime path.
  - Ensures multiple Swarm tasks can point to one plugin safely through refcount semantics.

- **Risks / edge cases**
  - Registry auth intentionally unsupported (`TODO`), so private plugin pulls are constrained.
  - `Update`, `Shutdown`, `Terminate`, `Close` are currently no-op; behavior depends on external orchestration expectations.
  - `Prepare` assumes generic task payload/spec is valid; malformed payload causes immediate failure.
  - `Wait` treats any unexpected enable/disable/remove as terminal error; noisy/backdoor plugin mutations can flap tasks.
  - `isNotFound` relies on containerd errdefs classification; backend implementations returning plain errors may bypass graceful not-found handling.

- **Study notes**
  - Key design is **state convergence + event monitoring**, not strict step-by-step execution.
  - Refcount lifecycle (`Acquire` in `Prepare`, `Release` in `Remove`) is critical for multi-task safety.
  - Service ownership guard (`SwarmServiceID`) prevents one service from hijacking another’s plugin.

---

### [sources/virtualization-containers/moby/daemon/cluster/controllers/plugin/controller_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/cluster/controllers/plugin/controller_test.go)

- **Purpose**
  - Unit-tests controller lifecycle semantics using a `mockBackend` and pubsub events.
  - Validates pull/upgrade behavior, enable/disable convergence, wait-loop error conditions, cancellation, and refcount-aware remove behavior.

- **Important symbols/config**
  - `newTestController`: builds controller with minimal runtime spec (`Name`, `Remote`, `Disabled`).
  - `mockBackend`:
    - In-memory single plugin pointer `p`.
    - Event publishing (`pubsub.Publisher`) on enable/disable/remove.
    - `Pull` initializes plugin; `Upgrade` mutates `PluginReference`.
  - Tests:
    - `TestPrepare`: first pull, then upgrade path, then service-ID conflict.
    - `TestStart`: validates enabled vs disabled target states.
    - `TestWaitCancel`: context cancellation exits wait.
    - `TestWaitDisabled` / `TestWaitEnabled`: wait fails on undesired state transitions or removal.
    - `TestRemove`: verifies plugin persists while referenced by multiple controllers and is removed only after last release.

- **Dependencies**
  - Go testing + context/time, Moby plugin/backend types, distribution reference type, `moby/pubsub`, `logrus` for silent logger.

- **Integration role**
  - Captures controller contract with backend/event layer and protects desired-state semantics from regressions.

- **Risks / gaps in test coverage**
  - Mock `Get` returns plain `errors.New("not found")`; it does not exercise `cerrdefs.IsNotFound` behavior used in production code.
  - No coverage for malformed/invalid `spec.Remote` parse failures in `Prepare`.
  - No direct assertions around privilege/env forwarding in pull/upgrade calls.
  - Event filtering in mock is broad; it doesn’t verify backend topic specificity.

- **Study notes**
  - Tests emphasize that `Wait` is a **state guard**, not just passive blocking.
  - `signalWaitReady` hook is test-only synchronization aid to avoid racey assertions around wait readiness.


