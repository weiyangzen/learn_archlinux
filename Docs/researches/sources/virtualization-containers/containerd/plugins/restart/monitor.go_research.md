# Research: sources/virtualization-containers/containerd/plugins/restart/monitor.go

Source group: `group-028578-fbefdaec5bec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/restart/change.go`
- **Purpose**: Implements concrete restart-monitor actions (`change` implementations) to force container task state transitions: stop an existing task (`stopChange`) or start/restart one (`startChange`).
- **Important symbols/config**:
  - `type stopChange` / `type startChange`: carry `containerd.Container` plus restart metadata (`logURI`, `count`).
  - `(*startChange).apply(...)`: reads container spec for TTY behavior, builds IO logger from `restart.LogURILabel`, updates `restart.CountLabel`, recreates task, starts it.
  - `killTask(...)`: best-effort task teardown (`Wait`, `Kill(SIGKILL, WithKillAll)`, `Delete`), tolerates some failure paths by attempting delete fallback.
- **Dependencies**:
  - `containerd` client/container/task APIs (`Spec`, `Update`, `NewTask`, `Start`, `Task`, `Kill`, `Delete`).
  - Restart-label constants from `core/runtime/restart`.
  - `cio` for null/log URI IO attachment; `net/url`, `strconv`, `syscall`.
- **Integration role**: This is the execution layer for decisions made in `monitor.go`; `monitor.monitor()` creates these changes, then `reconcile()` applies them concurrently.
- **Risks / edge cases**:
  - `killTask(ctx, s.container)` result in `startChange.apply` is ignored; latent cleanup errors may be masked before `NewTask`.
  - `killTask` only acts when `container.Task(...)` succeeds; no-op otherwise (intentional, but can hide missing-task anomalies).
  - Restart count label update and task recreation are not transactional.
- **Study notes**:
  - Logging behavior depends on OCI spec terminal flag (`spec.Process.Terminal`) and URI label presence.
  - `count > 0` guard means first restart count written is `1` (caller passes prior+1).

### `sources/virtualization-containers/containerd/plugins/restart/monitor.go`
- **Purpose**: Registers and runs the `restart` container monitor plugin, periodically reconciling desired lifecycle state (from labels/policy) against actual task state across all namespaces.
- **Important symbols/config**:
  - `Config.Interval` (`tomlext.Duration`): reconcile polling interval; default `10s`.
  - Plugin registration (`init`): type `plugins.ContainerMonitorPlugin`, ID `restart`, capabilities `["no","always","on-failure","unless-stopped"]`.
  - `ConfigMigration`: moves legacy `internal.restart` config key to `io.containerd.monitor.v1.restart` namespace for older config versions.
  - `monitor.run(interval)`: infinite reconcile loop with sleep and error logging.
  - `monitor.reconcile(ctx)`: lists namespaces, then concurrently monitors/apply-changes per namespace.
  - `monitor.monitor(ctx)`: computes `[]change` by inspecting `restart.StatusLabel`, task status, and `restart.Reconcile(status, labels)` policy decision.
- **Dependencies**:
  - Containerd plugin framework (`plugin`, `registry`, `plugins`, `InitContext`).
  - Runtime restart policy helpers (`core/runtime/restart`).
  - Namespace scoping (`pkg/namespaces`), logging (`containerd/log`), config/version migration (`tomlext`, `version`).
  - Containerd in-memory service client (`containerd.New("", WithInMemoryServices(ic))`).
- **Integration role**:
  - Serves as policy/reconciliation controller: discovers divergence, emits `startChange`/`stopChange` actions implemented in `change.go`.
  - Works cluster-wide at daemon scope by iterating all namespaces each cycle.
- **Risks / edge cases**:
  - Polling model (not event-driven) can introduce reconciliation delay and repeated work.
  - Concurrent per-namespace and per-change execution may race with external task lifecycle operations.
  - Known issue noted inline: empty `status.Status` after failed/deleted task can mis-handle `on-failure` policy.
  - Deprecated label warning (`containerd.io/restart.logpath`) is informational only; behavior relies on `restart.LogURILabel`.
- **Study notes**:
  - Containers are filtered by presence of `restart.StatusLabel`, so unlabeled containers are ignored.
  - Paused/pausing tasks are explicitly excluded from restart transitions when desired state is running.
  - Restart count is derived from label parse (`Atoi` with ignored error) and incremented before `startChange`.

