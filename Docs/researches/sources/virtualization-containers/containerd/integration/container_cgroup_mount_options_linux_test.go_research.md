# Research: sources/virtualization-containers/containerd/integration/container_cgroup_mount_options_linux_test.go

Source group: `group-028440-470ebe699676`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/integration/addition_gids_test.go`
- **Purpose:** Validates CRI user/group resolution against Docker-like semantics (`--user`, `--group-add`) by asserting `id` output in container logs.
- **Key symbols/config:** `TestAdditionalGids`, `WithRunAsUser`, `WithRunAsGroup`, `WithRunAsUsername`, `WithSupplementalGroups`, `WithPodLogDirectory`.
- **Dependencies:** Shared test harness (`PodSandboxConfigWithCleanup`, `ContainerConfig`, `runtimeService`, `Eventually`), BusyBox image, CRI runtime API.
- **Integration role:** Regression coverage for Linux supplemental groups behavior and security-context translation.
- **Risks/study notes:** String-based log assertions are brittle to distro/tooling output changes; timing relies on polling exit state.

## `sources/virtualization-containers/containerd/integration/build_local_containerd_helper_test.go`
- **Purpose:** Builds an in-memory/local plugin-initialized `containerd.Client` for isolated integration tests (not full daemon process).
- **Key symbols/config:** `buildLocalContainerdClient`, `loadPluginOnce`, `tweakPluginInitFunc`, `tweakContentInitFnWithDelayer`, `contentStoreDelayer`, `contentWriterDelayer`.
- **Dependencies:** containerd plugin framework (`ctrdsrv.LoadPlugins`, `plugin.InitContext`), CRI constants/namespace, content store interfaces.
- **Integration role:** Enables deterministic tests for pull/progress behavior by injecting plugin behavior (e.g., delayed content commit).
- **Risks/study notes:** Global `sync.Once` plugin loading can couple tests; plugin URI string matching is fragile; altered init functions must preserve plugin invariants.

## `sources/virtualization-containers/containerd/integration/build_local_containerd_helper_test_linux.go`
- **Purpose:** Linux-only blank imports to register required plugins for in-memory services.
- **Key symbols/config:** blank imports for `imageverifier`, `sandbox`, `services/sandbox`, `overlay snapshotter`, `streaming`.
- **Dependencies:** containerd plugin registration via `init()`.
- **Integration role:** Prevents `WithInMemoryServices` failures due to missing plugin registrations.
- **Risks/study notes:** Easy to miss when adding new platform-required plugins; failure mode appears indirectly in unrelated tests.

## `sources/virtualization-containers/containerd/integration/container_cgroup_mount_options_linux_test.go`
- **Purpose:** Ensures privileged container creation does not drop host cgroup mount options (`nsdelegate`, `memory_recursiveprot`) on cgroup v2 hosts.
- **Key symbols/config:** `TestPrivilegedContainerCgroupMountOptions`, `mount.Lookup`, `WithPodSecurityContext(true)`, `WithSecurityContext(true)`.
- **Dependencies:** cgroups v3 mode detection, containerd mount parser.
- **Integration role:** Guards host mount-state integrity during privileged workload lifecycle.
- **Risks/study notes:** Environment-sensitive (requires specific host options); skips often in generic CI.

## `sources/virtualization-containers/containerd/integration/container_cgroup_writable_linux_test.go`
- **Purpose:** Verifies `cgroup_writable` runtime setting toggles container cgroup FS writeability.
- **Key symbols/config:** `newContainerdProcess`, config TOML with `cgroup_writable`, `TestContainerCgroupWritable`, `ExecSync mkdir sys/fs/cgroup/...`.
- **Dependencies:** spawned test `containerd` process, CRI remote client, cgroup v2.
- **Integration role:** End-to-end coverage of runtime config plumbing into container mount permissions.
- **Risks/study notes:** Assertion relies on shell error text; sensitive to image shell/tool variants and localization.

## `sources/virtualization-containers/containerd/integration/container_event_test.go`
- **Purpose:** Validates CRI `GetContainerEvents` stream correctness and broadcast consistency across two clients.
- **Key symbols/config:** `TestContainerEvents`, `listenToEventChannel`, `drainContainerEventsChan`, `checkContainerEventResponse`.
- **Dependencies:** streaming CRI API, shared runtime service client, pause image.
- **Integration role:** Ensures event ordering/state snapshots for sandbox/container lifecycle transitions.
- **Risks/study notes:** Potential flakiness from concurrent channels and prior-test event bleed; helper checks container states by index without explicit length guard.

## `sources/virtualization-containers/containerd/integration/container_exec_test.go`
- **Purpose:** Tests `ExecSync` IO drain behavior after exec process exits, especially detached/background jobs.
- **Key symbols/config:** `TestContainerDrainExecIOAfterExit`, two exec commands with different sleep lengths and timeouts.
- **Dependencies:** BusyBox shell semantics, runtime exec implementation.
- **Integration role:** Regression protection for deadlock/timeout behavior in exec stream draining.
- **Risks/study notes:** Timing-sensitive; skipped on Windows due platform capability gap.

## `sources/virtualization-containers/containerd/integration/container_io_leak_linux_test.go`
- **Purpose:** Detects pipe FD leaks in shim after container start failure.
- **Key symbols/config:** `TestContainerIOLeakAfterStartFailed`, `numPipe` using `lsof -p ... | grep pipe`.
- **Dependencies:** external `lsof`, shim PID discovery (`getShimPid`), runc flavor requirement.
- **Integration role:** Low-level resource-leak regression coverage around failed `StartContainer`.
- **Risks/study notes:** Host tooling dependency (`lsof`), grep-based counting is coarse and may miss/overcount.

## `sources/virtualization-containers/containerd/integration/container_log_test.go`
- **Purpose:** Validates CRI log formatting semantics for partial/full tags and max log line splitting.
- **Key symbols/config:** `TestContainerLogWithoutTailingNewLine`, `TestLongContainerLog`, `checkContainerLog`, `CRIConfig().MaxContainerLogLineSize`.
- **Dependencies:** log path wiring, BusyBox shell, CRI log tags (`runtime.LogTagFull/Partial`).
- **Integration role:** Confirms kubelet-consumable log format contract.
- **Risks/study notes:** Relies on exact line formatting/timestamps; line-size behavior tied to runtime config.

## `sources/virtualization-containers/containerd/integration/container_restart_test.go`
- **Purpose:** Verifies container recreation/start works after normal stop/remove and after failed start.
- **Key symbols/config:** `TestContainerRestart`, `TestFailedContainerRestart`.
- **Dependencies:** pause image, standard lifecycle APIs.
- **Integration role:** Ensures cleanup paths leave no stale state preventing same-name recreation.
- **Risks/study notes:** Mostly happy-path; weak on detailed failure classification.

## `sources/virtualization-containers/containerd/integration/container_stats_test.go`
- **Purpose:** Broad CRI stats coverage: single container, consumed-memory growth, list/filter behavior, sysfs mount mode for privileged combinations.
- **Key symbols/config:** `TestContainerStats`, `TestContainerConsumedStats`, `ListContainerStats` filter tests, `testStats`, `TestContainerSysfsStatsWithPrivilegedPod`.
- **Dependencies:** multiple images (Pause/ResourceConsumer/BusyBox), platform branches, `Eventually`.
- **Integration role:** Core validation for metrics API correctness and resource metadata integrity.
- **Risks/study notes:** High flake risk from timing/metrics lag; filter tests duplicate setup heavily; some Windows-specific timing caveats are noted.

## `sources/virtualization-containers/containerd/integration/container_stop_signal_test.go`
- **Purpose:** Tests custom container stop signals and default stop signal behavior.
- **Key symbols/config:** `TestContainerStopSignals`, `TestDefaultContainerStopSignal`, `WithStopSignal`, helper `writeStopSignalScript`.
- **Dependencies:** BusyBox shell traps, log path parsing via shared `checkContainerLog`.
- **Integration role:** Verifies stop signal propagation into runtime status and process handling.
- **Risks/study notes:** Signal-trap script correctness is critical; non-Windows only.

## `sources/virtualization-containers/containerd/integration/container_stop_test.go`
- **Purpose:** Covers container stop semantics in shared PID modes and cancellation behavior of `StopContainer` RPC contexts.
- **Key symbols/config:** `TestSharedPidMultiProcessContainerStop`, `TestContainerStopCancellation`, raw gRPC client via `RawRuntimeClient`.
- **Dependencies:** namespace options (`WithHostPid`, `WithPodPid`), context timeouts.
- **Integration role:** Ensures stop semantics are robust under multiprocess containers and client-side cancellation.
- **Risks/study notes:** Timing-sensitive; asserts running/exited state windows with `Consistently`.

## `sources/virtualization-containers/containerd/integration/container_tty_leak_linux_test.go`
- **Purpose:** Detects TTY FD leaks in shim during exec and container teardown.
- **Key symbols/config:** `TestContainerTTYLeakAfterExit`, `numTTY` (`lsof ... | grep ptmx`), SPDY exec stream via `client-go/remotecommand`.
- **Dependencies:** shim connection helpers, external `lsof`, k8s SPDY executor.
- **Integration role:** Regression coverage for PTY lifecycle correctness.
- **Risks/study notes:** Heavy integration surface (CRI + exec streaming + host tools); prone to environment/tooling variance.

## `sources/virtualization-containers/containerd/integration/container_update_resources_test.go`
- **Purpose:** Validates memory and swap resource updates in OCI spec, cgroup runtime state, and CRI status.
- **Key symbols/config:** `TestUpdateContainerResources_MemorySwap`, `_MemoryLimit`, `_StatusUpdated`; helpers `getCgroup*LimitForTask`, `isSwapLikelyEnabled`.
- **Dependencies:** cgroups v1/v2 APIs, containerd client task access, `criopts.SwapControllerAvailable`.
- **Integration role:** Ensures `UpdateContainerResources` consistency across declarative/spec and effective kernel enforcement.
- **Risks/study notes:** Highly host-dependent (swap/accounting); cgroup interpretation differs by v1/v2; skips possible.

## `sources/virtualization-containers/containerd/integration/container_volume_linux_test.go`
- **Purpose:** Ensures overlay snapshotter `volatile` mount option works with image-defined volumes on kernel >=5.10.
- **Key symbols/config:** custom config TOML (`ignore_image_defined_volumes=false`, `mount_options=["volatile"]`), `TestRunContainerWithVolatileOption`.
- **Dependencies:** spawned containerd process, kernel version check, `VolumeOwnership` image.
- **Integration role:** Regression test for snapshotter mount option compatibility with CRI volume handling.
- **Risks/study notes:** Strong kernel/environment dependency; primarily startup/smoke-level assertion.

## `sources/virtualization-containers/containerd/integration/container_volume_test.go`
- **Purpose:** Tests host volume mounts when source path involves symlinks (file, dir, nested cases).
- **Key symbols/config:** helper creators (`createRegularFile`, `fileInSymlinkedFolder`, etc.), `TestContainerSymlinkVolumes`.
- **Dependencies:** host FS symlink behavior, BusyBox `cat`, log path.
- **Integration role:** Ensures secure/functional mount path resolution for symlinked sources.
- **Risks/study notes:** Cross-platform path behavior divergence; assertions are output-content based.

## `sources/virtualization-containers/containerd/integration/container_without_image_ref_test.go`
- **Purpose:** Confirms container lifecycle remains functional after image reference deletion from image service.
- **Key symbols/config:** `TestContainerLifecycleWithoutImageRef`.
- **Dependencies:** BusyBox image, CRI image remove/status APIs.
- **Integration role:** Validates runtime decoupling between running container state and image metadata presence.
- **Risks/study notes:** Does not validate post-remove pulls or GC side effects.

## `sources/virtualization-containers/containerd/integration/containerd_image_test.go`
- **Purpose:** Tests CRI visibility/labeling/pinning of images pulled directly via containerd, namespace isolation behavior, and pause image pin semantics.
- **Key symbols/config:** `TestContainerdImage`, `TestContainerdImageInOtherNamespaces`, `TestContainerdSandboxImage`, `...PulledOutsideCRI`; CRI label keys in `internal/cri/labels`.
- **Dependencies:** containerd client image APIs, CRI image APIs, namespaces, `Eventually/Consistently`.
- **Integration role:** Critical bridge tests between containerd-native image operations and CRI image manager expectations.
- **Risks/study notes:** Eventual consistency timing; cleanup complexity across refs/tags/IDs and namespaces.

## `sources/virtualization-containers/containerd/integration/duplicate_name_test.go`
- **Purpose:** Verifies duplicate sandbox/container name creation is rejected.
- **Key symbols/config:** `TestDuplicateName`.
- **Dependencies:** normal runtime lifecycle APIs.
- **Integration role:** Basic identity uniqueness contract test.
- **Risks/study notes:** Only checks error presence, not error class/message.

## `sources/virtualization-containers/containerd/integration/image_load_test.go`
- **Purpose:** E2E image import test from `docker save` tar via `ctr images import`, then container startup from imported image.
- **Key symbols/config:** `TestImageLoad`, platform-specific skip on WS2025, `--local=true`, explicit `--platform`.
- **Dependencies:** external `docker` and `ctr` CLIs, containerd socket access.
- **Integration role:** Validates interoperability path for offline/imported images outside CRI pull API.
- **Risks/study notes:** Toolchain-dependent and environment-sensitive; skips if Docker absent.

## `sources/virtualization-containers/containerd/integration/image_pull_timeout_test.go`
- **Purpose:** Tests CRI pull progress timeout behavior under multiple edge conditions: delayed commit, locked writers, and stalled transfer.
- **Key symbols/config:** `TestCRIImagePullTimeout` plus subtests; `defaultImagePullProgressTimeout`; local CRI image service init; mirror server + `ioCopyLimiter`.
- **Dependencies:** in-memory containerd client helper, CRI image service internals, HTTP test server, leases/content store.
- **Integration role:** Deep reliability/regression coverage for pull cancellation heuristics and local vs transfer pull paths.
- **Risks/study notes:** Complex concurrency and timing; assertions depend on wrapped errors (`context.Canceled`) and synthetic network behavior.

## `sources/virtualization-containers/containerd/integration/image_volume_linux_test.go`
- **Purpose:** Comprehensive image-volume mount behavior tests: read-only enforcement, SELinux labels, subpath validation, volatile mount option, restart idempotency, userns/idmap support.
- **Key symbols/config:** `TestImageVolumeBasic`, `setupRunningContainerWithImageVolume`, `TestImageVolumeCheckVolatileOption`, `TestImageVolumeSetupIfContainerdRestarts`, `TestImageVolumeWithUserNamespace`.
- **Dependencies:** overlay snapshot service, SELinux, kernel checks, userns/idmap helpers.
- **Integration role:** Major coverage for CRI image-backed volume feature correctness and lifecycle cleanup.
- **Risks/study notes:** High host capability dependency (SELinux, kernel, userns); some assertions rely on exact error substrings.

## `sources/virtualization-containers/containerd/integration/imagefs_info_test.go`
- **Purpose:** Validates `ImageFsInfo` returns populated filesystem usage metadata.
- **Key symbols/config:** `TestImageFSInfo`, `imageService.ImageFsInfo()`.
- **Dependencies:** active sandbox and pulled image to ensure non-empty stats; eventual polling.
- **Integration role:** Confirms CRI image filesystem stats endpoint functionality.
- **Risks/study notes:** Async stats population may cause flakiness; expects exactly one stats entry.

## `sources/virtualization-containers/containerd/integration/issue10244_loopback_linux_test.go`
- **Purpose:** Regression test for loopback interface status with `use_internal_loopback` true/false.
- **Key symbols/config:** `TestIssue10244LoopbackV2`, `checkLoopbackResult`, runtime config cni `use_internal_loopback`.
- **Dependencies:** spawned containerd process, mounted helper binary `/usr/local/bin/loopback-v2`.
- **Integration role:** Verifies pod network setup preserves loopback UP state across config variants.
- **Risks/study notes:** Depends on external helper binary presence and host networking setup.

## `sources/virtualization-containers/containerd/integration/issue10467_linux_test.go`
- **Purpose:** Upgrade migration test for sandbox metadata bucket placement in BoltDB (pre-1.7.21 to current).
- **Key symbols/config:** `TestIssue10467`, release download/bootstrap helpers, BoltDB checks for `k8s.io` root bucket before/after upgrade.
- **Dependencies:** versioned containerd binaries, metadata DB file operations, upgrade scenario scaffolding.
- **Integration role:** Protects backward-compatible data migration correctness during upgrade.
- **Risks/study notes:** Heavyweight test with binary download/runtime orchestration; failure diagnosis may require logs/DB inspection.

## `sources/virtualization-containers/containerd/integration/issue7496_linux_test.go`
- **Purpose:** Reproduces shim leak/race around slow `umount2` during pod stop/remove.
- **Key symbols/config:** `TestIssue7496`, `injectDelayToUmount2` using `strace -e inject=umount2:delay_enter=...`, shim RPC helpers.
- **Dependencies:** `strace` (>=4.22), shim ttrpc access, pause workload.
- **Integration role:** Stress test for shutdown/retry robustness under IO-pressure-like unmount delays.
- **Risks/study notes:** Very environment/tooling-dependent; uses process injection and can be flaky.

## `sources/virtualization-containers/containerd/integration/issue7496_shutdown_linux_test.go`
- **Purpose:** Placeholder/disabled regression for retrying shim `Shutdown` on cancellation edge case.
- **Key symbols/config:** `TestIssue7496_ShouldRetryShutdown` currently `t.Skip`.
- **Dependencies:** failpoint-enabled runtime handler.
- **Integration role:** Documents known gap and intended future coverage.
- **Risks/study notes:** No active protection today because skipped.

## `sources/virtualization-containers/containerd/integration/main_test.go`
- **Purpose:** Core integration test harness: daemon connection lifecycle, shared clients, config/build flags, and reusable config/options/utilities.
- **Key symbols/config:** globals (`runtimeService`, `imageService`, `containerdClient`), `TestMain`, `ConnectDaemons`, `DisconnectDaemons`, `PodSandboxConfig*`, `ContainerConfig*`, `Eventually/Consistently`, process helpers.
- **Dependencies:** CRI remote clients, raw gRPC client, containerd client, SELinux, OS process tools.
- **Integration role:** Foundation layer used by almost all other integration tests.
- **Risks/study notes:** Global mutable state can cause inter-test coupling; helper assumptions (paths, cgroup driver, CLI availability) affect many tests.

## `sources/virtualization-containers/containerd/integration/no_metadata_test.go`
- **Purpose:** Ensures missing metadata in sandbox/container create requests returns errors without destabilizing runtime service.
- **Key symbols/config:** `TestRunPodSandboxWithoutMetadata`, `TestCreateContainerWithoutMetadata`.
- **Dependencies:** CRI API validation path.
- **Integration role:** Input-validation regression checks for minimal malformed requests.
- **Risks/study notes:** Narrow assertions (only error/no-error); no detailed error typing.

## `sources/virtualization-containers/containerd/integration/nri_linux_test.go`
- **Purpose:** Linux-specific NRI networking attribute tests for synchronization and pod lifecycle hooks.
- **Key symbols/config:** `TestNriPluginNetworkingSynchronization`, `TestNriPluginNetworkingLifecycle`, `getNetworkNamespace`, `getNetworkNamespaceIPs`.
- **Dependencies:** NRI test harness from `nri_test.go`, `netns`, `netlink`.
- **Integration role:** Verifies NRI plugin receives accurate pod network namespace/IP data at sync and hook times.
- **Risks/study notes:** Requires working CNI/network namespaces; potential race around namespace teardown on remove hook.

## `sources/virtualization-containers/containerd/integration/nri_test.go`
- **Purpose:** Full NRI integration test framework and broad behavior tests (plugin sync, injection, resource updates, restart interactions).
- **Key symbols/config:** `skipNriTestIfNecessary`, `nriTest` harness, `mockPlugin`, event queue (`eventQ`), numerous `TestNri*` cases.
- **Dependencies:** NRI stub API/socket, CRI runtime service, BusyBox image, SELinux checks.
- **Integration role:** Primary end-to-end validation of CRI↔NRI contract and plugin-driven container adjustments.
- **Risks/study notes:** Complex async/event-driven logic; skip conditions mean coverage may be absent in many environments.

## `sources/virtualization-containers/containerd/integration/oom_linux_test.go`
- **Purpose:** Stress-tests OOM event monitoring and reason/exit-code reporting under repeated concurrent OOM workloads.
- **Key symbols/config:** `TestOOMEventMonitor`, custom containerd config, 8 pods × 10 rounds, memory/swap limits at 15MB.
- **Dependencies:** custom built binaries (`*buildDir`), spawned containerd process, BusyBox.
- **Integration role:** Validates OOM detection pipeline (`ExitCode=137`, `Reason=OOMKilled`) under load.
- **Risks/study notes:** Heavy and timing-sensitive; can be resource-intensive/flaky on constrained hosts.

## `sources/virtualization-containers/containerd/integration/pod_dualstack_test.go`
- **Purpose:** Checks pod network dual-stack behavior by correlating in-container interface output with PodSandboxStatus IP fields.
- **Key symbols/config:** `TestPodDualStack`, regex parsing of `ip`/`ipconfig` output, `AdditionalIps` assertions.
- **Dependencies:** BusyBox image, runtime pod status API, platform-conditional commands.
- **Integration role:** Confirms CRI network status reporting aligns with observed container networking.
- **Risks/study notes:** Regex-based detection may break with command output changes; environment may be single-stack.

## `sources/virtualization-containers/containerd/integration/pod_hostname_test.go`
- **Purpose:** Validates pod hostname behavior for normal and host-network sandboxes, including invalid host-network + custom hostname combination.
- **Key symbols/config:** `TestPodHostname`, `WithPodHostname`, `WithHostNetwork`.
- **Dependencies:** BusyBox, host OS hostname, runtime sandbox/container lifecycle APIs.
- **Integration role:** Verifies hostname propagation rules into env and `/etc/hostname`.
- **Risks/study notes:** Hostname expectations differ by OS (Windows uppercasing).

## `sources/virtualization-containers/containerd/integration/pod_userns_linux_test.go`
- **Purpose:** Extensive user-namespace and idmapped-mount coverage for pods/containers, including permissions, host network interaction, issue regressions, and volume copy-up.
- **Key symbols/config:** `supportsUserNS`, `supportsIDMap`, `TestPodUserNS`, `TestIssue10598`, `TestUsernsVolumeCopyUp`, `supportsRuncIDMap`, `WithPodUserNs`, `WithUserNamespace`.
- **Dependencies:** Linux kernel userns/idmap features, `runc` features API, host FS permissions, multiple test images.
- **Integration role:** Critical validation of userns support across sandbox, mounts, volumes, and process stdio edge cases.
- **Risks/study notes:** Highly capability-dependent with many skip paths; combines security, FS, and runtime behaviors, so diagnosing failures can be multi-layered.

