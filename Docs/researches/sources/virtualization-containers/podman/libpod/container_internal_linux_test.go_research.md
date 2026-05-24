# Research: sources/virtualization-containers/podman/libpod/container_internal_linux_test.go

Source group: `group-034641-c784c8e679b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/libpod/container_inspect_linux.go`
- Purpose: Maps OCI/Linux runtime spec and container config into inspect-facing host config fields (`InspectContainerHostConfig`) on Linux.
- Important symbols/config: `platformInspectContainerHostConfig`, `generateIDMappings`, `inHostPidNS`; computes CPU/memory/pids/blockio fields, capability diffs (`CapAdd`/`CapDrop`), namespace mode strings (`IpcMode`, `PidMode`, `UsernsMode`, `CgroupMode`), cgroup parent/manager, and device list.
- Dependencies: OCI spec types, `capability.ListKnown`, Podman runtime defaults (`DefaultCapabilities`), `util.FindDeviceNodes`, logging via `logrus`.
- Integration role: Feeds `podman inspect` consistency by reconstructing user-facing host settings from state/spec and runtime defaults.
- Risks: Expensive device-node discovery (`FindDeviceNodes`) can fail inspect; capability diff depends on current runtime defaults/privileged mode; namespace mode string derivation has many branches and can drift from CLI expectations.
- Study notes: Track where `blkioDeviceThrottle` and `GetDevices` are defined to complete block I/O/device behavior understanding.

### `sources/virtualization-containers/podman/libpod/container_internal.go`
- Purpose: Core container lifecycle/state/storage internals (start/stop/restart/init/cleanup/mount/export/update), including restart policy and healthcheck interactions.
- Important symbols/config: `setupStorage`, `prepareToStart`, `init`, `start`, `stopInternal`, `waitForConmonToExitAndSave`, `cleanup`, `fullCleanup`, `syncContainer`, `update`; constants `artifactsDir`, `preCheckpointDir`.
- Dependencies: OCI runtime abstraction (`c.ociRuntime.*`), storage service, network setup/teardown, lock manager, hooks executor, systemd notify proxy, healthcheck timer machinery.
- Integration role: Central orchestration layer connecting DB state, runtime state, on-disk OCI spec, networking, volumes, and events.
- Risks: Many race-sensitive paths (unlocking during stop/wait, concurrent cleanup/restart); state transitions are subtle (`Running -> Stopping -> Stopped/Exited`) and tied to restart semantics; partial failures can leave mixed runtime/storage/network state.
- Study notes: Follow call graph around `prepare()`, `initAndStart()`, `cleanupRuntime()`, and `checkExitFile()` to reason about failure recovery guarantees.

### `sources/virtualization-containers/podman/libpod/container_internal_common.go`
- Purpose: Cross-platform (linux/freebsd) shared internals for spec generation, bind mounts, passwd/group injection, DNS/hosts generation, checkpoint/restore helpers, volume ownership/relabel logic.
- Important symbols/config: `generateSpec`, `makeBindMounts`, `resolveWorkDir`, `parseIDMapMountOption`, `parseOptionIDs`, `generatePasswdAndGroup`, `fixVolumePermissionsUnlocked`, `checkpoint`/`restore`/`exportCheckpoint`.
- Dependencies: runtime-tools generator, buildah/overlay/copier, securejoin/path safety, resolvconf/etchosts, rootless ID maps, SELinux/AppArmor, CDI registry, CRIU helpers and metadata.
- Integration role: Builds final OCI spec and filesystem/network bind context before runtime create; also owns migration/checkpoint data packaging and restoration.
- Risks: Very high complexity and option interaction surface (`idmap`, `U`, `z/Z`, overlay, subpath, rootless mappings); security-sensitive path handling and relabel/chown behavior; checkpoint import/export has many conditional artifacts and cleanup branches.
- Study notes: Prioritize deep read of `generateSpec` phases and `restore` flow; they are key integration chokepoints.

### `sources/virtualization-containers/podman/libpod/container_internal_freebsd.go`
- Purpose: FreeBSD-specific container internals implementing platform hooks for prepare/network/ns/cgroup/path behavior.
- Important symbols/config: `prepare`, `cleanupNetwork`, `addNetworkNamespace`, `addSharedNamespaces`, `jailName`, FreeBSD stubs (`mountSHM`, cgroup-related no-ops).
- Dependencies: FreeBSD jail/vnet annotations (`org.freebsd.*`), rootless ID map availability checks, runtime netns create/teardown.
- Integration role: Satisfies shared lifecycle/spec-generation interfaces with FreeBSD semantics and reduced Linux-only features.
- Risks: Multiple no-op/stubbed features (SHM mount, cgroups paths, masked paths) can diverge in behavior vs Linux; `safeMountSubPath` is non-binding join-only on FreeBSD path.
- Study notes: Compare with Linux file to identify portability gaps and intentional behavior differences.

### `sources/virtualization-containers/podman/libpod/container_internal_linux.go`
- Purpose: Linux-specific implementations for mounts, namespaces, cgroups, SHM, systemd mounts, secure subpath mounting, and hostname handling.
- Important symbols/config: `prepare`, `cleanupNetwork`, `getOCICgroupPath`, `addSharedNamespaces`, `setupSystemd`, `safeMountSubPath`, `makePlatformMtabLink`, `hasCapSysResource` (cached).
- Dependencies: `unix` mount/unmount/pidfd, cgroups helpers, SELinux label formatting, rootless ID map split logic, OCI generator.
- Integration role: Provides Linux runtime-critical behavior invoked by shared lifecycle/spec code; especially network namespace and cgroup path wiring.
- Risks: Namespace/cgroup path rules are policy-heavy and rootless-dependent; fallback paths when pidfd unavailable; bind/subpath mount correctness is security-critical.
- Study notes: Examine interaction between `getOCICgroupPath` and runtime cgroup manager settings; also review `addSharedNamespaces` for host/UTS env behavior.

### `sources/virtualization-containers/podman/libpod/container_internal_linux_test.go`
- Purpose: Unit tests for Linux-adjacent parsing and passwd/group entry generation logic.
- Important symbols/config: `TestGenerateUserPasswdEntry`, `TestGenerateUserGroupEntry`, `TestParseCgroupPath`.
- Dependencies: `testify/assert`, minimal constructed `Container` objects with fake mountpoints.
- Integration role: Guards formatting/parsing behavior for generated passwd/group lines and cgroup path parser edge cases.
- Risks: Tests are targeted and do not cover broader lifecycle interactions; relies on non-existent mountpoint behavior for lookup fallbacks.
- Study notes: `parseCgroupPath` behavior is tested here but implemented elsewhere; cross-reference to ensure parser assumptions align with runtime inputs.

### `sources/virtualization-containers/podman/libpod/container_internal_test.go`
- Purpose: Shared unit tests for ID-map parsing and post-delete OCI hook execution behavior.
- Important symbols/config: `TestParseOptionIDs`, `TestParseIDMapMountOption`, `TestPostDeleteHooks`.
- Dependencies: `idtools`, storage ID mapping options, temp dir filesystem checks, shell hook executable (`/bin/sh`), `testify/assert`.
- Integration role: Validates tricky mapping syntax (`@` relative ranges, malformed tokens) and ensures poststop hook execution includes expected OCI state payload/cwd.
- Risks: Hook test uses host shell and filesystem side effects; may be environment-sensitive in constrained test runners.
- Study notes: Good reference for intended error conditions in mapping parser.

### `sources/virtualization-containers/podman/libpod/container_linux.go`
- Purpose: Small Linux helper deciding whether networking is effectively disabled.
- Important symbols/config: `networkDisabled(c *Container)`.
- Dependencies: container config flags (`CreateNetNS`, `PostConfigureNetNS`) and OCI namespace list.
- Integration role: Used by broader networking/bind-mount setup to branch hosts/resolv and netns handling.
- Risks: Logic depends on interpretation of absent vs empty-path network namespace entries.
- Study notes: Pair with `hasNetNone` implementations in platform files for full net-none semantics.

### `sources/virtualization-containers/podman/libpod/container_log.go`
- Purpose: Container log reading dispatch and file-tail follow logic across log drivers.
- Important symbols/config: `Runtime.Log`, `Container.ReadLog`, `readFromLogFile`, global `logDrivers` init.
- Dependencies: log driver constants, journald reader (`readFromJournal`), `nxadm/tail`, watch poll duration, container state/wait APIs.
- Integration role: Bridges user-facing `podman logs` options (`since/until/follow`) to backend log sources and lifecycle-aware tail termination.
- Risks: Goroutine/tail lifecycle coordination is delicate; follow mode relies on container state transitions and wait behavior; unsupported drivers return hard errors.
- Study notes: Inspect `logs.GetLogFile`/`logs.NewLogLine` and journald path for full parity across drivers.

