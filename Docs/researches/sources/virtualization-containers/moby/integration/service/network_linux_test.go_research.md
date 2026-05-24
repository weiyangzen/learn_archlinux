# Research: sources/virtualization-containers/moby/integration/service/network_linux_test.go

Source group: `group-032755-de8011ad0e97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/service/create_test.go`
- **Purpose:** Broad integration coverage for `ServiceCreate` behavior in Swarm: init propagation, recreate cycles, name conflicts, resource knobs, secrets/config file modes, sysctls/capabilities plumbing, and memory swap/swappiness semantics.
- **Important symbols/configuration:** `TestServiceCreateInit`, `inspectServiceContainer`, `TestCreateServiceMultipleTimes`, `TestCreateServiceConflict`, `TestCreateServiceMemorySwap`, `TestCreateServiceMemorySwappiness`; uses `swarm.ServiceWith*` option builders heavily.
- **Dependencies:** `integration/internal/swarm`, `integration/internal/network`, Docker API client (`ServiceCreate/Inspect/Remove`, `TaskList`, `ContainerInspect`), `gotest.tools/poll`, `cerrdefs.IsConflict`, `go-units`.
- **Integration role:** Verifies end-to-end translation from service spec -> task spec -> container host config, not just API acceptance. Also checks lifecycle cleanup timing around overlay networks and task deallocation.
- **Risks/fragility:** String-matching `"is in use by"` for network-remove retry is brittle; timing-sensitive polling around task teardown; platform capability variance (`SwapLimit`, MemorySwappiness support) forces conditional assertions.
- **Study notes:** This file is the core reference for “spec plumbing” tests in Swarm service creation. Good pattern: assert at 3 levels (service/task/container) when runtime behavior can be environment-dependent.

### `sources/virtualization-containers/moby/integration/service/inspect_test.go`
- **Purpose:** Validates that `ServiceInspect` returns a service object consistent with a rich input spec.
- **Important symbols/configuration:** `TestInspect`, `fullSwarmServiceSpec`, `cmpServiceOpts`; compares time metadata with threshold tolerance and equates comparable `netip` fields.
- **Dependencies:** Docker client `ServiceCreate/Inspect`, `internal/swarm` polling helpers, `go-cmp` and `cmpopts`.
- **Integration role:** Regression guard for serialization/deserialization fidelity of complex service fields (container spec, restart/update/rollback configs, DNS, labels, etc.).
- **Risks/fragility:** Hardcoded expected version index (`Index: 11`) can be brittle if swarm metadata sequencing changes.
- **Study notes:** `fullSwarmServiceSpec` is a reusable specimen for high-coverage service spec shape.

### `sources/virtualization-containers/moby/integration/service/jobs_test.go`
- **Purpose:** Covers Swarm job modes (`ReplicatedJob`, `GlobalJob`) creation and update iteration behavior.
- **Important symbols/configuration:** `TestCreateJob`, `TestReplicatedJob`, `TestUpdateReplicatedJob`; `MaxConcurrent`, `TotalCompletions`, `ForceUpdate`, `JobStatus.JobIteration`.
- **Dependencies:** `internal/swarm` helpers (`CreateService`, `JobComplete`, `RunningTasksCount`), Docker `ServiceInspect/Update`.
- **Integration role:** Confirms job-mode orchestration semantics, especially rerun behavior after update and completion tracking.
- **Risks/fragility:** CI timing pressure noted explicitly; completion counts tuned low to avoid timeout.
- **Study notes:** Distinguishes service “running” state checks from job “completed” semantics; useful for understanding Swarm job lifecycle tests.

### `sources/virtualization-containers/moby/integration/service/list_test.go`
- **Purpose:** Ensures `ServiceList` only includes `ServiceStatus` when requested (`Status: true`) and values map to correct services.
- **Important symbols/configuration:** `TestServiceListWithStatuses`; custom polling closure counts `TaskStateRunning` per service.
- **Dependencies:** Docker `ServiceCreate/List`, `TaskList`; `fullSwarmServiceSpec` from `inspect_test.go`; `gotest.tools/poll/assert`.
- **Integration role:** API contract validation for optional status expansion in list responses.
- **Risks/fragility:** Avoids unconverged-state assertions by design; only validates converged replicated services.
- **Study notes:** Good example of focused API-surface test where deeper status math is delegated to swarmkit and not re-tested here.

### `sources/virtualization-containers/moby/integration/service/main_test.go`
- **Purpose:** Test harness bootstrap for this package.
- **Important symbols/configuration:** globals `testEnv`, `baseContext`; `TestMain`; `setupTest`.
- **Dependencies:** `internal/testutil` tracing, `internal/testutil/environment`, OpenTelemetry.
- **Integration role:** Centralizes environment setup, frozen image enforcement, tracing spans, and cleanup protection per test.
- **Risks/fragility:** `panic` on environment init failures is intentional but abrupt; global state coupling means ordering/isolation relies on harness discipline.
- **Study notes:** `setupTest` is the entry point every test uses; understand it first when debugging failures across files.

### `sources/virtualization-containers/moby/integration/service/network_linux_test.go`
- **Purpose:** Linux-specific Swarm network integration and regressions: alias behavior by API version, reconnect errors, IPv4 constraints, config-derived swarm nets, ingress iptables/firewalld resilience.
- **Important symbols/configuration:** `TestDockerNetworkConnectAliasPreV144`, `TestDockerNetworkReConnect`, `TestSwarmNoDisableIPv4`, `TestSwarmScopedNetFromConfig`, `TestDockerIngressChainPosition`, `TestRestoreIngressRulesOnFirewalldReload`.
- **Dependencies:** `internal/network`, `internal/container`, `internal/swarm`, networking test utils (L3 namespaces/firewalld), `icmd`, `golden`, daemon opts (`WithSwarmIptables`).
- **Integration role:** Verifies interplay between Swarm services, overlay/ingress networking, daemon restart, and host firewall rule management.
- **Risks/fragility:** Highly environment-sensitive (firewall backend, rootless, firewalld state, namespace tooling); golden iptables expectations may drift with daemon rule ordering changes.
- **Study notes:** Regression-test heavy; these cases encode historical networking bugs and operational invariants more than generic feature checks.

### `sources/virtualization-containers/moby/integration/service/plugin_test.go`
- **Purpose:** Tests Swarm runtime plugins as services across multi-node cluster: distribution, update, constraints, naming, env propagation.
- **Important symbols/configuration:** `TestServicePlugin`, `makePlugin`; plugin runtime via `TaskTemplate.Runtime = swarmtypes.RuntimePlugin`, `PluginSpec` with `Remote`, `Name`, `Env`.
- **Dependencies:** local test registry, plugin fixtures, multi-daemon/swarm helpers, daemon experimental mode, Docker plugin APIs.
- **Integration role:** End-to-end validation that plugin service specs converge on managers/workers, can roll to new references, and cleanly uninstall on service removal.
- **Risks/fragility:** Architecture/OS constraints (`amd64`, non-Windows), registry and plugin push/remove steps increase flake surface and runtime cost.
- **Study notes:** Valuable reference for non-container service runtime path and how Swarm schedules plugin tasks with placement constraints.

### `sources/virtualization-containers/moby/integration/service/swarm_test.go`
- **Purpose:** Negative-path test for Swarm join token CA fingerprint validation.
- **Important symbols/configuration:** `TestSwarmCAHash`; mutates worker join token segment before `SwarmJoin`.
- **Dependencies:** `internal/swarm`, test daemon helper, Docker `SwarmJoin`.
- **Integration role:** Security regression guard ensuring join fails when remote CA hash does not match token.
- **Risks/fragility:** Relies on token segment structure (`strings.Split` index assumptions); skipped on nftables backend due to Swarm limitations.
- **Study notes:** Minimal but high-signal security test; good anchor for join-token validation behavior.

### `sources/virtualization-containers/moby/integration/service/update_test.go`
- **Purpose:** Integration coverage for `ServiceUpdate` workflows: labels, secrets, configs, network attachment removal, and PIDs limit updates.
- **Important symbols/configuration:** `TestServiceUpdateLabel/Secrets/Configs/Network/PidsLimit`; helpers `getServiceTaskContainer`, `getService`, `serviceIsUpdated`, `serviceSpecIsUpdated`.
- **Dependencies:** Docker `ServiceInspect/Update/Remove`, `TaskList`, `NetworkInspect/Remove`; `internal/swarm`, `internal/network`, `poll`.
- **Integration role:** Validates mutable service spec fields propagate correctly and update completion is observable via update status/version increment.
- **Risks/fragility:** Linux-only; assumptions about endpoint counts (`2` before network detach) can be implementation-sensitive; update polling depends on Swarm convergence timing.
- **Study notes:** Helper closures model two update-completion strategies: explicit `UpdateStatus.State == completed` vs version index bump, useful for choosing assertions by field type.

