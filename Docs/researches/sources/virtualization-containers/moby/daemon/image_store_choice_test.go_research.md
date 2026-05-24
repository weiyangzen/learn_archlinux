# Research: sources/virtualization-containers/moby/daemon/image_store_choice_test.go

Source group: `group-032386-5613f8a82deb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/daemon_linux_test.go`
- **Purpose:** Linux-only tests for mount cleanup behavior, root mount propagation cleanup, namespace/address helpers, and Linux isolation validation.
- **Important symbols/config:** `TestCleanupMounts*`, `shouldUnmountRoot`, `setupDaemonRootPropagation`, `cleanupMounts`, `ifaceAddrs`, `createBridge`; large `mountsFixture*` strings model real `/proc/self/mountinfo`.
- **Dependencies:** `mount`, `mountinfo`, `netlink`, Linux netns test utils, `gotest.tools`.
- **Integration role:** Guards daemon shutdown/startup mount handling and bridge address discovery logic in `daemon_unix.go`.
- **Risks covered:** Wrong unmount target selection (only container shm/root should unmount), shared/private/slave propagation mistakes, regressions across aufs/overlay2 mount formats.
- **Study notes:** Root-required tests and propagation tests are high-signal for daemon lifecycle bugs in DIND/rootfs mount trees.

## FILE: `sources/virtualization-containers/moby/daemon/daemon_test.go`
- **Purpose:** Cross-platform daemon unit tests around container lookup, config merge rules, validation paths, symlink resolution, and deterministic ULA network derivation.
- **Important symbols/config:** `GetContainer` matching precedence (name vs partial/full ID), `merge`, `verifyContainerSettings`, `deriveULABaseNetwork`, `resolveSymlinkedDirectory`.
- **Dependencies:** container memory store/view DB, network port types, volume service, runtime OS checks.
- **Integration role:** Ensures API-facing behavior is stable (name/ID resolution, validation errors, config merge semantics).
- **Risks covered:** Ambiguous container identifiers, invalid isolation and port `0/tcp`, symlink-to-file/path handling portability.
- **Study notes:** `TestGetContainer` is the canonical source for lookup precedence rules.

## FILE: `sources/virtualization-containers/moby/daemon/daemon_unix.go`
- **Purpose:** Main Linux/FreeBSD platform implementation for daemon resource validation, cgroups/security defaults, networking/bootstrap, root setup, and runtime helpers.
- **Important symbols/config:** `verifyPlatformContainerResources`, `verifyPlatformContainerSettings`, `adaptContainerSettings`, `parseSecurityOpt`, `determine cgroup driver`, `setupDaemonRootPropagation`, `getDefaultBridgeIPAMConf`, `selectBIP`, `setupRemappedRoot`, `setupSeccompProfile`, `initNetworkController`.
- **Dependencies:** containerd cgroups, libnetwork, sysinfo, netlink, SELinux/AppArmor labels, mount helpers, user/group mapping.
- **Integration role:** Core platform policy layer between API host-config input and OCI/runtime/network concrete behavior.
- **Risks:** Many log-and-continue compatibility branches (especially bridge/IPAM), deprecated `security-opt` separators, host capability-dependent silent downgrades (warnings + field resets).
- **Study notes:** Resource validation mutates input (`resources`) in-place; callers must treat warnings as semantically meaningful.

## FILE: `sources/virtualization-containers/moby/daemon/daemon_unix_test.go`
- **Purpose:** Non-Windows tests for Unix-only helpers: shared namespace ID rewriting, security-opt parsing, resource warnings, and blkio device major/minor extraction.
- **Important symbols/config:** `adaptSharedNamespaceContainer`, `parseSecurityOpt`, `verifyPlatformContainerResources`, `getBlkioWeightDevices`, `getBlkioThrottleDevices`.
- **Dependencies:** SELinux state, sysinfo mock setup, `unix.Mknod` root-required tests.
- **Integration role:** Verifies critical translation/validation paths in `daemon_unix.go` before runtime.
- **Risks covered:** Invalid security options parsing, kernel capability warning behavior, device-node stat interpretation.
- **Study notes:** Tests intentionally assert warnings, not only errors, reflecting daemon’s degrade-on-unsupported policy.

## FILE: `sources/virtualization-containers/moby/daemon/daemon_unsupported.go`
- **Purpose:** Fallback build for unsupported OSes.
- **Important symbols/config:** `checkSystem` hard-fails; network namespace runner is pass-through; basic `getSysInfo`.
- **Dependencies:** minimal (`sysinfo`).
- **Integration role:** Keeps package compile-safe on non-target platforms while explicitly disabling daemon support.
- **Risks:** If selected unexpectedly by build tags, daemon appears functional only until `checkSystem`.
- **Study notes:** Useful as boundary map for platform-specific API surface.

## FILE: `sources/virtualization-containers/moby/daemon/daemon_windows.go`
- **Purpose:** Windows platform implementation for daemon checks, network adoption/sync with HNS, resource validation, and isolation defaults.
- **Important symbols/config:** `verifyPlatformContainerResources` (Windows-specific constraints), `checkSystem` (OS build + services), `initNetworkController`, `setDefaultIsolation`, Hyper-V-aware mount/unmount gating.
- **Dependencies:** `hcsshim`, Windows SCM (`mgr`), libnetwork windows driver, OS version APIs.
- **Integration role:** Bridges Docker network/state to HNS reality; enforces Windows-only resource semantics.
- **Risks:** Best-effort reconcile with HNS may log errors and continue; unsupported resource fields fail fast.
- **Study notes:** Many Unix methods are stubs/no-op by design on Windows (`parseSecurityOpt`, seccomp, remap root).

## FILE: `sources/virtualization-containers/moby/daemon/daemon_windows_test.go`
- **Purpose:** Validates Windows service prerequisite checker.
- **Important symbols/config:** `ensureServicesInstalled` success/error paths with known inbox service and fake services.
- **Dependencies:** Windows service manager and admin privileges.
- **Integration role:** Guards `checkSystem` startup preconditions.
- **Risks covered:** Misleading startup failures due to missing services.
- **Study notes:** Tests assume `"Power"` exists; brittle if service naming assumptions change.

## FILE: `sources/virtualization-containers/moby/daemon/debugtrap_unix.go`
- **Purpose:** Unix SIGUSR1-triggered goroutine stack dump facility.
- **Important symbols/config:** `setupDumpStackTrap`, `stack.DumpToFile`.
- **Dependencies:** `os/signal`, `unix.SIGUSR1`.
- **Integration role:** Operational debugging hook for live daemon.
- **Risks:** Long-running goroutine + unbounded signal handling loop (intentional).
- **Study notes:** Output path is logged; ties into daemon root debug workflows.

## FILE: `sources/virtualization-containers/moby/daemon/debugtrap_unsupported.go`
- **Purpose:** No-op debug trap for unsupported non-Windows/non-Unix targets.
- **Integration role:** Build-tag completeness.
- **Risk/study note:** Explicitly disables trap behavior on those targets.

## FILE: `sources/virtualization-containers/moby/daemon/debugtrap_windows.go`
- **Purpose:** Windows equivalent of stack dump trigger via global Win32 event, not Unix signals.
- **Important symbols/config:** Event name `Global\stackdump-<pid>`, ACL for admins/system, wait loop calling `stack.DumpToFile`.
- **Dependencies:** `golang.org/x/sys/windows`.
- **Integration role:** Allows external trigger of stack dumps on Windows daemons.
- **Risks:** Handle lifetime unmanaged for process lifetime; event creation failures only logged.
- **Study notes:** Security descriptor is explicit to avoid broad access.

## FILE: `sources/virtualization-containers/moby/daemon/delete.go`
- **Purpose:** Container removal pipeline (`docker rm`) with race guards, force semantics, link removal, filesystem/layer cleanup, and event emission.
- **Important symbols/config:** `ContainerRm`, `cleanupContainer`, `rmLink`, `SetRemovalInProgress`, `State.Dead`, `removeMountPoints`, destroy event.
- **Dependencies:** container state machine, layer/image service, containerfs removal, SELinux label release, metrics/events.
- **Integration role:** Central teardown path coordinating runtime, storage, metadata, links, and API-visible state.
- **Risks:** Partial failures after state mutation (e.g., layer release / fs remove) leave tombstoned-but-present artifacts; code tracks/remembers removal errors.
- **Study notes:** Stops stats collection regardless of state; uses fixed 3s stop timeout before force cleanup.

## FILE: `sources/virtualization-containers/moby/daemon/delete_test.go`
- **Purpose:** Tests user-facing removal conflict messages and removal-in-progress conflict behavior.
- **Important symbols/config:** paused/restarting/running container conflict text; double-delete guard.
- **Dependencies:** in-memory daemon/container setup.
- **Integration role:** Protects API error quality and state race handling.
- **Risks covered:** regressions in conflict classification/message hints.
- **Study notes:** Good map of expected UX for `docker rm` failures.

## FILE: `sources/virtualization-containers/moby/daemon/dependency.go`
- **Purpose:** Setter to attach swarmkit dependency store to a container.
- **Important symbols/config:** `SetContainerDependencyStore`.
- **Dependencies:** `swarmkit/agent/exec.DependencyGetter`.
- **Integration role:** Small integration bridge for swarm/executor wiring.
- **Risks:** No synchronization shown here; assumes external safety.
- **Study notes:** Minimal glue API, little standalone logic.

## FILE: `sources/virtualization-containers/moby/daemon/devices.go`
- **Purpose:** Device driver registry and request routing (notably GPUs) into OCI spec updates.
- **Important symbols/config:** `deviceDrivers` global map, `deviceDriver`, `handleDevice`, `getFirstAvailableVendor`, `incompatibleDeviceRequest`.
- **Dependencies:** OCI specs, capabilities matching, daemon config for listings.
- **Integration role:** Abstraction point for vendor-specific device injection without hardcoding in container creation path.
- **Risks:** Global mutable registry; first-match semantics may hide ambiguous capability matches.
- **Study notes:** Explicit driver name bypasses capability matching strictness.

## FILE: `sources/virtualization-containers/moby/daemon/devices_amd_linux.go`
- **Purpose:** AMD GPU device driver registration/update logic using CDI first, runtime env fallback second.
- **Important symbols/config:** `setAMDGPUs`, `createAMDCDIUpdater`, `getAMDDeviceDrivers`, `AMD_VISIBLE_DEVICES`.
- **Dependencies:** CDI cache/vendor list, presence of `amd-container-runtime`.
- **Integration role:** Linux AMD path for `DeviceRequest` handling.
- **Risks:** Vendor detection relies on known vendor list; errors if CDI vendor mismatch.
- **Study notes:** AMD driver intentionally avoids explicit driver variants; uses availability-ordered updater chain.

## FILE: `sources/virtualization-containers/moby/daemon/devices_linux.go`
- **Purpose:** Linux registration bootstrap for GPU drivers.
- **Important symbols/config:** `RegisterGPUDeviceDrivers` (prefers NVIDIA registration; AMD only if NVIDIA absent).
- **Dependencies:** CDI cache and vendor-specific helpers.
- **Integration role:** Entry point called during daemon init for device-driver population.
- **Risks:** Early `return` after NVIDIA means AMD not co-registered.
- **Study notes:** Priority choice is policy, not capability merge.

## FILE: `sources/virtualization-containers/moby/daemon/devices_nonlinux.go`
- **Purpose:** Non-Linux no-op for GPU driver registration.
- **Integration role:** Build-tag boundary.
- **Study note:** Prevents accidental non-Linux device plugin assumptions.

## FILE: `sources/virtualization-containers/moby/daemon/devices_nvidia_linux.go`
- **Purpose:** NVIDIA GPU request handling via CDI and/or legacy runtime hook; composite updater picks first success.
- **Important symbols/config:** `getNVIDIADeviceDrivers`, `injectNVIDIARuntimeHook`, `getRequestedDevicesIDs`, `cdiDeviceInjector`, `NVIDIA_VISIBLE_DEVICES`, `NVIDIA_DRIVER_CAPABILITIES`.
- **Dependencies:** runtime hook binaries, CDI driver registration, OCI hook/env mutation.
- **Integration role:** Main NVIDIA path for `--gpus` style requests in daemon device handling.
- **Risks:** Uses deprecated OCI `Prestart` hooks; behavior depends on host binaries in `PATH`.
- **Study notes:** Composite updater logs joined prior errors when fallback succeeds, aiding diagnostics.

## FILE: `sources/virtualization-containers/moby/daemon/devices_test.go`
- **Purpose:** Tests vendor-selection helper ordering/error behavior.
- **Important symbols/config:** `getFirstAvailableVendor` expected precedence prefers `nvidia.com` over `amd.com` when both present.
- **Integration role:** Locks in vendor priority policy used by AMD CDI path.
- **Risks covered:** Unknown/empty vendor lists.

## FILE: `sources/virtualization-containers/moby/daemon/disk_usage.go`
- **Purpose:** System disk usage aggregation for containers/images/volumes, with duplicate-work suppression and parallel collection.
- **Important symbols/config:** `containerDiskUsage`, `imageDiskUsage`, `localVolumesSize`, `SystemDiskUsage`; `usage*.Do` singleflight-style guards.
- **Dependencies:** container listing, image service, volume service, `errgroup`.
- **Integration role:** Backend for `docker system df`.
- **Risks:** Size fields may be unknown (`-1`), reclaimable approximations depend on metadata availability.
- **Study notes:** Removes image manifest descriptor from container items intentionally to keep response semantics.

## FILE: `sources/virtualization-containers/moby/daemon/errors.go`
- **Purpose:** Typed daemon errors and start-failure exit code mapping logic.
- **Important symbols/config:** `containerNotRunningError`, `objNotFoundError`, `incompatibleDeviceRequest`, `setExitCodeFromError`, exit constants 126/127/128.
- **Dependencies:** gRPC status messages from containerd, syscall strings, `errdefs`.
- **Integration role:** Consistent API error typing + CLI-compatible startup failure behavior.
- **Risks:** Message-fragile heuristics (`contains` checks) for exit-code mapping.
- **Study notes:** Includes explicit `EISDIR -> EACCES` message fudge for docker/cli compatibility.

## FILE: `sources/virtualization-containers/moby/daemon/errors_test.go`
- **Purpose:** Minimal sanity test for `errNotRunning` type detection.
- **Integration role:** Guards one key typed-error path used by exec/remove APIs.
- **Study note:** Coverage is narrow; most error mapping remains behaviorally untested here.

## FILE: `sources/virtualization-containers/moby/daemon/events.go`
- **Purpose:** Daemon event emission APIs for container/plugin/volume/network/daemon and swarm cluster event translation.
- **Important symbols/config:** `Log*Event*` methods, `ProcessClusterNotifications`, `generateClusterEvent`, `eventTimestamp`.
- **Dependencies:** events service bus, swarm watch messages, filter subsystem.
- **Integration role:** Central event pipeline backing `docker events`.
- **Risks:** Best-effort conversion; unknown swarm action kinds are dropped.
- **Study notes:** Container labels are copied into event attributes; daemon API warnings/events share this channel ecosystem.

## FILE: `sources/virtualization-containers/moby/daemon/events_test.go`
- **Purpose:** Verifies label-copy semantics and cluster-event timestamp selection.
- **Important symbols/config:** `TestLogContainerEventCopyLabels`, `TestLogContainerEventWithAttributes`, `TestEventTimestamp`.
- **Integration role:** Protects non-mutation of container labels and deterministic timestamp source behavior.
- **Risks covered:** Attribute overwrite expectations (`labels` override provided map values).

## FILE: `sources/virtualization-containers/moby/daemon/exec.go`
- **Purpose:** Exec lifecycle management: create/start/lookup/cleanup for `docker exec`, including stream attach and cancellation semantics.
- **Important symbols/config:** `ContainerExecCreate`, `ContainerExecStart`, `getExecConfig`, `execCommandGC`, stream attach/copy, event logging.
- **Dependencies:** containerd tasks/exec, stream package, terminal detach keys, error mapping.
- **Integration role:** High-traffic runtime control path for interactive and programmatic exec.
- **Risks:** Concurrency around exec state (`Running`, `ExitCode`, cleanup), attach/start timing races, cancellation kill-path reliability.
- **Study notes:** `getExecConfig` intentionally returns 404 when container already removed even if exec object still exists.

## FILE: `sources/virtualization-containers/moby/daemon/exec_linux.go`
- **Purpose:** Linux-specific exec process option finalization (user resolution, capabilities, AppArmor, rlimits).
- **Important symbols/config:** `getUserFromContainerd`, `execSetPlatformOpt`, privileged caps via `caps.GetAllCapabilities`.
- **Dependencies:** containerd OCI spec opts, AppArmor helpers, daemon rlimit option injection.
- **Integration role:** Platform adapter used by `ContainerExecStart`.
- **Risks:** AppArmor profile precedence can conflict with privileged expectations (noted in tests/comments).
- **Study notes:** Snapshotter vs graphdriver paths resolve exec user differently.

## FILE: `sources/virtualization-containers/moby/daemon/exec_linux_test.go`
- **Purpose:** AppArmor profile selection behavior tests for exec under various container/exec privilege/profile combinations.
- **Important symbols/config:** `TestExecSetPlatformOptAppArmor`.
- **Integration role:** Captures current behavior, including known questionable case for privileged+custom profile.
- **Risks covered:** Silent AppArmor policy drift.
- **Study notes:** Contains explicit FIXME documenting likely bug semantics.

## FILE: `sources/virtualization-containers/moby/daemon/exec_windows.go`
- **Purpose:** Windows exec platform adapter; sets user only for Windows-container images.
- **Important symbols/config:** `execSetPlatformOpt` assigns `p.User.Username`.
- **Integration role:** Minimal Windows specialization for shared exec flow.
- **Risks:** Non-Windows-image-on-Windows edge remains untouched by this function.
- **Study notes:** Deliberately tiny versus Linux path.

## FILE: `sources/virtualization-containers/moby/daemon/export.go`
- **Purpose:** Implements container filesystem export streaming as tar.
- **Important symbols/config:** `ContainerExport`, `containerExport`, dead/removal-in-progress guards, `RWLayer.Mount/Unmount`, tar via `chrootarchive`.
- **Dependencies:** archive/chrootarchive/compression, id mapping, container state/events.
- **Integration role:** Backend for `docker export`.
- **Risks:** Requires RW layer presence; long stream cancellation handled via context and archive close callback.
- **Study notes:** Explicit platform gate denies exporting Windows containers from non-supporting daemon OS.

## FILE: `sources/virtualization-containers/moby/daemon/health.go`
- **Purpose:** Container healthcheck engine: probe execution, monitoring loop, status transitions, logging, and events.
- **Important symbols/config:** `cmdProbe.run`, `monitor`, `handleProbeResult`, defaults (`interval`, `timeout`, `retries`, `startPeriod`), `limitedBuffer`.
- **Dependencies:** exec subsystem, metrics, container health state, event service.
- **Integration role:** Drives `.State.Health` and health-related events used by orchestrators/operators.
- **Risks:** Timeout/cancellation complexity; health status persistence is best-effort (replica commit errors logged).
- **Study notes:** Health probes use internal exec path, so exec subsystem regressions directly impact healthchecks.

## FILE: `sources/virtualization-containers/moby/daemon/health_test.go`
- **Purpose:** Tests health state machine transitions, retries/start-period logic, and empty-command validation.
- **Important symbols/config:** `TestHealthStates`, `TestNoneHealthcheck`, `TestCmdProbeEmptyCommand`.
- **Integration role:** Ensures event emissions align with state transitions.
- **Risks covered:** Incorrect failing streak handling and start-period behavior.
- **Study notes:** Timing-sensitive tests noted as slow/flaky risk (`FIXME` comment).

## FILE: `sources/virtualization-containers/moby/daemon/hosts.go`
- **Purpose:** Registry host resolution/merging with legacy daemon mirror/insecure/TLS cert config.
- **Important symbols/config:** `RegistryHosts`, `mergeLegacyConfig`, `mirrorsToRegistryHosts`, `loadTLSConfig`, `defaultPath=/v2`.
- **Dependencies:** containerd remotes host config, daemon registry service, TLS/x509.
- **Integration role:** Critical pull/push endpoint resolution path.
- **Risks:** Legacy mirror path normalization can produce surprising paths; insecure registry toggles `InsecureSkipVerify`.
- **Study notes:** Cert loading supports `.crt` roots and `.cert`+`.key` client pairs from registry certs dir.

## FILE: `sources/virtualization-containers/moby/daemon/hosts_test.go`
- **Purpose:** Tests legacy mirror URL parsing/normalization into `docker.RegistryHost` entries.
- **Important symbols/config:** `TestMirrorsToHosts`.
- **Integration role:** Preserves compatibility behavior (`/v2` suffix handling).
- **Risks covered:** malformed/partial mirror syntax interpretation drift.

## FILE: `sources/virtualization-containers/moby/daemon/id.go`
- **Purpose:** Loads or atomically creates persistent daemon engine ID.
- **Important symbols/config:** `LoadOrCreateID`, `idFilename="engine-id"`.
- **Dependencies:** `uuid`, `atomicwriter`.
- **Integration role:** Stable daemon identity for events/metadata.
- **Risks:** Read/write permission issues on root dir propagate startup errors.
- **Study notes:** Assumes daemon root dir already exists with correct ownership/permissions.

## FILE: `sources/virtualization-containers/moby/daemon/image_service.go`
- **Purpose:** Defines large transitional `ImageService` interface abstracting image/layer/build operations during containerd image-store migration.
- **Important symbols/config:** Methods across pull/push/delete/load/export/inspect/disk-usage/layer lifecycle/build cache.
- **Dependencies:** daemon image/layer/container abstractions, buildbackend/imagebackend types.
- **Integration role:** Main seam allowing daemon logic to be backend-agnostic between graphdriver and snapshotter/containerd implementations.
- **Risks:** Very broad interface surface increases implementation coupling and migration complexity.
- **Study notes:** Comment explicitly says interface is temporary and unstable.

## FILE: `sources/virtualization-containers/moby/daemon/image_store_choice.go`
- **Purpose:** Chooses image-store mode (containerd vs graphdriver), including explicit/implicit/prior-data semantics and OS-specific defaults.
- **Important symbols/config:** `imageStoreChoice` enum, `determineImageStoreChoice`, `getDriverOverride`, feature flag `containerd-snapshotter`, env vars `DOCKER_DRIVER` and `TEST_INTEGRATION_USE_GRAPHDRIVER`.
- **Dependencies:** config, graphdriver registration/probe, runtime OS.
- **Integration role:** Startup policy decision affecting storage backend and driver selection.
- **Risks:** Multiple precedence layers (feature flags/env/config/prior state) can be non-obvious; wrong choice risks incompatible state access.
- **Study notes:** Non-Windows defaults to containerd, Windows defaults to graphdriver unless overridden.

## FILE: `sources/virtualization-containers/moby/daemon/image_store_choice_test.go`
- **Purpose:** Matrix tests for image-store choice logic across Linux/Windows, env/config/feature combinations, and prior-driver presence.
- **Important symbols/config:** `TestDetermineImageStoreChoice`.
- **Integration role:** Encodes precedence contract for migration-era storage selection behavior.
- **Risks covered:** platform-specific regression in default/explicit selection, env precedence mistakes.

## FILE: `sources/virtualization-containers/moby/daemon/info.go`
- **Purpose:** Implements `SystemInfo` and `SystemVersion` API assembly with tracing, metrics, plugin/security/network/device discovery, and warnings.
- **Important symbols/config:** `SystemInfo`, `SystemVersion`, `fill*` helpers, `moduleVersion`, API security warnings, `fillDiscoveredDevicesFromDrivers`.
- **Dependencies:** sysinfo/mem/kernel/os probes, registry service, plugin/log drivers, device driver registry, tracing/metrics.
- **Integration role:** Canonical daemon introspection surface used by `docker info/version`.
- **Risks:** Best-effort collection logs and continues; output can vary by host state and enabled integrations.
- **Study notes:** `fillDiscoveredDevicesFromDrivers` integrates new device listing API and appends warnings per-driver rather than failing whole info call.

