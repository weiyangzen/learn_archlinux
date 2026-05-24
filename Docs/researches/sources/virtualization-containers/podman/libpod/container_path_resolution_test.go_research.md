# Research: sources/virtualization-containers/podman/libpod/container_path_resolution_test.go

Source group: `group-034642-cc7d577442b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/libpod/container_log_linux.go`
- **Purpose:** Read container logs from `journald` (with optional follow/tail) while co-reading Podman events to avoid log/event races.
- **Important symbols/config:** `readFromJournal`, `journalToLogLine`, `journaldLogOut="6"`, `journaldLogErr="3"`, `logDrivers += journald`; filters on `PODMAN_ID`, `_UID`, `CONTAINER_ID_FULL` or systemd unit.
- **Dependencies/integration:** `sdjournal`, `events.GetNextEntry`, container state sync/lock, rootless UID filtering; feeds `logs.LogLine` to caller channel.
- **Risks:** `--follow` requires journald events backend; strict PRIORITY parsing (`6`/`3`) can reject unusual entries; goroutine exits on parse/filter errors.
- **Study notes:** Tail buffering preserves partial-message grouping; startup state bootstrap avoids missing `Start` event after journal rotation (`--since`/rotation cases).

### `sources/virtualization-containers/podman/libpod/container_log_unsupported.go`
- **Purpose:** Non-systemd Linux/FreeBSD fallback for journald log reading.
- **Important symbols/config:** `readFromJournal(...)` returns `define.ErrOSNotSupported` wrapped.
- **Dependencies/integration:** Selected via build tags (`(linux && !systemd) || freebsd`).
- **Risks:** Any journald-dependent workflow fails here by design.
- **Study notes:** Keeps API shape identical to Linux-systemd implementation.

### `sources/virtualization-containers/podman/libpod/container_path_resolution.go`
- **Purpose:** Resolve container paths to host paths across rootfs, named volumes, and bind mounts.
- **Important symbols/config:** `pathAbs`, `resolvePath`, `findVolume`, `findBindMount`, `isSubDir`, `isPathOnVolume`, `isPathOnMount`; uses `securejoin.SecureJoin`.
- **Dependencies/integration:** Reads `c.config.NamedVolumes`, OCI `Spec.Mounts`, runtime volume lookup; used by copy/stat flows.
- **Risks:** Exact-destination matching for volume/bind detection; path logic is subtle around cleaned/trailing paths.
- **Study notes:** Search walks from deepest path upward, so nested mounts/volumes resolve to the most specific match.

### `sources/virtualization-containers/podman/libpod/container_path_resolution_test.go`
- **Purpose:** Validate `isSubDir` behavior across normal, cleaned, and hostile-relative paths.
- **Important symbols/config:** `TestIsSubDir`.
- **Dependencies/integration:** `testify/assert`.
- **Risks:** Covers only helper semantics, not full `resolvePath`.
- **Study notes:** Good edge coverage for `..`, repeated slashes, and trailing slash normalization.

### `sources/virtualization-containers/podman/libpod/container_secrets_test.go`
- **Purpose:** Verify env-secret injection into OCI process env.
- **Important symbols/config:** `TestInjectEnvSecrets`, test cases for same-name mapping, alias target, and missing secret.
- **Dependencies/integration:** sqlite state helper, `common/pkg/secrets.Manager`, runtime wiring, OCI generator.
- **Risks:** Unit test scope; does not cover broader runtime lifecycle.
- **Study notes:** Confirms `EnvSecrets` map key is env target and secret lookup is by `Secret.Name`.

### `sources/virtualization-containers/podman/libpod/container_stat_common.go`
- **Purpose:** Stat container paths safely, normalize returned container-visible paths, and preserve copy semantics.
- **Important symbols/config:** `statOnHost`, `stat`, `secureStat`; wildcard rejection, `/` -> `/.`, `copy.PreserveBasePath`.
- **Dependencies/integration:** `buildah/copier` (`Stat`, `Eval`), `resolvePath`, `copy.ErrENOENT`, `define.FileInfo`.
- **Risks:** Error-string ENOENT heuristic is brittle; duplicated `len(globStats)` check suggests maintainability issue.
- **Study notes:** Symlink targets are re-rooted to container path space before returning.

### `sources/virtualization-containers/podman/libpod/container_stat_freebsd.go`
- **Purpose:** FreeBSD stat strategy.
- **Important symbols/config:** `statInContainer` delegates to `statOnHost`.
- **Dependencies/integration:** Jail mount-namespace behavior simplifies logic.
- **Risks:** Assumes host stat parity with jail-visible mounts.
- **Study notes:** Running/not-running distinction is unnecessary on FreeBSD here.

### `sources/virtualization-containers/podman/libpod/container_stat_linux.go`
- **Purpose:** Linux stat strategy split by runtime state.
- **Important symbols/config:** `statInsideMount` (join mount namespace), `statInContainer` (running vs not running).
- **Dependencies/integration:** `joinMountAndExec`, `define.ContainerStateRunning`, shared `secureStat`.
- **Risks:** Namespace-join failures can block stat on running containers.
- **Study notes:** Running containers are inspected from inside mount/PID namespace for accuracy.

### `sources/virtualization-containers/podman/libpod/container_top_freebsd.go`
- **Purpose:** Implement `podman top` on FreeBSD via `ps(1)` in jail context.
- **Important symbols/config:** `Top`, `execPS`, global `isDescriptor` map initialized from util descriptors.
- **Dependencies/integration:** `jailName()`, `google/shlex`, `exec.Command("ps", ...)`.
- **Risks:** External `ps` output/args compatibility; scanner reads full stdout/stderr concurrently.
- **Study notes:** If all descriptors are supported AIX descriptors, converts to `ps -o a,b,c`; else passthrough args.

### `sources/virtualization-containers/podman/libpod/container_top_linux.c`
- **Purpose:** cgo helper to safely `fork`/`execve` `ps` after joining namespaces and mounting `/proc`.
- **Important symbols/config:** `special_exit_code=255`, `join_userns`, `fork_exec_ps`, `create_argv`, `set_userns`.
- **Dependencies/integration:** Called from Go reexec path; uses `mount`, `setns`, `execve` with empty env.
- **Risks:** Low-level process/ns errors terminate with special code; memory for argv lifecycle managed manually.
- **Study notes:** Split fork/exec is required because PID namespace semantics activate in child.

### `sources/virtualization-containers/podman/libpod/container_top_linux.go`
- **Purpose:** Linux `Top` implementation with secure host-`ps` path and fallbacks.
- **Important symbols/config:** `podmanTopCommand`, `podmanTopExitCode`, `podmanTopInner`, `execPS`, `execPSinContainer`, `GetContainerPidInformation`.
- **Dependencies/integration:** `psgo` first; fallback to reexec+CGO helper; capability check for `CAP_SYS_PTRACE`; rootless FD handling.
- **Risks:** Complex fallback matrix; command-string output filtering can over-filter lines containing the descriptor string.
- **Study notes:** Reexec hardening includes private mount tree, read-only remount, `NO_NEW_PRIVS`, `PDEATHSIG`, and inherited-FD closure.

### `sources/virtualization-containers/podman/libpod/container_top_unsupported.go`
- **Purpose:** Linux without cgo fallback.
- **Important symbols/config:** `Top` returns “not implemented”.
- **Dependencies/integration:** build-tag-selected stub.
- **Risks:** Feature unavailable in this build mode.
- **Study notes:** Explicitly keeps API surface but no behavior.

### `sources/virtualization-containers/podman/libpod/container_validate.go`
- **Purpose:** Enforce container config invariants before use.
- **Important symbols/config:** `validate`, `validateAutoUpdateImageReference`; checks rootfs/image source, ns/cgroups combinations, DNS conflicts, volume destination conflicts, healthcheck constraints, log-tag/journald coupling, artifact mounts, etc.
- **Dependencies/integration:** `define` errors/constants, `alltransports/docker/shortnames`, artifact store inspect.
- **Risks:** High rule density; regressions likely if new config fields bypass this gate.
- **Study notes:** `Diff`-style mutual exclusion and dependent-option checks are centralized here; auto-update requires fully-qualified docker transport reference.

### `sources/virtualization-containers/podman/libpod/diff.go`
- **Purpose:** Provide layer/image/container filesystem diffs while filtering known container-init paths.
- **Important symbols/config:** `initInodes`, `GetDiff`, `getLayerID`.
- **Dependencies/integration:** storage `Changes`, `libimageRuntime.LookupImage`, storage container lookup, `layers.FullID`.
- **Risks:** Resolution order depends on `define.DiffType`; ambiguous IDs can resolve differently by mode.
- **Study notes:** Filters runtime-generated files like `/etc/hosts`, `/run/.containerenv`, `/proc`, `/sys`.

### `sources/virtualization-containers/podman/libpod/doc.go`
- **Purpose:** Package-level stability disclaimer for `libpod`.
- **Important symbols/config:** Commentary only.
- **Dependencies/integration:** Directs users to HTTP API and Go bindings for stable interfaces.
- **Risks:** None in code; important for integration expectations.
- **Study notes:** Treat `libpod` as internal/unstable API.

### `sources/virtualization-containers/podman/libpod/events.go`
- **Purpose:** Eventer initialization and event emission/read helpers across runtime objects.
- **Important symbols/config:** `newEventer`, `newContainerEvent*`, `NewNetworkEvent`, `NewSystemEvent`, `GetEvents`, `GetExecDiedEvent`, `spawnEventForwarder`.
- **Dependencies/integration:** `libpod/events` backend abstraction; runtime eventer used by container/pod/network/volume/secret paths.
- **Risks:** Forwarder uses periodic polling; dropped/ignored read errors in some best-effort paths.
- **Study notes:** Healthcheck events can embed latest log entry; remove events attempt to include exit code.

### `sources/virtualization-containers/podman/libpod/healthcheck.go`
- **Purpose:** Run healthchecks, update status/log state, and trigger on-failure actions.
- **Important symbols/config:** `HealthCheck`, `runHealthCheck`, `processHealthCheckStatus`, startup HC counters/recreate timer flow, log read/write helpers.
- **Dependencies/integration:** container exec path, systemd timer hooks (`createTimer/startTimer/removeTransientFiles`), events emission.
- **Risks:** Status transitions span runtime state + persisted log; concurrency/locking expectations are strict.
- **Study notes:** Startup HC success can recreate timer and intentionally alter process exit handling (`shutdown.SetExitCode(0)`).

### `sources/virtualization-containers/podman/libpod/healthcheck_config.go`
- **Purpose:** Unified updater abstraction for regular vs startup healthcheck configs.
- **Important symbols/config:** `IHealthCheckConfig`, `HealthCheckConfig`, `StartupHealthCheckConfig`, `GetNewHealthCheckConfig`.
- **Dependencies/integration:** `define.UpdateHealthCheckConfig`, `specgenutil.MakeHealthCheckFromCli`, image manifest health struct.
- **Risks:** Error message/guard around command-set check is easy to misread; behavior differs for startup (`Retries` default 0).
- **Study notes:** `--no-healthcheck` maps regular HC to `Test:["NONE"]` and startup HC to nil.

### `sources/virtualization-containers/podman/libpod/healthcheck_linux.go`
- **Purpose:** Systemd-backed healthcheck timer lifecycle on Linux+systemd.
- **Important symbols/config:** `createTimer`, `startTimer`, `removeTransientFiles`, `disableHealthCheckSystemd`, `hcUnitName`.
- **Dependencies/integration:** `systemd-run`, DBus unit ops, rootless `--user`, global podman args injection.
- **Risks:** External command/DBus failures; transient unit cleanup can partially fail (collected via joined errors).
- **Study notes:** Unit names can include random suffix for run-to-run uniqueness; disabled when interval is 0 or env override set.

### `sources/virtualization-containers/podman/libpod/healthcheck_nosystemd_linux.go`
- **Purpose:** No-systemd Linux healthcheck timer no-op implementation.
- **Important symbols/config:** `createTimer/startTimer/removeTransientFiles` all return nil.
- **Dependencies/integration:** Keeps call sites platform-agnostic.
- **Risks:** No scheduler management in this build mode.
- **Study notes:** Healthchecks still runnable manually; timer lifecycle is disabled.

### `sources/virtualization-containers/podman/libpod/healthcheck_unsupported.go`
- **Purpose:** FreeBSD healthcheck timer no-op implementation.
- **Important symbols/config:** same no-op trio.
- **Dependencies/integration:** Build-tag fallback.
- **Risks:** No systemd-style timer behavior.
- **Study notes:** Mirrors Linux no-systemd semantics.

### `sources/virtualization-containers/podman/libpod/info.go`
- **Purpose:** Build `podman info` data model (version, host, store, plugins, registries).
- **Important symbols/config:** `info`, `hostInfo`, `storeInfo`, `getContainerStoreInfo`, `GetHostDistributionInfo`.
- **Dependencies/integration:** buildah/util/system/store APIs, registries config, runtime/network/lock manager.
- **Risks:** Runtime-wide queries can be expensive; host parsing from `/etc/os-release` is best-effort.
- **Study notes:** Graph options normalize `imagestore` keys for compatibility; host uptime formatted manually.

### `sources/virtualization-containers/podman/libpod/info_freebsd.go`
- **Purpose:** FreeBSD-specific host info helpers.
- **Important symbols/config:** `setPlatformHostInfo` no-op, `getCPUUtilization` via `kern.cp_time`, `timeToPercent`.
- **Dependencies/integration:** `unix.SysctlRaw`.
- **Risks:** Raw buffer parsing relies on expected layout/word size.
- **Study notes:** Returns user/system/idle percentages only.

### `sources/virtualization-containers/podman/libpod/info_linux.go`
- **Purpose:** Linux-specific host/security/cgroup/pasta info and CPU utilization.
- **Important symbols/config:** `setPlatformHostInfo`, `statToPercent`, `getCPUUtilization`.
- **Dependencies/integration:** seccomp/apparmor/selinux/cgroups/rootless/unshare helpers, pasta binary lookup/version.
- **Risks:** `/proc/stat` parser assumes field positions and valid numeric values.
- **Study notes:** Rootless mode includes host UID/GID mappings in output.

### `sources/virtualization-containers/podman/libpod/info_test.go`
- **Purpose:** Validate Linux `statToPercent` parsing and error handling.
- **Important symbols/config:** `Test_statToPercent`.
- **Dependencies/integration:** `testify/assert`.
- **Risks:** Unit-level only; no `/proc/stat` integration test.
- **Study notes:** Confirms precise rounding behavior and parse failures for user/system/idle columns.

### `sources/virtualization-containers/podman/libpod/kube.go`
- **Purpose:** Generate Kubernetes YAML objects (Pod/Service/Deployment/DaemonSet/Job/PVC) from Podman container/pod/volume state.
- **Important symbols/config:** `GenerateForKube*`, YAML wrapper structs, `containerToV1Container`, port/env/mount/security conversion helpers.
- **Dependencies/integration:** K8s API structs, Podman config/spec/runtime lookup, image inspect, namespace/network settings.
- **Risks:** Very broad translation surface; annotation/volume dedupe/name transforms can create subtle behavior mismatches.
- **Study notes:** Preserves many Podman semantics via annotations; omits/defaults fields intentionally to reduce noisy YAML.

### `sources/virtualization-containers/podman/libpod/mounts_linux.go`
- **Purpose:** Define mount propagation option constants.
- **Important symbols/config:** `MountPrivate`, `MountRPrivate`, `MountShared`, `MountRShared`, `MountSlave`, `MountRSlave`.
- **Dependencies/integration:** Used by mount/network/container setup paths.
- **Risks:** None directly.
- **Study notes:** Pure constants module.

### `sources/virtualization-containers/podman/libpod/networking_common.go`
- **Purpose:** Cross-platform container networking orchestration (setup/teardown/connect/disconnect/inspect shaping).
- **Important symbols/config:** `bindPorts`, `convertPortMappings`, `getNetworkOptions`, `teardownNetwork`, `reloadContainerNetwork`, `getContainerNetworkInfo`, `NetworkConnect/Disconnect`, `resultToBasicNetworkConfig`.
- **Dependencies/integration:** libnetwork backend, rootless forwarding modes, events, hosts/resolv updates, state DB.
- **Risks:** Many partial-failure rollback paths; runtime state must stay consistent with network backend/state DB.
- **Study notes:** Rootless bridge has dedicated forwarding branches (`pesto`/`rootlessport`), and machine mode strips host IP in VM.

### `sources/virtualization-containers/podman/libpod/networking_freebsd.go`
- **Purpose:** FreeBSD jail/vnet-based network namespace lifecycle and net I/O stats.
- **Important symbols/config:** `setupNetNS`, `createNetNS`, `configureNetNS`, `teardownNetNS`, `getContainerNetIO`, `Netstat*` structs.
- **Dependencies/integration:** `buildah/jail`, `netstat`/`jexec` JSON output, libnetwork backend.
- **Risks:** External command compatibility; several Linux rootless helpers intentionally unsupported.
- **Study notes:** Handles both separate vnet jail mode and post-configure mode depending on FreeBSD behavior/version.

### `sources/virtualization-containers/podman/libpod/networking_linux.go`
- **Purpose:** Linux netns create/configure/teardown, rootless forwarding setup, inspect joined netns, network stats.
- **Important symbols/config:** `configureNetNS`, `createNetNS`, `setupNetNS`, `teardownNetNS`, `getContainerNetNS`, `inspectJoinedNetworkNS`.
- **Dependencies/integration:** `netns`, `netlink`, pasta/rootless forwarders, libnetwork setup/teardown.
- **Risks:** Complex cleanup and multi-backend flow; invalid rootless forwarder config causes runtime failure.
- **Study notes:** Explicit hard failure for legacy `slirp4netns` mode; bridge+pasta/rootlessport paths are separated.

### `sources/virtualization-containers/podman/libpod/networking_linux_test.go`
- **Purpose:** Verify `resultToBasicNetworkConfig` serialization of primary/secondary IPv4/IPv6 addresses.
- **Important symbols/config:** `Test_resultToBasicNetworkConfig`.
- **Dependencies/integration:** libnetwork `types`, `define.InspectBasicNetworkConfig`.
- **Risks:** Does not cover multi-interface ordering variability beyond function’s sorting behavior.
- **Study notes:** Focuses on secondary address arrays and gateway placement.

### `sources/virtualization-containers/podman/libpod/networking_machine.go`
- **Purpose:** Expose/unexpose forwarded ports through Podman machine `gvproxy` HTTP API.
- **Important symbols/config:** `machineGvproxyEndpoint`, `machineExpose`, `requestMachinePorts`, `makeMachineRequest`, `exposeMachinePorts`, `unexposeMachinePorts`.
- **Dependencies/integration:** machine mode detection, HTTP POST to `/services/forwarder/{expose|unexpose}`.
- **Risks:** Per-port sequential requests; rollback only partial on failures; relies on in-VM endpoint availability.
- **Study notes:** Explicitly bypasses proxy settings to talk directly to `gateway.containers.internal`.

### `sources/virtualization-containers/podman/libpod/networking_pasta_linux.go`
- **Purpose:** Wrapper to initialize pasta user-mode networking.
- **Important symbols/config:** `setupPasta`.
- **Dependencies/integration:** `common/libnetwork/pasta.Setup`, container network options and converted port mappings.
- **Risks:** Errors bubble directly from pasta setup.
- **Study notes:** Stores `pastaResult` on container for later use.

### `sources/virtualization-containers/podman/libpod/networking_pesto_linux.go`
- **Purpose:** Rootless bridge port-forwarding integration via shared pasta+pesto control socket.
- **Important symbols/config:** `pestoSocketPath`, `setupRootlessPortMappingViaPesto`, `teardownRootlessPortMappingViaPesto`.
- **Dependencies/integration:** `pasta.PestoAddPorts/DeletePorts`, rootless netns info.
- **Risks:** Missing socket path or control-channel failure impacts rootless forwarded ports.
- **Study notes:** Designed for incremental add/delete on container start/stop.

### `sources/virtualization-containers/podman/libpod/networking_rootlessport.go`
- **Purpose:** RootlessKit-style port mapping setup and dynamic reload support.
- **Important symbols/config:** `setupRootlessPortMappingViaRLK`, `reloadRootlessRLKPortMapping`.
- **Dependencies/integration:** `slirp4netns` RLK helper APIs, per-container unix socket protocol, container network status child IP.
- **Risks:** Pipe/socket lifecycle is subtle; reload requires socket responder returning `"OK"`.
- **Study notes:** Reload is used by network connect/disconnect paths to refresh forwarding target IP.

### `sources/virtualization-containers/podman/libpod/oci.go`
- **Purpose:** Define OCI runtime abstraction contract and attach/exec option structs.
- **Important symbols/config:** `OCIRuntime` interface, `AttachOptions`, `ExecOptions`, `HTTPAttachStreams`.
- **Dependencies/integration:** Core bridge between libpod state logic and runtime-specific implementations.
- **Risks:** Large interface surface increases implementation and compatibility burden.
- **Study notes:** Documents invariants clearly (lifecycle ownership, attach semantics, exec behavior).

### `sources/virtualization-containers/podman/libpod/oci_conmon.go`
- **Purpose:** Define conmon-related cgroup mode constant.
- **Important symbols/config:** `cgroupSplit = "split"`.
- **Dependencies/integration:** Referenced in log/journald and OCI runtime behavior decisions.
- **Risks:** Stringly-typed mode value; should stay consistent with CLI/config expectations.
- **Study notes:** Represents sharing current cgroup for both conmon and container payload.

### `sources/virtualization-containers/podman/libpod/oci_conmon_attach_common.go`
- **Purpose:** Shared conmon attach and exec-attach stream handling.
- **Important symbols/config:** `ConmonOCIRuntime.Attach`, `attachToExec`, attach pipe constants, `processDetachKeys`, `setupStdioChannels`, `readStdio`, `redirectResponseToOutputStreams`.
- **Dependencies/integration:** conmon unixpacket sockets, detach key parsing, resize handler, runtime/container start path.
- **Risks:** Concurrent stream goroutines and socket-close ordering can be fragile; nil stream destinations are hard errors.
- **Study notes:** Exec attach uses two sync pipes to guarantee socket readiness before exec starts.

### `sources/virtualization-containers/podman/libpod/oci_conmon_attach_freebsd.go`
- **Purpose:** FreeBSD unix socket opener workaround for long socket path limits.
- **Important symbols/config:** `openUnixSocket` creates temp symlink then dials `unixpacket`.
- **Dependencies/integration:** Used by common attach logic.
- **Risks:** Tempdir/symlink creation failure prevents attach.
- **Study notes:** Explicitly mitigates `sockaddr_un` path-length constraints.

### `sources/virtualization-containers/podman/libpod/oci_conmon_attach_linux.go`
- **Purpose:** Linux unix socket opener using `O_PATH` + `/proc/self/fd` indirection.
- **Important symbols/config:** `openUnixSocket`.
- **Dependencies/integration:** `unix.Open` and `net.DialUnix("unixpacket", ...)`; shared attach path.
- **Risks:** Requires `/proc` fd path availability.
- **Study notes:** Avoids path-length and path-race issues by opening first, dialing via fd path.

