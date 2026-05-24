# Research: sources/virtualization-containers/podman/libpod/oci_conmon_exec_freebsd.go

Source group: `group-034643-ab5691e6fede`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/libpod/oci_conmon_common.go`
- **Purpose:** Main `ConmonOCIRuntime` implementation for Linux/FreeBSD container lifecycle: create/start/update/kill/stop/delete/pause/unpause, attach (stdio + HTTP), checkpoint, runtime info, and conmon pipe protocol handling.
- **Important symbols/config:** `ConmonOCIRuntime` fields (`path`, `conmonPath`, `runtimeFlags`, `supports*`, `exitsDir`, `persistDir`), `newConmonOCIRuntime`, `createOCIContainer`, `sharedConmonArgs`, `HTTPAttach`, `StopContainer`, `readConmonPipeData`, `getPreserveFdExtraFiles`.
- **Dependencies:** Heavy use of `common/pkg/config`, `detach`, `resize`, `version`, `define`, `logs`, `rootless`, `specgenutil`, `util`, `utils`, `idtools`, `unix/syscall`, plus OCI spec and logrus.
- **Integration role:** Core adapter between libpod `Container` state/config and conmon+OCI runtime CLI contract (including fd passing, runtime opts, log-driver wiring, and exit/oom file conventions).
- **Risks & study notes:** High concurrency/race surface (stop path, attach streaming, cleanup races noted in comments), tight coupling to conmon wire protocol (`_OCI_*PIPE`, 1-byte stream prefix), fd leak risk if close paths regress, and nuanced behavior differences by terminal mode/log driver/rootless mapping.

### `sources/virtualization-containers/podman/libpod/oci_conmon_exec_common.go`
- **Purpose:** Exec-session lifecycle over conmon: attached exec, HTTP exec attach, detached exec, exec resize, exec stop/status.
- **Important symbols/config:** `ExecContainer`, `ExecContainerHTTP`, `ExecContainerDetached`, `ExecStopContainer`, `startExec`, `attachExecHTTP`, `prepareProcessExec`, `execPipes`.
- **Dependencies:** `detach`, `resize`, `define`, `lookup`, `pidhandle`, `unix`, OCI `spec.Process` handling, plus shared helpers from `oci_conmon_common.go`.
- **Integration role:** Bridges API-level exec requests to conmon exec mode (`--exec-attach`, `--exec-process-spec`), including attach pipe synchronization and HTTP hijack streaming.
- **Risks & study notes:** Complex multi-goroutine coordination (`holdConnOpen`, `conmonPipeDataChan`, deferred cleanup ordering) is fragile; process-spec generation includes secret env injection and user/group resolution, so permission and identity bugs here can affect exec security.

### `sources/virtualization-containers/podman/libpod/oci_conmon_exec_freebsd.go`
- **Purpose:** FreeBSD exec capability hook stub.
- **Important symbols/config:** `setProcessCapabilitiesExec` no-op implementation.
- **Dependencies:** OCI `spec.Process`, moby `user.ExecUser`.
- **Integration role:** Satisfies cross-platform method contract used by `prepareProcessExec`.
- **Risks & study notes:** Capability tuning is intentionally absent on FreeBSD, so Linux-specific privilege semantics do not apply.

### `sources/virtualization-containers/podman/libpod/oci_conmon_exec_linux.go`
- **Purpose:** Linux-specific exec capability calculation.
- **Important symbols/config:** `setProcessCapabilitiesExec`, `options.Privileged`, `capabilities.BoundingSet()`, container spec-derived caps.
- **Dependencies:** `common/pkg/capabilities`, container stored spec (`specFromState`), moby `ExecUser`.
- **Integration role:** Determines effective/permitted/ambient/inheritable capability sets for exec processes.
- **Risks & study notes:** Logic branches by `execUser.Uid` and whether requested user equals container config user; behavior for non-root alternate users is subtle and should be validated in capability regression tests.

### `sources/virtualization-containers/podman/libpod/oci_conmon_freebsd.go`
- **Purpose:** FreeBSD platform overrides for conmon runtime glue.
- **Important symbols/config:** `createRootlessContainer` unsupported, `withContainerSocketLabel` pass-through, `moveConmonToCgroupAndSignal` start-signal only, `moveToRuntimeCgroup` unsupported.
- **Dependencies:** basic `os/exec`, local pipe helper.
- **Integration role:** Keeps shared runtime code compilable while disabling Linux-only features.
- **Risks & study notes:** Feature gaps are explicit; callers must tolerate unsupported rootless/cgroup behaviors on FreeBSD paths.

### `sources/virtualization-containers/podman/libpod/oci_conmon_linux.go`
- **Purpose:** Linux-specific runtime plumbing: rootless create path, SELinux socket labeling, conmon cgroup placement, OCI resource-to-cgroup conversion.
- **Important symbols/config:** `createRootlessContainer`, `withContainerSocketLabel`, `moveConmonToCgroupAndSignal`, `GetLimits`, `moveToRuntimeCgroup`.
- **Dependencies:** SELinux (`go-selinux`), cgroups/systemd helpers, rootless detection, mount inspection (`storage/pkg/mount`), OCI/cgroups config structs.
- **Integration role:** Supplies Linux-only isolation/cgroup behavior around shared conmon container creation and startup handshake.
- **Risks & study notes:** Mount namespace manipulation is complex (propagation toggles, bind remap, `/sys/kernel` unmount filtering); thread locking/unlocking correctness is critical; cgroup placement failures are often logged not fatal, which can mask resource-isolation drift.

### `sources/virtualization-containers/podman/libpod/oci_missing.go`
- **Purpose:** Fallback `OCIRuntime` implementation when configured runtime is unavailable.
- **Important symbols/config:** `MissingRuntime`, `getMissingRuntime` singleton map+lock, `printError`, selective path methods (`ExitFilePath`, `OOMFilePath`, `PersistDirectoryPath`) still functional.
- **Dependencies:** `define` errors, runtime config tmp dir, logging.
- **Integration role:** Allows libpod to represent legacy containers referencing missing runtimes while making active lifecycle ops fail explicitly.
- **Risks & study notes:** Operational commands hard-fail; only metadata/path operations survive. Good defensive behavior, but user-facing recovery depends on clear error propagation.

### `sources/virtualization-containers/podman/libpod/oci_util.go`
- **Purpose:** Shared OCI helpers: kill timeout constant, OCI error classification, host port reservation sockets.
- **Important symbols/config:** `killContainerTimeout`, `ociError`, `bindPorts`, `bindPort`, `buildSockAddr`, `bindPortV4Fallback`, `getOCIRuntimeError`.
- **Dependencies:** libnetwork `types.PortMapping`, `unix` sockets, regex-based error mapping to `define` sentinel errors.
- **Integration role:** Used by conmon create/stop flows for port reservation and user-friendly runtime error typing.
- **Risks & study notes:** Regex-based error classification can be brittle across runtime message changes; SCTP reservation is intentionally unsupported (info log only), which may surprise users expecting parity.

### `sources/virtualization-containers/podman/libpod/options.go`
- **Purpose:** Large option-constructor layer for runtime/container/pod/volume creation (`RuntimeOption`, `CtrCreateOption`, etc.) with validation and config mutation.
- **Important symbols/config:** Numerous `With*` functions; especially relevant here: `WithConmonPath`, `WithRuntimeFlags`, `WithCgroupsMode`, `WithLogDriver`, `WithLogPath`, `WithPreserveFD(s)`, `WithNetNS`, `WithPod*`.
- **Dependencies:** runtime config packages, OCI spec tooling, storage/idmapping, secrets, event policy validation, network types.
- **Integration role:** Primary API surface translating CLI/API intent into persistent libpod config consumed later by conmon/pod lifecycle code.
- **Risks & study notes:** Central policy gate; inconsistencies here propagate everywhere. Worth focusing tests on conflicting options, validation boundaries, and defaults that silently alter behavior (network, logging, cgroups, restart policy).

### `sources/virtualization-containers/podman/libpod/pod.go`
- **Purpose:** Pod domain model, static/state structs, getters, and low-level pod/container relationship helpers.
- **Important symbols/config:** `Pod`, `PodConfig`, `podState`, `ResourceLim`, namespace share flags, infra-container helpers, stats collection, lock/update patterns.
- **Dependencies:** pod state backend, lock manager, container inspection/state APIs, `define` statuses.
- **Integration role:** Foundation object used by pod APIs (`pod_api.go`) and inspect/status/top flows.
- **Risks & study notes:** Correct lock + `updatePod()` discipline is critical; stale state or lock misuse can create subtle race bugs in pod-level orchestration.

### `sources/virtualization-containers/podman/libpod/pod_api.go`
- **Purpose:** High-level pod operations: start/stop/restart/pause/unpause/kill/cleanup/status/inspect.
- **Important symbols/config:** `Start`, `stopWithTimeout`, `Cleanup`, `Pause`, `Unpause`, `Restart`, `Kill`, `Inspect`, `startInitContainers`, graph-based `BuildContainerGraph` traversal.
- **Dependencies:** container lifecycle methods, dependency graph helpers, parallel executor, events emission, define error taxonomy.
- **Integration role:** Orchestrates multi-container behavior and partial-failure semantics (`ErrPodPartialFail` + per-container error maps).
- **Risks & study notes:** Ordered dependency operations plus concurrent fan-out can yield partial states; callers must consume both returned error map and aggregate error. Inspect path mixes live container reads and cached config; failures can be intermittent.

### `sources/virtualization-containers/podman/libpod/pod_internal.go`
- **Purpose:** Internal pod lifecycle primitives: construct, update/save DB state, refresh, state reset.
- **Important symbols/config:** `newPod`, `updatePod`, `save`, `refresh`, `resetPodState`.
- **Dependencies:** runtime state backend, lock manager allocation, platform-specific refresh hook.
- **Integration role:** Backend maintenance logic called during runtime startup/recovery.
- **Risks & study notes:** Refresh must correctly rebind locks and platform cgroup state; failures here can invalidate pod usability after daemon/process restart.

### `sources/virtualization-containers/podman/libpod/pod_internal_freebsd.go`
- **Purpose:** FreeBSD platform refresh no-op.
- **Important symbols/config:** `platformRefresh` returns `nil`.
- **Dependencies:** none significant.
- **Integration role:** Satisfies platform hook used by generic `refresh`.
- **Risks & study notes:** No pod cgroup reconstruction on FreeBSD by design.

### `sources/virtualization-containers/podman/libpod/pod_internal_linux.go`
- **Purpose:** Linux pod refresh logic for recreating pod cgroup path.
- **Important symbols/config:** `platformRefresh`, manager switch (`systemd` vs `cgroupfs`), `systemdSliceFromPath`, rootless cgroup checks.
- **Dependencies:** engine config, rootless helpers, define invalid-arg error.
- **Integration role:** Restores pod cgroup metadata post-refresh to keep pod-level resource/control operations coherent.
- **Risks & study notes:** Unknown manager path is fatal; rootless behavior depends on cgroup parent setup and can silently skip path assignment.

### `sources/virtualization-containers/podman/libpod/pod_status.go`
- **Purpose:** Aggregate container states into pod state.
- **Important symbols/config:** `GetPodStatus`, `createPodStatusResults`, mapping to `define.PodState*`.
- **Dependencies:** container status map from `Status()`.
- **Integration role:** Shared status computation for API/inspect surfaces.
- **Risks & study notes:** Mixed-state precedence (`degraded`, `stopped`, `exited`, `errored`) is policy-critical for UX and automation triggers.

### `sources/virtualization-containers/podman/libpod/pod_top_freebsd.go`
- **Purpose:** Pod process listing on FreeBSD via `ps` + jail filtering.
- **Important symbols/config:** `GetPodPidInformation`, descriptor normalization/validation, `execPS` args with `-J`.
- **Dependencies:** container sync/state, jail name lookup, descriptor map (`isDescriptor`).
- **Integration role:** Implements `pod top` equivalent for FreeBSD.
- **Risks & study notes:** Depends on jail-name correctness and descriptor whitelist; invalid descriptor handling is strict.

### `sources/virtualization-containers/podman/libpod/pod_top_linux.go`
- **Purpose:** Pod process listing on Linux via `psgo` joined namespaces.
- **Important symbols/config:** `GetPodPidInformation`, PID collection from running containers, descriptor splitting, `psgo.JoinNamespaceAndProcessInfoByPidsWithOptions`.
- **Dependencies:** `psgo`, rootless mapping option, container sync/state.
- **Integration role:** Implements Linux `pod top` data path with namespace-aware process metadata.
- **Risks & study notes:** Requires accurate running PIDs; failure in any container sync can fail whole request.

### `sources/virtualization-containers/podman/libpod/reset.go`
- **Purpose:** Runtime-wide destructive reset and fallback directory purge (`removeAllDirs`, `Reset`).
- **Important symbols/config:** alive lock usage, ordered deletion of pods/containers/volumes/images/networks, store shutdown cleanup, XDG runtime dir safety checks.
- **Dependencies:** libimage removal API, network backend, storage lockfile/store, blob info cache cleanup, runtime shutdown.
- **Integration role:** Disaster-recovery/admin operation to return podman/libpod to empty state.
- **Risks & study notes:** Highly destructive; partial-failure logging is extensive and errors are accumulated. Safety guard avoids deleting `XDG_RUNTIME_DIR` directly, but path/symlink resolution correctness is important.

### `sources/virtualization-containers/podman/libpod/rlimit_int64.go`
- **Purpose:** FreeBSD build-target alias for resource-limit integer width.
- **Important symbols/config:** `type rlimT int64`.
- **Dependencies:** compile-time build tags only.
- **Integration role:** Normalizes platform-specific `rlim_t` representation for shared code.
- **Risks & study notes:** Small but important ABI portability detail.

### `sources/virtualization-containers/podman/libpod/rlimit_uint64.go`
- **Purpose:** Linux build-target alias for resource-limit integer width.
- **Important symbols/config:** `type rlimT uint64`.
- **Dependencies:** compile-time build tags only.
- **Integration role:** Linux counterpart to FreeBSD `rlimT` typing.
- **Risks & study notes:** Signedness difference vs FreeBSD can matter when converting sentinel/unlimited values; audit casts around rlimit handling.

