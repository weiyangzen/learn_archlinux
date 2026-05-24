# Research: sources/virtualization-containers/podman/test/e2e/pod_infra_container_test.go

Source group: `group-034833-e69b5083c59a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/e2e/pod_create_test.go`
- **Purpose:** Exhaustive e2e coverage for `podman pod create` behavior across networking, infra-container semantics, namespace/sharing, security opts, resource limits, restart policy, and config-file interactions.
- **Important symbols/config:** `podmanTest.CreatePod`, `podmanTest.Podman`, `InspectPodToJSON`, `InspectContainerToJSON`, helpers like `GetPort`, `GetSafeIPAddress`, `SkipIfRootless`, `IsRemote`; env overrides `CONTAINERS_CONF`/`CONTAINERS_CONF_OVERRIDE`; flags like `--infra=false`, `--hosts-file`, `--dns*`, `--userns=*`, `--share-parent`, `--sysctl`, `--restart`.
- **Dependencies:** Ginkgo/Gomega; Podman test utils; SELinux/AppArmor/seccomp feature checks; `sysinfo` and `util.CoresToPeriodAndQuota`; host tools (`ip netns`, `mknod`) in selected tests.
- **Integration role:** Validates CLI/API contract for pod creation and infra propagation to pod member containers; catches regressions in validation errors, inspect output fields, and runtime wiring.
- **Risks:** High flake surface from timing (`time.Sleep`), network/port races, host capability variance, rootless/rootful divergence, and backend-specific error text; some assertions are intentionally substring-based to tolerate backend variance.
- **Study notes:** This file is the main reference for allowed/forbidden pod option combinations and for how pod defaults are expected to materialize in infra/container inspect state.

## `sources/virtualization-containers/podman/test/e2e/pod_infra_container_test.go`
- **Purpose:** Verifies infra-container lifecycle and namespace sharing semantics when operating pods.
- **Important symbols/config:** `RunTopContainerInPod`, `podman pod start`, `podman pod create --share=*`, `--network host`; checks `.HostConfig.NetworkMode`, `.SandboxKey`, namespace columns in `ps --ns`.
- **Dependencies:** Ginkgo/Gomega, Podman test utils, host `readlink` for netns identity checks.
- **Integration role:** Ensures infra container is created/started when needed, cannot be removed independently, and enforces pod-level ownership of shared network/hosts state.
- **Risks:** Namespace ID comparisons can be environment-sensitive; host-network checks rootless/remote behavior differences.
- **Study notes:** Good map of “shared by pod default” vs “container-level override” behavior for net/pid/ipc namespaces.

## `sources/virtualization-containers/podman/test/e2e/pod_initcontainers_test.go`
- **Purpose:** Covers pod init-container semantics (`always` vs `once`) and ordering guarantees.
- **Important symbols/config:** `--init-ctr`, `--pod new:<name>`, `define.PodStateRunning`, file-based side effects in `/dev/shm` to verify run ordering and rerun behavior.
- **Dependencies:** Ginkgo/Gomega, Podman test utils, `go.podman.io/podman/v6/libpod/define`.
- **Integration role:** Protects pod startup orchestration logic and status computation when init containers are present.
- **Risks:** Depends on command availability/images (`FEDORA_MINIMAL`/`ALPINE`) and filesystem side effects; failure text assertions are strict.
- **Study notes:** `once` init containers are removed after run; `always` rerun on each pod start and can be used to mutate shared state before workload starts.

## `sources/virtualization-containers/podman/test/e2e/pod_inspect_test.go`
- **Purpose:** Validates `pod inspect` error behavior and payload fidelity.
- **Important symbols/config:** `CreateCommand` round-trip check, `InfraConfig.PortBindings`, multiple-object inspect output via `InspectPodArrToJSON`.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Guards inspect schema/content relied on by tooling and users.
- **Risks:** Remote vs local error-message string differences; direct substring checks can break on wording changes.
- **Study notes:** Useful baseline for inspect fields expected to remain stable (`ID`, `CreateCommand`, bindings, MAC visibility).

## `sources/virtualization-containers/podman/test/e2e/pod_kill_test.go`
- **Purpose:** Tests `pod kill` targeting modes (`id`, `name`, `-l`, `-a`) and signal parsing.
- **Important symbols/config:** `-s` signal handling, `NumberOfContainersRunning` postconditions.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Confirms pod-level kill propagates to all running containers and invalid signal handling is non-destructive.
- **Risks:** Remote error-text divergence and `-l` behavior branching.
- **Study notes:** Negative signal parse test confirms runtime state remains unchanged on validation failure.

## `sources/virtualization-containers/podman/test/e2e/pod_pause_test.go`
- **Purpose:** Verifies pod pause/unpause operations, including `--all`.
- **Important symbols/config:** `GetContainerStatus`, expected `"Paused"` state, ID/name selection.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Ensures pod-level freeze/thaw correctly transitions all member containers.
- **Risks:** State string assumptions may vary with output formatting; remote error text differences.
- **Study notes:** Tests emphasize both command exit behavior and observable runtime container-count/status effects.

## `sources/virtualization-containers/podman/test/e2e/pod_pod_namespaces_test.go`
- **Purpose:** Focused namespace-sharing checks for default pod behavior.
- **Important symbols/config:** `ps --ns --format` for IPC/UTS/NET/PID namespace identity comparisons.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Confirms expected default: share IPC/UTS/NET, do not share PID unless requested.
- **Risks:** Namespace formatting/output ordering dependencies.
- **Study notes:** Compact sanity suite complementing broader namespace tests elsewhere.

## `sources/virtualization-containers/podman/test/e2e/pod_prune_test.go`
- **Purpose:** Tests `pod prune` eligibility rules for empty/stopped vs running pods.
- **Important symbols/config:** `pod prune -f`, checks against `ps -qa` population.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Prevents destructive prune regressions affecting active workloads.
- **Risks:** Relies on container state transitions from helper commands.
- **Study notes:** Simple but important policy checks: running-containing pods are protected.

## `sources/virtualization-containers/podman/test/e2e/pod_ps_test.go`
- **Purpose:** Covers `pod ps` listing, filters, formatting, sorting, headers, and network/label/container-derived filters.
- **Important symbols/config:** `--filter` keys (`id`, `name`, `until`, `label`, `ctr-*`, `network`), `--ctr-names`, `--format {{.Networks}}`, `--sort=name`, quiet/format exclusivity.
- **Dependencies:** Ginkgo/Gomega, Podman test utils, `stringid` for temp network names.
- **Integration role:** Validates discoverability and query semantics for pod inventory views.
- **Risks:** Non-deterministic ordering (handled in tests for networks), remote/latest constraints, rootless network defaults.
- **Study notes:** Good canonical reference for pod filter grammar and inclusive multi-filter behavior.

## `sources/virtualization-containers/podman/test/e2e/pod_restart_test.go`
- **Purpose:** Validates `pod restart` flows (single/multiple/all/latest) and restart observability.
- **Important symbols/config:** StartedAt timestamp comparison via `inspect --format`.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Ensures restart command reinitializes running containers and target resolution is correct.
- **Risks:** Timestamp granularity/race concerns; remote local error-message differences.
- **Study notes:** Empty pod restart intentionally errors (`no containers ... cannot start pod`).

## `sources/virtualization-containers/podman/test/e2e/pod_rm_test.go`
- **Purpose:** Broad `pod rm` behavior suite: single/latest/all/force/ignore, id-file operation, and mixed-valid-invalid argument handling.
- **Important symbols/config:** cgroup leak check (`WalkDir /sys/fs/cgroup`), `--pod-id-file`, `-f -a -t`, remote-specific exit codes/messages.
- **Dependencies:** Ginkgo/Gomega, Podman test utils, filesystem traversal utilities.
- **Integration role:** Guards cleanup semantics and safety constraints for removing pods with container state variation.
- **Risks:** Host cgroup filesystem structure variability; strict error text; interactions with concurrently created resources.
- **Study notes:** Includes strong regression guard against cgroup path leaks after pod removal.

## `sources/virtualization-containers/podman/test/e2e/pod_start_test.go`
- **Purpose:** Tests `pod start` resolution and behavior including conflicts, all/latest, id-file bulk start, and infra conmon pidfile support.
- **Important symbols/config:** conflict case on duplicate published host port; `--infra-conmon-pidfile`; `--pod-id-file` fan-out.
- **Dependencies:** Ginkgo/Gomega and Podman test utils; host `/proc/<pid>/cmdline` inspection.
- **Integration role:** Confirms start orchestration and conflict handling at pod scope.
- **Risks:** Port collision tests can be flaky across backends; commandline format assumptions in `/proc`.
- **Study notes:** Error assertion intentionally matches `"ddress already in use"` substring for backend portability.

## `sources/virtualization-containers/podman/test/e2e/pod_stats_test.go`
- **Purpose:** Verifies `pod stats` works across empty/bogus/specific/all pods and multiple format modes.
- **Important symbols/config:** `--no-stream`, `--format json`, table templates, invalid template error path, host-net pod stats.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Protects telemetry command reliability and formatting contract.
- **Risks:** Template error text may be brittle; host-network test skipped in rootless.
- **Study notes:** Includes explicit JSON validity checks and template field coverage expectations.

## `sources/virtualization-containers/podman/test/e2e/pod_stop_test.go`
- **Purpose:** Tests `pod stop` targeting modes, ignore behavior, id-file usage, and stop ordering between workload and infra.
- **Important symbols/config:** `--ignore`, `--all`, `--latest`, `--pod-id-file`; finish-time ordering via `inspect` timestamps.
- **Dependencies:** Ginkgo/Gomega, Podman test utils, `time.Parse`.
- **Integration role:** Ensures safe stop semantics and deterministic infra-last shutdown behavior.
- **Risks:** Timestamp parse format assumptions; remote error-text branching.
- **Study notes:** Stop-order test is important for clean teardown guarantees.

## `sources/virtualization-containers/podman/test/e2e/pod_top_test.go`
- **Purpose:** Validates `pod top` command requirements, error cases, descriptor parsing, and process visibility across namespace setups.
- **Important symbols/config:** `pod top <pod> [descriptors]`, invalid descriptor `-eo invalid`, row-count expectations.
- **Dependencies:** Ginkgo/Gomega and Podman test utils.
- **Integration role:** Guards process-inspection UX and namespace-sensitive output behavior.
- **Risks:** Depends on `ps` behavior differences across images/distros; includes waits for container running convergence.
- **Study notes:** Explicitly documents Alpine `ps` quirks and why `-eo` is used in invalid-option test.

## `sources/virtualization-containers/podman/test/e2e/port_test.go`
- **Purpose:** Covers `podman port`/`podman container port` CLI behavior and mapping correctness.
- **Important symbols/config:** `-a`, `-l`, optional container arg validation, multiple mapping verification with port locks.
- **Dependencies:** Ginkgo/Gomega and Podman test utils (`RunNginxWithHealthCheck`, `RunHealthCheck`, `GetPortLock`).
- **Integration role:** Ensures published-port introspection is correct and CLI flag constraints are enforced.
- **Risks:** Remote/local flag parsing differs (`-l` shorthand); health check timing/network dependency.
- **Study notes:** Port-lock usage shows expected approach to avoid host-port contention in parallel tests.

## `sources/virtualization-containers/podman/test/e2e/prune_test.go`
- **Purpose:** Large coverage for container/image/pod/network/system prune paths, including `--volumes`, `--external`, and build-leak cleanup.
- **Important symbols/config:** `system prune` matrices, label filters, dangling vs unused image logic, storage-dir manipulations, interrupted build cleanup (`SIGKILL`), `--build`.
- **Dependencies:** Ginkgo/Gomega/gexec, Podman test utils, filesystem and signal/syscall operations, skopeo/build workflows.
- **Integration role:** Core lifecycle hygiene regression suite ensuring prune correctness and non-destructive boundaries.
- **Risks:** High environment coupling (arch checks, remote skips, DB backend differences, race/timing during build kill), and direct storage-file manipulation complexity.
- **Study notes:** `--external` tests are especially valuable for database/storage divergence scenarios and orphan cleanup guarantees.

## `sources/virtualization-containers/podman/test/e2e/ps_test.go`
- **Purpose:** Comprehensive `ps`/`container ps` coverage: formats, filters, sorting, namespaces, ports, external containers, restart-policy derived filters.
- **Important symbols/config:** Massive filter grammar (`name`, `id`, `status`, `label`, `ancestor`, `network`, `volume`, `before/since`, `pod`, `should-start-on-boot`), format variants (`json`, Go template), flag conflict checks.
- **Dependencies:** Ginkgo/Gomega/gexec, Docker `go-units` for size sort parsing, Podman test utils, `stringid`.
- **Integration role:** Primary contract test suite for container listing and query semantics used by scripting/UI tooling.
- **Risks:** Very broad surface area with many string-format assertions; remote/feature-gated paths; order/non-determinism handled in selected cases only.
- **Study notes:** Good authoritative reference for inclusive OR-style behavior across repeated filter keys and for Docker-compat ancestor matching semantics.

## `sources/virtualization-containers/podman/test/e2e/pull_chunked_test.go`
- **Purpose:** Specialized serial suite for partial/chunked pull behavior, DiffID validation, reuse behavior, and insecure-storage mode interactions.
- **Important symbols/config:** `pullChunkedTests()` wrapper, `Serial` decorator, `podman system reset`, local registry lifecycle helpers, `pullChunkedTestImage`, `pullChunkedExpectation`, JSON mutation helper `editJSON`.
- **Dependencies:** Ginkgo/Gomega/gexec, OCI digest/spec types, skopeo, jq, local registry container, Podman pull debug logs/options (`enable_partial_images`, `insecure_allow_unpredictable_image_contents`).
- **Integration role:** Deep regression coverage for container/image stack interaction around zstd:chunked and layer metadata correctness.
- **Risks:** Heavy external tool/runtime dependency; log-pattern-based assertions; global side effects (`system reset`) requiring serialization.
- **Study notes:** Crucial for understanding when chunked partial pull is accepted/rejected and how DiffID integrity enforcement differs between strict and insecure modes.

