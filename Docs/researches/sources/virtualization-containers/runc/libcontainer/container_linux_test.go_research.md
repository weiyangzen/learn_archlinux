# Research: sources/virtualization-containers/runc/libcontainer/container_linux_test.go

Source group: `group-037030-76593040dda3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/libcontainer/README.md`
- Purpose: High-level entrypoint for `libcontainer` usage and architecture assumptions (bootstrap/init split, `nsenter`, CRIU support).
- Important symbols/configuration: `init` argv contract, `/proc/self/exe` re-exec model, CRIU minimum version (`>=1.5.2`).
- Dependencies: `nsenter`, `init.go`/`init_linux.go`, CRIU.
- Integration role: Onboarding map for consumers embedding libcontainer, plus links to executable examples.
- Risks: Users can miss the required init/bootstrap wiring and break container startup.
- Study notes: Read this first, then `example_test.go`, then `init_linux.go` to connect concept to implementation.

### FILE: `sources/virtualization-containers/runc/libcontainer/SPEC.md`
- Purpose: Versioned behavioral spec for container setup, runtime defaults, and lifecycle actions.
- Important symbols/configuration: Namespace flags, required mounts/devices, cgroup subsystems, Intel RDT schema, capability defaults, sync pipe on FD 3, API actions (`Pause`, `Exec`, `Set`, etc.).
- Dependencies: Linux kernel features (namespaces, cgroups, pivot_root/chroot, seccomp, LSM), CRIU-adjacent behavior.
- Integration role: Policy contract that implementation files (`init_linux.go`, `container_linux.go`, mount/network code) are expected to satisfy.
- Risks: Some content is “planned additions”; readers must distinguish implemented vs aspirational behavior.
- Study notes: Use as invariant checklist when auditing runtime behavior and security posture.

### FILE: `sources/virtualization-containers/runc/libcontainer/cmd_clone.go`
- Purpose: Safe clone helper for `exec.Cmd` to allow restart attempts without reusing a started command.
- Important symbols/configuration: `cloneCmd(*exec.Cmd)`, explicit omission of `Process`, `ProcessState`, `Err`.
- Dependencies: Go `os/exec`; motivated by Go 1.26 `cmd.Start` single-use enforcement.
- Integration role: Used in process startup fallback paths (notably cgroupfd fallback in `process_linux.go`).
- Risks: Future `exec.Cmd` field changes can make this partial copy stale.
- Study notes: Track when Go adds `exec.Cmd.Clone` and replace this shim.

### FILE: `sources/virtualization-containers/runc/libcontainer/console_linux.go`
- Purpose: Allocate/verify PTY pair safely and wire container stdio/`/dev/console`.
- Important symbols/configuration: `checkPtmxHandle`, `getPtyPeer` fallback for pre-`TIOCGPTPEER`, `safeAllocPty`, `mountConsole`, `dupStdio`.
- Dependencies: `containerd/console`, `x/sys/unix`, internal `linux`, `pathrs`, `sys.VerifyInode`, mount helpers.
- Integration role: Called from init path (`setupConsole`) to prevent unsafe PTY handling and namespace escape primitives.
- Risks: Kernel-version branch complexity; PTY ioctls may vary, requiring robust fallback validation.
- Study notes: Security-sensitive file: inode and devpts validation logic is central.

### FILE: `sources/virtualization-containers/runc/libcontainer/container.go`
- Purpose: Core public type definitions for container status and base state serialization.
- Important symbols/configuration: `Status` enum (`Created/Running/Paused/Stopped`), `BaseState` JSON fields.
- Dependencies: `configs.Config`, `time.Time`.
- Integration role: Shared schema consumed by Linux-specific state and persisted `state.json`.
- Risks: Any enum/string drift affects OCI state mapping and external tooling expectations.
- Study notes: Baseline for understanding status transitions in `container_linux.go`.

### FILE: `sources/virtualization-containers/runc/libcontainer/container_linux.go`
- Purpose: Main Linux container lifecycle engine (start/run/exec/signal/pause/resume/state/stats/update).
- Important symbols/configuration: `Container` struct, `State`, `start`, `newParentProcess`, `bootstrapData`, exec FIFO logic, `signalAllProcesses` path, `saveState`.
- Dependencies: `cgroups`, `intelrdt`, `runtime-spec`, `netlink`, `exeseal`, `system`, `utils`, hooks.
- Integration role: Orchestrator connecting init subprocess, cgroups/RDT, state persistence, hooks, stats, namespace/bootstrap metadata.
- Risks: High concurrency and race surface (process liveness, FIFO timing, state refresh); security-critical FD/exec handling paths.
- Study notes: Follow call chain `Run/Start -> newParentProcess -> init/setns process -> sync/state`.

### FILE: `sources/virtualization-containers/runc/libcontainer/container_linux_test.go`
- Purpose: Unit coverage for PID listing, state assembly, and post-`Set` state persistence.
- Important symbols/configuration: `mockCgroupManager`, `mockProcess`, tests for namespace path generation and memory resource update.
- Dependencies: `testing`, `system.Stat`, `configs`, `cgroups`.
- Integration role: Verifies behavior of `Container.Processes`, `State`, and `Set` update path without real cgroups/processes.
- Risks: Mock behavior can diverge from real manager semantics.
- Study notes: Good reference for expected `State` content and namespace path mapping.

### FILE: `sources/virtualization-containers/runc/libcontainer/criu_disabled_linux.go`
- Purpose: Build-tagged stub when compiled with `runc_nocriu`.
- Important symbols/configuration: `ErrNoCR`, `Restore`, `Checkpoint` returning disabled error.
- Dependencies: Go build tags.
- Integration role: Keeps API stable while disabling checkpoint/restore functionality.
- Risks: Consumers may assume CRIU support exists unless error is handled explicitly.
- Study notes: Confirm build flags in distribution pipelines.

### FILE: `sources/virtualization-containers/runc/libcontainer/criu_linux.go`
- Purpose: Full checkpoint/restore implementation via CRIU RPC worker mode.
- Important symbols/configuration: CRIU version/feature checks, external namespace handling, mount prep, descriptor save/restore, notifications, cgroup mode mapping, lazy-pages/status-fd handling.
- Dependencies: `go-criu/v7`, protobuf RPC types, cgroups, path security helpers, seccomp/cmsg plumbing.
- Integration role: Extends `Container` with live migration and restore lifecycle, including hook and state transitions.
- Risks: Very high complexity; kernel/CRIU version coupling, FD lifecycle bugs, namespace/cgroup mismatches can cause subtle restore failures.
- Study notes: Start with `Checkpoint` and `Restore` top-level flows, then `criuSwrk` notification loop.

### FILE: `sources/virtualization-containers/runc/libcontainer/criu_opts_linux.go`
- Purpose: User-facing option schema for CRIU operations.
- Important symbols/configuration: `CriuOpts`, `ManageCgroupsMode`, lazy-pages/page-server/LSM fields.
- Dependencies: Used by CRIU runtime code.
- Integration role: Contract between CLI/higher-level runtime and CRIU execution logic.
- Risks: Invalid combinations only caught later during runtime checks.
- Study notes: Map each field to where it is consumed in `criu_linux.go`.

### FILE: `sources/virtualization-containers/runc/libcontainer/env.go`
- Purpose: Normalize and validate process environment before `exec`.
- Important symbols/configuration: `prepareEnv`, duplicate-key resolution (last wins), `PATH` propagation, `HOME` fallback via passwd lookup.
- Dependencies: `moby/sys/user`, `logrus`, `os.Setenv`.
- Integration role: Called during `finalizeNamespace` in init path.
- Risks: Mutates parent process `PATH` in current process context; malformed env rejection affects startup.
- Study notes: Security and compatibility boundary for env injection behavior.

### FILE: `sources/virtualization-containers/runc/libcontainer/env_test.go`
- Purpose: Table tests for env deduplication and HOME semantics.
- Important symbols/configuration: cases around duplicate `HOME`, empty `HOME`, nil/empty env.
- Dependencies: `testing`, `os/user`, `slices`.
- Integration role: Guards behavior relied on by container init execution.
- Risks: Depends on host user lookup values.
- Study notes: Useful for expected deterministic env ordering rules.

### FILE: `sources/virtualization-containers/runc/libcontainer/error.go`
- Purpose: Shared package-level sentinel errors for container lifecycle.
- Important symbols/configuration: `ErrNotRunning`, `ErrNotPaused`, `ErrCgroupNotExist`, etc.
- Dependencies: Standard `errors`.
- Integration role: Common error contract across factory/container/process paths.
- Risks: Callers often rely on `errors.Is`; changing meanings is API-breaking.
- Study notes: Keep handy when auditing error handling branches.

### FILE: `sources/virtualization-containers/runc/libcontainer/example_test.go`
- Purpose: End-to-end usage example for creating/running/managing a container with libcontainer.
- Important symbols/configuration: config construction (namespaces, mounts, cgroups, uid/gid maps, devices), `Create`, `Run`, `Destroy`, lifecycle API calls.
- Dependencies: `cgroups`, `specconv`, `nsenter`, unix constants.
- Integration role: Canonical integration example for embedders.
- Risks: Example paths and IDs are placeholders; not copy-paste runnable without host setup.
- Study notes: Practical map from spec concepts to concrete config fields.

### FILE: `sources/virtualization-containers/runc/libcontainer/factory_linux.go`
- Purpose: Container factory (`Create`, `Load`) and ID/state validation/persistence bootstrapping.
- Important symbols/configuration: `validateID`, `stateFilename`, cgroup emptiness/frozen checks, secure path joins.
- Dependencies: `cgroups/manager`, `intelrdt`, config validation, `pathrs`.
- Integration role: Entry point for constructing `Container` objects and reconstructing from state.
- Risks: ID validation and path-join correctness are security-critical; cgroup preexistence checks can race.
- Study notes: Read with `factory_linux_test.go` and `loadState` consumers.

### FILE: `sources/virtualization-containers/runc/libcontainer/factory_linux_test.go`
- Purpose: Tests for loading missing/existing containers and hook deserialization behavior.
- Important symbols/configuration: `ErrNotExist` expectation, state fixture with hooks including unserializable hook.
- Dependencies: `testing`, `utils.WriteJSON`, `runtime-spec`.
- Integration role: Confirms load-path resilience and expected config reconstruction.
- Risks: Primarily serialization-shape coverage, not runtime state correctness under real processes.
- Study notes: Highlights hook serialization edge case handling.

### FILE: `sources/virtualization-containers/runc/libcontainer/init_linux.go`
- Purpose: Implementation of `runc init` stage logic and privileged setup inside container namespaces.
- Important symbols/configuration: `Init/startInitialization/containerInit`, env FD contract (`_LIBCONTAINER_*`), `finalizeNamespace`, `setupUser`, `setupConsole`, sync protocol helpers.
- Dependencies: cgroups, capabilities, netlink, path safety, sync sockets, runtime-spec hooks.
- Integration role: Child-side executor for configuration application before final `execve`.
- Risks: Most security-critical file; handles user switch, cwd verification (CVE-related), caps, FD sanitization, sync correctness.
- Study notes: Follow lifecycle in strict order: fd/env parse -> decode config -> init type dispatch -> namespace finalization.

### FILE: `sources/virtualization-containers/runc/libcontainer/message_linux.go`
- Purpose: Netlink attribute message encoders for bootstrap payload to init stage.
- Important symbols/configuration: attr constants (`CloneFlagsAttr`, `NsPathsAttr`, etc.), `Int32msg`, `Bytemsg`, `Boolmsg`.
- Dependencies: `vishvananda/netlink/nl`, `x/sys/unix`.
- Integration role: Serialization backend for `bootstrapData` in `container_linux.go`.
- Risks: Length/alignment issues can break init bootstrap; uses panic wrapper for oversize bytemsg.
- Study notes: Keep in sync with decoder expectations in nsenter/bootstrap side.

### FILE: `sources/virtualization-containers/runc/libcontainer/mount_linux.go`
- Purpose: Mount/unmount wrappers with rich error context and mount-fd creation (open_tree/idmapped mounts).
- Important symbols/configuration: `mountViaFds`, `mountError`, `stringifyMountFlags`, `mountFd`, `mountSourceType`.
- Dependencies: `x/sys/unix`, config mounts, userns handle helper, proc-thread-self fd utilities.
- Integration role: Core mount abstraction used during rootfs and console setup; enables safer fd-based mounting.
- Risks: Kernel feature variability (open_tree, mount_setattr idmap); incorrect flags can produce subtle mount topology issues.
- Study notes: Central for understanding modern mount API adoption and fallback behavior.

### FILE: `sources/virtualization-containers/runc/libcontainer/mount_linux_test.go`
- Purpose: Unit tests for mount-flag stringification.
- Important symbols/configuration: coverage for known flags, unknown bits, mixed combinations.
- Dependencies: `testing`, unix flag constants.
- Integration role: Ensures mount error diagnostics stay readable and stable.
- Risks: Limited to formatting, not mount behavior.
- Study notes: Useful when interpreting mount failure logs.

### FILE: `sources/virtualization-containers/runc/libcontainer/network_linux.go`
- Purpose: Network strategy registry, loopback implementation, interface stats, and netns device move helper.
- Important symbols/configuration: `networkStrategy`, `getNetworkInterfaceStats`, `devChangeNetNamespace`.
- Dependencies: `vishvananda/netlink`, `netns`, unix rtnetlink attrs, configs/types.
- Integration role: Used by init and stats paths for container network setup and reporting.
- Risks: Netlink operations are failure-prone/racy; preserving addresses across namespace moves is nuanced.
- Study notes: `devChangeNetNamespace` is advanced path for moving host devices into container netns safely.

### FILE: `sources/virtualization-containers/runc/libcontainer/notify_linux.go`
- Purpose: cgroup v1 memory event registration (OOM and pressure) via eventfd + `cgroup.event_control`.
- Important symbols/configuration: `registerMemoryEvent`, `notifyOnOOM`, `notifyMemoryPressure`, `PressureLevel`.
- Dependencies: `x/sys/unix`, cgroup v1 control files.
- Integration role: Exposes async notifications via channels to callers.
- Risks: Relies on legacy cgroup v1 interfaces; goroutine lifecycle must handle cgroup teardown cleanly.
- Study notes: Compare with v2 implementation for semantic differences.

### FILE: `sources/virtualization-containers/runc/libcontainer/notify_linux_test.go`
- Purpose: Tests notification channel behavior and fd cleanup for v1 memory events.
- Important symbols/configuration: synthetic eventfd writes, channel close expectations after cgroup removal.
- Dependencies: `testing`, unix syscalls, temp files.
- Integration role: Verifies correctness of async signaling and resource cleanup.
- Risks: Timing-sensitive; potential flakiness in short timeout environments.
- Study notes: Good reference for expected channel semantics.

### FILE: `sources/virtualization-containers/runc/libcontainer/notify_v2_linux.go`
- Purpose: cgroup v2 OOM notification implementation using inotify on `memory.events` and `cgroup.events`.
- Important symbols/configuration: `registerMemoryEventV2`, `notifyOnOOMV2`.
- Dependencies: `inotify`, `fscommon.GetValueByKey`, logrus.
- Integration role: v2 backend selected in `Container.NotifyOOM`.
- Risks: inotify event parsing and cgroup file semantics can vary; error paths close channel silently.
- Study notes: Distinct approach from v1 (no eventfd/cgroup.event_control).

### FILE: `sources/virtualization-containers/runc/libcontainer/process.go`
- Purpose: Public process model passed into container start/exec plus minimal process control API.
- Important symbols/configuration: `Process` fields (args/env/uid/gid/caps/seccomp-adjacent fields, cgroup subpaths, scheduler/ioprio/affinity), `Wait/Pid/Signal`.
- Dependencies: `configs`, `os`, `io`.
- Integration role: User input object merged with container config in `newInitConfig`.
- Risks: Many override semantics; misuse can produce unexpected privilege/resource behavior.
- Study notes: Read comments carefully for precedence over `configs.Config`.

### FILE: `sources/virtualization-containers/runc/libcontainer/process_linux.go`
- Purpose: Parent/init/setns process orchestration, sync protocol handling, cgroup placement, fd passing, and mount source helper goroutine.
- Important symbols/configuration: `parentProcess` interface, `initProcess`/`setnsProcess`, `start` flows, `prepareCgroupFD`, `addIntoCgroup*`, `goCreateMountSources`, seccomp listener fd transfer.
- Dependencies: `os/exec`, `cgroups/fs2`, unix clone3/cgroupfd/pidfd APIs, logs, userns helpers.
- Integration role: Execution backbone connecting `Container.start` to actual child lifecycle and parent-child synchronization.
- Risks: Very high race/ordering sensitivity (sync states, cgroup joins, fd passing, affinity resets).
- Study notes: Trace both branches separately: `initProcess.start` (create) and `setnsProcess.start` (exec).

### FILE: `sources/virtualization-containers/runc/libcontainer/restored_process.go`
- Purpose: Process wrappers for restored/non-child processes loaded from state.
- Important symbols/configuration: `restoredProcess`, `nonChildProcess`, limited operation support, `newRestoredProcess`.
- Dependencies: `system.Stat`, `os/exec`.
- Integration role: Allows `Load`/CRIU restore to fit `parentProcess` interface despite lacking normal parent-child relationship.
- Risks: `wait`/`terminate` semantics are constrained or unavailable; callers must handle capability differences.
- Study notes: Important when reasoning about post-restore and out-of-process container control behavior.

