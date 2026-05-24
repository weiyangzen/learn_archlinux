# Research: sources/virtualization-containers/containerd/internal/cri/server/container_update_resources_linux_test.go

Source group: `group-028466-929fd0719067`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_start_linux.go`
- **Purpose:** Linux-only helper to set task I/O FIFO ownership to the container’s initial process UID/GID.
- **Key symbols/config:** `updateContainerIOOwner`, `userns.IDMap.ToHost`, `containerd.WithUIDOwner/WithGIDOwner`; gated to non-`NODE` userns mode.
- **Dependencies/integration:** Uses CRI `ContainerConfig`, OCI spec from `cntr.Spec(ctx)`, and containerd task options during start path.
- **Risks/study notes:** Explicit compatibility carve-out for gVisor/runc-options issue; errors if OCI Linux/process sections are missing or ID map conversion fails.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_start_other.go`
- **Purpose:** Non-Linux stub for `updateContainerIOOwner`.
- **Key symbols/config:** Always returns `nil, nil`.
- **Dependencies/integration:** Build-tag fallback (`!linux`) to keep cross-platform compile.
- **Risks/study notes:** No I/O ownership adjustment outside Linux.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_start_test.go`
- **Purpose:** Verifies `setContainerStarting`/`resetContainerStarting` state transitions.
- **Key symbols/config:** Table tests over created/running/exited/unknown/starting/removing status.
- **Dependencies/integration:** Uses `containerstore.NewContainer`, fake status injection.
- **Risks/study notes:** Confirms idempotency/safety guard: metadata must remain unchanged on invalid transitions.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_stats.go`
- **Purpose:** Implements CRI `ContainerStats` for a single container.
- **Key symbols/config:** `ContainerStats`, task metrics filter `id==...`, `getMetricsHandler`.
- **Dependencies/integration:** Reads container from `containerStore`, queries `TaskService().Metrics`, decodes via sandbox-platform handler.
- **Risks/study notes:** Strictly expects one metric entry; handler errors propagate directly.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_stats_list.go`
- **Purpose:** Core stats pipeline for listing and converting container metrics across platforms.
- **Key symbols/config:** `ListContainerStats`, `getMetricsHandler`, `toContainerStats`, `getUsageNanoCores`, `linuxContainerMetrics`, `windowsContainerMetrics`.
- **Dependencies/integration:** containerd task metrics API, cgroup v1/v2 structs, Windows shim stats, snapshot usage cache, sandbox platform lookup, CRI stats schema.
- **Risks/study notes:** Mixed-platform handling is per-sandbox; skipped containers on handler/nanocore calc errors can yield partial results. CPU nanocores depends on collector/cache timing and monotonic counters.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_stats_list_test.go`
- **Purpose:** Tests CPU/memory math, filtering behavior, and platform-dependent metric decoding paths.
- **Key symbols/config:** `TestContainerMetricsCPUNanoCoreUsage`, working set/available bytes tests, `platformBasedMetricsData`.
- **Dependencies/integration:** Uses fake CRI service/stores and cgroup v1/v2 + Windows metric payloads.
- **Risks/study notes:** Includes Darwin skip; validates behavior with missing store entries and edge counter regressions.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_status.go`
- **Purpose:** Implements CRI `ContainerStatus` and verbose info conversion.
- **Key symbols/config:** `ContainerStatus`, `toCRIContainerStatus`, `toCRIContainerInfo`, `ContainerInfo`.
- **Dependencies/integration:** container/image stores, image reference parsing, runtime spec lookup, container info/runtime options extraction.
- **Risks/study notes:** Intentionally rewrites `ImageRef` to repo digest for compatibility while preserving platform config digest in `ImageId`; fallback for missing `CreatedAt`.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_status_linux.go`
- **Purpose:** Linux-specific conversion of OCI process user to CRI `ContainerUser`.
- **Key symbols/config:** `toCRIContainerUser`, maps UID/GID/additional groups.
- **Dependencies/integration:** Reads `container.Container.Spec(ctx)`.
- **Risks/study notes:** Returns empty user when process is nil; hard error if container handle is nil/spec fetch fails.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_status_linux_test.go`
- **Purpose:** Unit tests for Linux user conversion and error paths.
- **Key symbols/config:** covers nil container, spec error, no process, supplemental groups mapping.
- **Dependencies/integration:** `fakeSpecOnlyContainer`.
- **Risks/study notes:** Validates exact wrapped errors and group conversion semantics.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_status_other.go`
- **Purpose:** Non-linux/non-windows fallback for container user conversion.
- **Key symbols/config:** `toCRIContainerUser` returns empty user.
- **Dependencies/integration:** Build-tag stub.
- **Risks/study notes:** No runtime user introspection on these platforms.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_status_test.go`
- **Purpose:** Comprehensive tests for status translation, status RPC behavior, and signal mapping.
- **Key symbols/config:** `getContainerStatusTestData`, `TestToCRIContainerStatus`, `TestContainerStatus`, `TestToCRISignal`.
- **Dependencies/integration:** fake image service/container implementation, store wiring.
- **Risks/study notes:** Asserts compatibility defaults (reason derivation, SIGTERM default, tag/digest mapping).

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_status_windows.go`
- **Purpose:** Windows variant of `toCRIContainerUser`.
- **Key symbols/config:** returns empty `ContainerUser`.
- **Dependencies/integration:** Build-specific behavior.
- **Risks/study notes:** No Windows user extraction implemented here.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_stop.go`
- **Purpose:** Implements CRI `StopContainer`, graceful stop + forced kill, unknown-state cleanup.
- **Key symbols/config:** `stopContainerRetryOnConnectionClosed`, `stopContainer`, `waitContainerStop`, `cleanupUnknownContainer`.
- **Dependencies/integration:** container/task APIs, NRI hooks, signal translation, image stop-signal fallback, tracing/metrics.
- **Risks/study notes:** Race handling for shim ttrpc-closed retries; CAS guard prevents repeated timeout stop signal; complex unknown-state path relies on synthetic exit handling.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_stop_signal.go`
- **Purpose:** CRI signal enum/string conversion helpers.
- **Key symbols/config:** `criSignalToOCIStopSignal`, `convertFromCRISignal`, `toCRISignal`.
- **Dependencies/integration:** `runtime.Signal_name/value`, `errdefs.ErrInvalidArgument`.
- **Risks/study notes:** Unknown strings map to `RUNTIME_DEFAULT`; plus/minus normalization supports RT signal naming.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_stop_test.go`
- **Purpose:** Tests stop wait semantics and signal conversion helpers.
- **Key symbols/config:** `TestWaitContainerStop`, `TestCRISignalToOCIStopSignal`, `TestConvertFromCRISignal`.
- **Dependencies/integration:** fake container statuses and contexts with timeout/cancel.
- **Risks/study notes:** Ensures blocked wait exits correctly on timeout/cancel and conversion handles RT variants.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_update_resources.go`
- **Purpose:** Main Windows/Linux implementation of CRI `UpdateContainerResources`.
- **Key symbols/config:** `UpdateContainerResources`, `updateContainerResources`, `updateContainerSpec`.
- **Dependencies/integration:** sandbox/container stores, NRI pre/post update, OCI spec mutation, running task `Update`.
- **Risks/study notes:** Status update transaction serializes with start/update races; deferred rollback restores old spec on failure.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_update_resources_linux.go`
- **Purpose:** Linux-specific OCI resource patching and task resource extraction.
- **Key symbols/config:** `updateOCIResource`, `getResources`; uses `opts.WithResources`.
- **Dependencies/integration:** deep copy utility, CRI runtime config flags for hugetlb behavior.
- **Risks/study notes:** Mutates cloned spec only; behavior depends on `opts.WithResources` merge semantics.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_update_resources_linux_test.go`
- **Purpose:** Verifies Linux resource patching across full/partial/unified updates.
- **Key symbols/config:** `TestUpdateOCILinuxResource`; checks CPU/memory/swap/oom/cpuset/unified map behavior.
- **Dependencies/integration:** cri opts swap-controller availability affects expected swap field.
- **Risks/study notes:** Expectations are controller-sensitive (`SwapControllerAvailable`).

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_update_resources_other.go`
- **Purpose:** Non-Windows/Linux stub for resource update RPC.
- **Key symbols/config:** no-op status transaction; returns success if container exists.
- **Dependencies/integration:** Build-tag portability shim.
- **Risks/study notes:** No real runtime/spec updates.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/container_update_resources_windows.go`
- **Purpose:** Windows-specific OCI resource patching.
- **Key symbols/config:** `updateOCIResource` via `opts.WithWindowsResources`, `getResources` returns `spec.Windows.Resources`.
- **Dependencies/integration:** Deep-copy + Windows runtime spec branch.
- **Risks/study notes:** Similar rollback/update flow depends on caller in shared file.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/events.go`
- **Purpose:** Event-monitor handlers for task/sandbox exits, OOM, and image events.
- **Key symbols/config:** `startSandboxExitMonitor`, `startContainerExitMonitor`, `handleContainerExit`, `criEventHandler.HandleEvent`, `oomMetricsEventOccurred`.
- **Dependencies/integration:** containerd event stream, stores, task delete fallback via task-service, NRI exit hooks, cgroup metrics for OOM verification.
- **Risks/study notes:** Contains nuanced OOM race/systemd-scope commentary; delete/NotFound behavior is critical to avoid shim leaks.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/helpers.go`
- **Purpose:** Shared utility layer for paths, naming, status defaults, userns parsing, label/SELinux helpers, resource copy, and event payload assembly.
- **Key symbols/config:** constants (reasons/dirs), `copyResourcesToStatus`, `parseUsernsIDs`, `hostNetwork`, `getCgroupsPath`, `checkSelinuxLevel`.
- **Dependencies/integration:** runtime config/stores, containerd filters/options, runtime API structs.
- **Risks/study notes:** Userns parser intentionally supports only one mapping line; `sameUsernsConfig` is order-sensitive.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/helpers_linux.go`
- **Purpose:** Linux-only operational helpers (security capability checks, robust removal, cgroup mode, snapshot remap opts).
- **Key symbols/config:** `openLogFile`, `ensureRemoveAll`, `unmountRecursive`, `modifyProcessLabel`, `snapshotterRemapOpts`.
- **Dependencies/integration:** mountinfo/unix/syscall, AppArmor/seccomp, SELinux util, cgroups mode.
- **Risks/study notes:** `ensureRemoveAll` aggressively retries/unmounts to handle EBUSY races; VM runtime list is string-match based.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/helpers_other.go`
- **Purpose:** Generic stubs for non-Linux/Windows.
- **Key symbols/config:** simple `openLogFile`, `ensureRemoveAll`, no-op label/cgroup helpers.
- **Dependencies/integration:** Build fallback.
- **Risks/study notes:** No advanced cleanup semantics.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/helpers_test.go`
- **Purpose:** Tests broad helper behavior (user parsing, env dedup, cleanup, target PID namespace validation, options, resource copy, host-network logic).
- **Key symbols/config:** `TestGetUserFromImage`, `TestEnsureRemoveAll*`, `TestValidateTargetContainer`, `TestCopyResourcesToStatusWindowsAffinity`.
- **Dependencies/integration:** fake CRI service/store setup; runtime-dependent skips.
- **Risks/study notes:** Validates critical guardrails for PID namespace targeting and status/resource projection.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/helpers_windows.go`
- **Purpose:** Windows-specific log file open with share-delete and long-path handling.
- **Key symbols/config:** custom `openLogFile`, `fixLongPath`, simple `ensureRemoveAll`.
- **Dependencies/integration:** direct Win32 syscall usage for file share mode.
- **Risks/study notes:** Long-path normalization intentionally avoids complex relative/`..` conversion.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/helpers_windows_test.go`
- **Purpose:** Tests `hostNetwork` behavior for Windows HostProcess setting.
- **Key symbols/config:** true/false/empty HostProcess cases.
- **Dependencies/integration:** CRI Windows sandbox config.
- **Risks/study notes:** Confirms platform-specific interpretation differs from Linux namespace-mode logic.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/list_metric_descriptors.go`
- **Purpose:** Defines metric descriptor constants and descriptor objects used by CRI metrics APIs.
- **Key symbols/config:** metric group constants; descriptor vars for CPU/memory/network/disk/process/misc/spec.
- **Dependencies/integration:** CRI `runtime.MetricDescriptor`.
- **Risks/study notes:** Label-key construction uses shared slices with defensive copy in some cases.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/list_metric_descriptors_linux.go`
- **Purpose:** Linux implementation of `ListMetricDescriptors`.
- **Key symbols/config:** `getMetricDescriptors` returns grouped map; flattened into response.
- **Dependencies/integration:** uses descriptor vars from shared file.
- **Risks/study notes:** Descriptor list order follows map iteration group order only after flatten logic; currently grouped map is static in function.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/list_metric_descriptors_other.go`
- **Purpose:** Non-Linux `ListMetricDescriptors` stub.
- **Key symbols/config:** returns gRPC `Unimplemented`.
- **Dependencies/integration:** platform gating.
- **Risks/study notes:** Clients must handle API absence outside Linux.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/list_pod_sandbox_metrics.go`
- **Purpose:** Placeholder file for shared package/docs only.
- **Key symbols/config:** none (empty implementation unit).
- **Dependencies/integration:** companions are linux/other build-tag files.
- **Risks/study notes:** No logic here.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/list_pod_sandbox_metrics_linux.go`
- **Purpose:** Linux implementation of pod/container metrics collection for CRI `ListPodSandboxMetrics`.
- **Key symbols/config:** global rate limiter, errgroup concurrency, `collectPodSandboxMetrics`, `collectContainerMetrics`, extractor functions.
- **Dependencies/integration:** cgroup v1/v2 stats decoding, task metrics/spec/PIDs, network namespace IO stats, snapshot/filesystem and `/proc` inspection.
- **Risks/study notes:** Designed to return partial results on many per-item errors; some filesystem/device metrics are explicitly marked potentially incorrect (TODO).

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/list_pod_sandbox_metrics_other.go`
- **Purpose:** Non-Linux stub for pod metrics API.
- **Key symbols/config:** returns gRPC `Unimplemented`.
- **Dependencies/integration:** build-tag fallback.
- **Risks/study notes:** Feature unavailable on non-Linux.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/metrics.go`
- **Purpose:** Registers internal CRI latency/counter metrics (sandbox/container/network operations).
- **Key symbols/config:** timers/counters under namespace `containerd_cri_*`; compatibility op-name constants.
- **Dependencies/integration:** `github.com/docker/go-metrics`.
- **Risks/study notes:** Global init side effect; labels depend on runtime/op type usage consistency in callers.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/nri.go`
- **Purpose:** Adapter exposing CRI service internals to NRI integration layer.
- **Key symbols/config:** `criImplementation` methods for config/stores/metadata key.
- **Dependencies/integration:** NRI consumes these interfaces for lifecycle hooks.
- **Risks/study notes:** Thin bridge; correctness depends on backing store consistency.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/nri_linux.go`
- **Purpose:** Linux NRI hooks for resource update and stop actions.
- **Key symbols/config:** delegates to `updateContainerResources` and `stopContainerRetryOnConnectionClosed`.
- **Dependencies/integration:** ties NRI operations to CRI core logic.
- **Risks/study notes:** Linux-only behavioral binding.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/nri_other.go`
- **Purpose:** Non-Linux NRI no-op implementations for update/stop.
- **Key symbols/config:** returns zero status / nil error.
- **Dependencies/integration:** compile-time stub.
- **Risks/study notes:** NRI action effects absent on non-Linux.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/rdt.go`
- **Purpose:** Optional RDT class resolution from annotations (when built with RDT support).
- **Key symbols/config:** `rdtClassFromAnnotations`, config flag `IgnoreRdtNotEnabledErrors`.
- **Dependencies/integration:** containerd `pkg/rdt`, container/pod annotations during create flow.
- **Risks/study notes:** Can silently downgrade to no class when RDT disabled and ignore flag set.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/rdt_stub.go`
- **Purpose:** `no_rdt` build stub.
- **Key symbols/config:** always returns empty class, nil error.
- **Dependencies/integration:** preserves API shape without RDT feature.
- **Risks/study notes:** Annotation-based RDT policy effectively disabled.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/restart.go`
- **Purpose:** Recovery pipeline after CRI restart: reload sandboxes/containers/images, re-arm monitors, cleanup orphan dirs.
- **Key symbols/config:** `recover`, `loadContainer`, `cleanupOrphanedIDDirs`, `createContainerIO`, `loadContainerTimeout`.
- **Dependencies/integration:** containerd container/task APIs, sandbox service/store, checkpointed status, name indexes, image checks, filesystem layout.
- **Risks/study notes:** Recovery tolerates many inconsistencies with logs + partial continuation; assumptions explicitly documented (no unexpected new containerd objects while CRI down).

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/runtime_config.go`
- **Purpose:** Implements CRI `RuntimeConfig` RPC wrapper.
- **Key symbols/config:** returns `LinuxRuntimeConfiguration` via `getLinuxRuntimeConfig`.
- **Dependencies/integration:** platform-specific backend methods.
- **Risks/study notes:** Non-Linux may return nil Linux config (see other build file).

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/runtime_config_linux.go`
- **Purpose:** Linux runtime config reporting, especially cgroup driver detection.
- **Key symbols/config:** `getCgroupDriver`, runtime handler ordering (default first), `getCgroupDriverFromRuntimeHandlerOpts`.
- **Dependencies/integration:** runtime options decoding (`criconfig.GenerateRuntimeOptions`), systemd detection fallback.
- **Risks/study notes:** Only understands `runcoptions.Options`; unknown runtime options fall back to auto-detect.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/runtime_config_linux_test.go`
- **Purpose:** Tests cgroup driver selection logic across runtime configurations.
- **Key symbols/config:** default runtime precedence, alphabetical fallback, auto-detect behavior.
- **Dependencies/integration:** fake runtime config objects with runcv2/systemd flags.
- **Risks/study notes:** Assertions depend on host systemd presence for auto-detect baseline.

## FILE: `sources/virtualization-containers/containerd/internal/cri/server/runtime_config_other.go`
- **Purpose:** Non-Linux runtime config helper.
- **Key symbols/config:** `getLinuxRuntimeConfig` returns `nil`.
- **Dependencies/integration:** build-tag fallback for `RuntimeConfig`.
- **Risks/study notes:** Linux-only config fields are intentionally absent.

