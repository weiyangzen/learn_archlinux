# Research: sources/virtualization-containers/containerd/internal/cri/server/sandbox_update_resources_test.go

Source group: `group-028467-403da446b592`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_list.go`
- **Purpose:** Implements CRI `ListPodSandbox`; maps in-memory sandbox store entries to CRI `PodSandbox` and applies request filter.
- **Important symbols/config:** `ListPodSandbox`, `toCRISandbox`, `filterCRISandboxes`, `normalizePodSandboxFilter/StatsFilter`, `sandboxListTimer`.
- **Dependencies:** `sandboxStore` (internal state), CRI runtime API types.
- **Integration role:** Read path for kubelet/crictl sandbox listing and filtering by id/state/labels.
- **Risks:** Filter normalization mutates request filter in-place; label filtering is exact-match only; unknown state maps to `NOTREADY`.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_list_test.go`
- **Purpose:** Validates sandbox->CRI conversion and filter behavior.
- **Important symbols:** `TestToCRISandbox`, `TestFilterSandboxes`.
- **Dependencies:** `newTestCRIService`, `sandboxstore.NewSandbox`, testify `assert`.
- **Integration role:** Protects trunc-id normalization path (`Id: "2"` resolves to full ID via store) and mixed filter semantics.
- **Risks/gaps:** No concurrency/perf coverage for large sandbox lists.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_portforward.go`
- **Purpose:** CRI entrypoint for port-forward request validation.
- **Important symbols:** `PortForward`.
- **Dependencies:** `sandboxStore.Get`, `streamServer.GetPortForward`.
- **Integration role:** Ensures target sandbox exists and is `StateReady` before creating streaming endpoint.
- **Risks:** TODO notes missing validation that requested ports are actually exposed.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_portforward_linux.go`
- **Purpose:** Linux data-plane implementation of bidirectional port-forward within pod netns.
- **Important symbols:** `portForward`, `netNSDo`, dual-dial (`tcp4` then `tcp6`), 1s graceful-close timeout.
- **Dependencies:** CNI namespace package (`ns`), `net`, `io.Copy`, sandbox netns handle.
- **Integration role:** Called by streaming runtime’s `PortForward`; bridges CRI stream <-> pod-localhost socket.
- **Risks:** Two copy goroutines can outlive early return briefly; error handling favors first direction-failure and may mask second failure detail.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_portforward_other.go`
- **Purpose:** Stub for non-linux/non-windows platforms.
- **Important symbols:** `errdefs.ErrNotImplemented`.
- **Integration role:** Explicitly signals unsupported port-forward on those targets.
- **Risk:** Feature-unavailable behavior is expected.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_portforward_windows.go`
- **Purpose:** Windows port-forward implementation (dial pod IP or localhost for host-process networking).
- **Important symbols:** `portForward`, `getIPs`, dual-direction `io.Copy`.
- **Dependencies:** `sandboxStore`, `getIPs`, `net.Dial`, Windows host networking behavior.
- **Integration role:** Windows analog to Linux netns-forwarding path.
- **Risks:** Uses `io.ReadWriter` (not closer) and relies on connection close for teardown; no explicit stream close in function.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_remove.go`
- **Purpose:** Full sandbox removal workflow with forced stop, container cleanup, lease cleanup, store cleanup, NRI notifications.
- **Important symbols:** `RemovePodSandbox`, `stopPodSandbox`, lease delete, `sandboxService.ShutdownSandbox`, `sandboxStore.Delete`.
- **Dependencies:** containerd lease service, sandbox/controller service, in-memory stores, NRI hooks, tracing/metrics.
- **Integration role:** Final destructive phase of pod sandbox lifecycle.
- **Risks:** Race acknowledged in comments: containers can be created after container scan starts; strict netns-closed check can hard-fail removal.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_run.go`
- **Purpose:** Core sandbox creation/start pipeline (ID/name reservation, lease, metadata, netns/CNI, controller create/start, NRI, events).
- **Important symbols:** `RunPodSandbox`, `ensurePauseImageExists`, `setupPodNetwork`, `cniNamespaceOpts`, `selectPodIPs`.
- **Dependencies:** runtime config lookup, sandbox controller API, image service, CNI, netns, NRI, stores, tracing/metrics.
- **Integration role:** Central “pod sandbox bring-up” path used by kubelet CRI `RunPodSandbox`.
- **Risks:** Many deferred cleanup paths; partial-cleanup cases intentionally leave unknown sandbox for later reconciliation; pause-image pre-pull hack couples sandbox flow to image subsystem.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_run_linux.go`
- **Purpose:** Linux-specific helpers for loopback bring-up and netns creation inside userns.
- **Important symbols:** `bringUpLoopback`, `setupNetnsWithinUserns`, strict single uid/gid mapping checks.
- **Dependencies:** `netlink`, CNI ns helper, containerd `sys.UnshareAfterEnterUserns`.
- **Integration role:** Used from `RunPodSandbox` when `UseInternalLoopback` or pod userns mode is enabled.
- **Risks:** Rejects multi-range uid/gid mappings by design; relies on unshare/mount permissions.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_run_other.go`
- **Purpose:** Non-linux/non-windows fallback helpers.
- **Integration role:** no-op loopback; userns-netns setup unsupported.
- **Risk:** Platform capability intentionally limited.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_run_test.go`
- **Purpose:** Unit tests for CRI->CNI mapping and pod IP selection policy.
- **Important symbols:** `TestToCNIPortMappings`, `TestSelectPodIP`.
- **Coverage:** Protocol lowercasing, host-port filtering, IPv4/IPv6 preference modes (`ipv4`, `ipv6`, `cni`).
- **Risk/gap:** “unsupported protocol should be skipped” case currently only tests TCP path, not truly invalid enums.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_run_windows.go`
- **Purpose:** Windows stubs for loopback and userns-netns helper APIs.
- **Integration role:** Disables unsupported userns/netns-within-userns behavior.
- **Risk:** None beyond expected feature gap.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_service.go`
- **Purpose:** Thin adapter around per-sandboxer `sandbox.Controller` map.
- **Important symbols:** `criSandboxService`, `SandboxController`, CRUD-like methods (`CreateSandbox`, `StartSandbox`, `WaitSandbox`, etc.).
- **Dependencies:** containerd sandbox controller interfaces; wraps wait result into `client.ExitStatus`.
- **Integration role:** decouples CRI server from specific sandbox controller implementations.
- **Risks:** Missing sandboxer key is hard error; minimal policy logic (mostly pass-through).

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stats.go`
- **Purpose:** CRI `PodSandboxStats` entrypoint plus shared `cgroupMetrics` carrier type.
- **Important symbols:** `PodSandboxStats`, `cgroupMetrics`.
- **Integration role:** Fetch sandbox from store then delegate OS-specific stats collection.
- **Risk:** Directly fails when sandbox lookup or decoding fails (no partial response).

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stats_linux.go`
- **Purpose:** Linux pod stats aggregation: cgroup CPU/memory, netns interface stats, child container stats, process count.
- **Important symbols:** `podSandboxStats`, `cgroupMetricsForSandbox`, `getAllContainerNetIO`.
- **Dependencies:** cgroups v1/v2 libs, netns + netlink, container stats listing, usage-nanocores helper.
- **Integration role:** Produces CRI `LinuxPodSandboxStats` for kubelet metrics APIs.
- **Risks:** Requires non-empty `cgroupParent`; excludes `lo`; default interface falls back to first non-loopback if `eth0` absent.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stats_list.go`
- **Purpose:** Implements `ListPodSandboxStats` with per-sandbox parallel collection and joined error return.
- **Important symbols:** `ListPodSandboxStats`, `sandboxesForListPodSandboxStatsRequest`.
- **Dependencies:** sandbox store, filter normalization, `podSandboxStats`, `errors.Join`.
- **Integration role:** Bulk stats endpoint for ready sandboxes.
- **Risks:** Returns partial stats with aggregated errors; ordering of returned stats follows filtered store order, not explicitly sorted.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stats_other.go`
- **Purpose:** Non-linux/non-windows stats stub.
- **Integration role:** returns `ErrNotImplemented`.
- **Risk:** feature unavailable by platform.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stats_windows.go`
- **Purpose:** Windows pod stats pipeline (task metrics fetch, conversion, pod/container aggregation, network usage, pid count, cache update).
- **Important symbols:** `convertMetricsToWindowsStats`, `toPodSandboxStats`, `saveSandBoxMetrics`, `getSandboxPidCount`.
- **Dependencies:** HCS shim/HNS APIs, containerd task metrics, snapshot metadata, container/sandbox stores.
- **Integration role:** Windows equivalent of Linux pod stats endpoint with HostProcess-specific behavior.
- **Risks:** Complex nil-metric paths (HostProcess) require careful handling; metrics/query failures can degrade stats completeness.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stats_windows_test.go`
- **Purpose:** Validates Windows nano-core math, pod/container stat aggregation, hostprocess nil-metric behavior, and cache writes.
- **Important symbols:** `TestGetUsageNanoCores`, `Test_criService_podSandboxStats`, `Test_criService_saveSandBoxMetrics`.
- **Integration role:** Regression coverage for many edge cases around missing CPU/memory metrics and running-state filters.
- **Risk/gap:** Heavy synthetic tests; no integration against live HCS/HNS endpoints.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_status.go`
- **Purpose:** Implements `PodSandboxStatus` response assembly, including controller fallback and verbose info patching.
- **Important symbols:** `PodSandboxStatus`, `getIPs`, `setUpdatedResources`, `toCRISandboxStatus`, `toDeletedCRISandboxInfo`.
- **Dependencies:** sandbox store, sandbox controller status API, core sandbox metadata store.
- **Integration role:** Main read path for kubelet sandbox health/metadata.
- **Risks:** `toCRISandboxStatus` assumes Linux security context path exists (`GetLinux().GetSecurityContext()`); nil-safety depends on protobuf getters behavior.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_status_test.go`
- **Purpose:** Tests status conversion and updated-resource overlay behavior.
- **Important symbols:** `TestPodSandboxStatus`, `TestSetUpdatedResources`.
- **Coverage:** State mapping, additional IPs, namespace options, JSON merge/invalid JSON handling.
- **Risk/gap:** Does not exercise full controller fallback path (`ErrNotFound` from `SandboxStatus`).

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stop.go`
- **Purpose:** Implements sandbox stop and cleanup (containers, controller stop, CNI teardown, netns remove, mount cleanup).
- **Important symbols:** `StopPodSandbox`, `stopPodSandbox`, `waitSandboxStop`, `teardownPodNetwork`.
- **Dependencies:** container store, sandbox controller, CNI plugin, NRI hooks.
- **Integration role:** Idempotent “stop” phase before remove.
- **Risks:** Known race with concurrent container creation; teardown behavior differs based on whether CNI setup previously completed (`CNIResult` nil).

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_stop_test.go`
- **Purpose:** Tests `waitSandboxStop` cancellation/timeout/stopped-state behavior.
- **Coverage:** context timeout, manual cancel, already-notready sandbox.
- **Risk/gap:** Does not test full `stopPodSandbox` resource teardown path.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_update_resources.go`
- **Purpose:** Implements `UpdatePodSandboxResources`: NRI pre-hook, local status mutation, core-store extension update, controller update, NRI post-hook.
- **Important symbols:** `UpdatePodSandboxResources`, `podsandbox.UpdatedResourcesKey`.
- **Dependencies:** sandbox store, core sandbox store, sandbox controller update API, NRI.
- **Integration role:** Runtime resource updates after sandbox creation.
- **Risks:** Local store is updated before core/controller steps; later failure can leave partial state divergence.

### `sources/virtualization-containers/containerd/internal/cri/server/sandbox_update_resources_test.go`
- **Purpose:** Validates success/failure flows for sandbox resource update.
- **Important symbols:** `fakeSandboxStore`, `recordSandboxService`, multiple failure-mode subtests.
- **Coverage:** local-store miss, core store get/update failures, update extension correctness, not-implemented fallback.
- **Risk/gap:** No rollback assertions for partial-failure states.

### `sources/virtualization-containers/containerd/internal/cri/server/service.go`
- **Purpose:** Defines main `criService` object, interfaces, construction, lifecycle (`Run`, `Close`), runtime handler introspection.
- **Important symbols:** `criService` fields, `NewCRIService`, `Run`, `introspectRuntimeHandler`, `supportsCRIUserns`.
- **Dependencies:** containerd client/services, CNI, event monitor, streaming server, NRI, stores, runtime introspection.
- **Integration role:** Process-level orchestrator for CRI plugin startup/recovery/serving.
- **Risks:** Complex startup concurrency (event monitor, stream server, CNI watchers); failure in any critical goroutine tears down full CRI service.

### `sources/virtualization-containers/containerd/internal/cri/server/service_linux.go`
- **Purpose:** Linux-specific platform init: userns warnings, SELinux setup, CNI plugin init per runtime, caps collection, CDI config.
- **Important symbols:** `initPlatform`, `cniLoadOptions`, `kernelSupportsRRO` init.
- **Dependencies:** kernel version probe, SELinux libs, CDI registry, CNI loader.
- **Integration role:** Linux environment preparation before CRI starts serving.
- **Risks:** `init()` panics if kernel version probe errors; misconfigured CNI dirs fail CRI init early.

### `sources/virtualization-containers/containerd/internal/cri/server/service_other.go`
- **Purpose:** Non-linux/non-windows platform init stubs.
- **Integration role:** Minimal no-op setup and empty CNI load options.
- **Risk:** Platform features unavailable by design.

### `sources/virtualization-containers/containerd/internal/cri/server/service_test.go`
- **Purpose:** Shared testing scaffolding and fake services/controllers.
- **Important symbols:** `fakeSandboxService`, `fakeSandboxController`, `newTestCRIService`, `fakeRuntimeService`.
- **Integration role:** Enables isolated unit tests without real containerd runtime backend.
- **Risks:** Fakes default to `ErrNotImplemented`; tests may miss behavior that depends on real controller semantics.

### `sources/virtualization-containers/containerd/internal/cri/server/service_windows.go`
- **Purpose:** Windows platform init for CNI plugin map and load options.
- **Important symbols:** `windowsNetworkAttachCount`, `initPlatform`, `cniLoadOptions`.
- **Integration role:** Mirrors Linux init with Windows-specific network attach assumptions.
- **Risk:** Relies on CNI defaults for loopback behavior.

### `sources/virtualization-containers/containerd/internal/cri/server/stats_collector.go`
- **Purpose:** Linux background CPU stats collector for containers/sandboxes to support `UsageNanoCores` from sampled history.
- **Important symbols:** `StatsCollector`, `collectLoop`, `collectContainerStats`, `collectSandboxStats`, `extractCPUUsage`.
- **Dependencies:** containerd task metrics API, cgroups v1/v2, timed stats store.
- **Integration role:** Started in `Run`; feeds stores used by stats/reporting paths.
- **Risks:** Sampling interval/retention config parsing silently falls back on defaults; per-ID stores are in-memory only.

### `sources/virtualization-containers/containerd/internal/cri/server/stats_collector_other.go`
- **Purpose:** Non-linux stub implementation of stats collector API.
- **Integration role:** Keeps cross-platform API surface consistent with no-op behavior.
- **Risk:** `UsageNanoCores` unavailable outside Linux via this collector path.

### `sources/virtualization-containers/containerd/internal/cri/server/status.go`
- **Purpose:** Implements CRI runtime `Status` endpoint.
- **Important symbols:** `Status`, `runtimeConditionContainerdHasNoDeprecationWarnings`, condition constants.
- **Dependencies:** default CNI plugin status, runtime handler map, containerd introspection deprecations.
- **Integration role:** kubelet health/readiness + verbose diagnostics + runtime feature advert.
- **Risks:** verbose output includes serialized config/CNI details; consumer must treat as diagnostic strings.

### `sources/virtualization-containers/containerd/internal/cri/server/status_test.go`
- **Purpose:** Tests deprecation condition logic and runtime-handler ordering stability in `Status`.
- **Important symbols:** reflection-based fake introspection client injection, `TestStatusRuntimeHandlersOrdering`.
- **Integration role:** Guards deterministic ordering despite map iteration non-determinism.
- **Risks/gaps:** Reflection/unsafe test setup is brittle to client struct layout changes.

### `sources/virtualization-containers/containerd/internal/cri/server/streaming.go`
- **Purpose:** Adapts CRI streaming server runtime callbacks (`Exec`, `Attach`, `PortForward`) to criService internals.
- **Important symbols:** `streamRuntime`, `Exec`, `Attach`, `PortForward`, `handleResizing`.
- **Dependencies:** `k8s.io/cri-streaming`, namespace wrapper `ctrdutil.WithNamespace`, exec exit-code mapping.
- **Integration role:** Connects kubelet streaming endpoints to container/sandbox operations.
- **Risks:** Port range enforced here (`1..65535`); resize handling runs async goroutine and relies on context cancellation.

### `sources/virtualization-containers/containerd/internal/cri/server/test_config.go`
- **Purpose:** Central test config constants/fixture.
- **Important symbols:** `testConfig`, `testRootDir`, `testStateDir`.
- **Integration role:** Baseline runtime config used by test helpers.
- **Risk:** Minimal config may hide behavior dependent on production-only settings.

### `sources/virtualization-containers/containerd/internal/cri/server/update_runtime_config.go`
- **Purpose:** Implements CRI `UpdateRuntimeConfig` for PodCIDR-driven CNI config generation from template.
- **Important symbols:** `UpdateRuntimeConfig`, `getRoutes`, `writeCNIConfigFile`, `cniConfigTemplate`.
- **Dependencies:** CNI plugin status/load checks, atomic file writer, Go templates, network CIDR parsing.
- **Integration role:** Dynamic bridge from kubelet pod CIDR updates to on-disk CNI config bootstrap.
- **Risks:** `writeCNIConfigFile` defers `f.Close()` before checking `atomicfile.New` error; potential nil dereference if file creation fails.

### `sources/virtualization-containers/containerd/internal/cri/server/update_runtime_config_test.go`
- **Purpose:** Tests CNI config generation decision matrix and template rendering.
- **Coverage:** empty CIDR/no template/network already ready/no-ready -> generate file behavior.
- **Integration role:** Protects bootstrap logic around when CRI should self-generate CNI config.
- **Risk/gap:** Does not cover atomic file creation failure path.

### `sources/virtualization-containers/containerd/internal/cri/server/version.go`
- **Purpose:** Implements CRI `Version` response.
- **Important symbols:** `Version`, constants `containerName`, `kubeAPIVersion`.
- **Dependencies:** containerd build version and internal CRI version constant.
- **Integration role:** Simple capability/version handshake endpoint.
- **Risk:** `kubeAPIVersion` is static placeholder (`0.1.0`) per TODO.

