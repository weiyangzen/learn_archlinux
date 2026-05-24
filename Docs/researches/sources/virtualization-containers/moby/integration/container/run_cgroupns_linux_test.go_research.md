# Research: sources/virtualization-containers/moby/integration/container/run_cgroupns_linux_test.go

Source group: `group-032711-b0a953f7908c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/container/attach_test.go`
- **Purpose:** Verifies attach stream framing (`raw` vs `multiplexed`) and regression-tests goroutine leak on attach disconnect (#37182).
- **Important symbols/config:** `TestAttach`, `TestAttachDisconnectLeak`, `types.MediaType*`, `systemutil.WaitForStableGoroutineCount`, isolated daemon via `daemon.New`.
- **Dependencies:** API client attach/create calls, `poll`, daemon test harness, goroutine-count helpers.
- **Integration role:** Protects wire-level attach behavior and daemon resource cleanup after client disconnect.
- **Risks:** Goroutine-count polling can be timing-sensitive/flaky; explicitly Linux-only skip for known Windows behavior.
- **Study notes:** Good reference for validating API media types and leak checks using baseline/stable goroutine counts.

## FILE: `sources/virtualization-containers/moby/integration/container/cdi_test.go`
- **Purpose:** Tests CDI device requests, CDI spec-dir reporting, discovered devices in `/info`, and `/etc/cdi` discovery regression.
- **Important symbols/config:** `WithCDIDevices`, daemon flags `--feature cdi`, `--cdi-spec-dir`, `info.CDISpecDirs`, `info.DiscoveredDevices`.
- **Dependencies:** Local daemon lifecycle, temp spec-file creation, `stdcopy`, container logs/env assertions.
- **Integration role:** Validates end-to-end CDI feature plumbing from config/CLI flags to inspect and info APIs.
- **Risks:** Host filesystem side effects (`/etc/cdi` test), platform/rootless gating, potential permission sensitivity.
- **Study notes:** Strong matrix of feature-enabled/disabled/default behavior; useful for config precedence rules.

## FILE: `sources/virtualization-containers/moby/integration/container/checkpoint_test.go`
- **Purpose:** End-to-end checkpoint/restore flow including list/remove and tmpfs state restoration.
- **Important symbols/config:** `CheckpointCreate/List/Remove`, `ContainerStartOptions.CheckpointID`, CRIU precheck (`criu check`), tmpfs mount.
- **Dependencies:** External `criu`, shell `mount/umount` hacks for ip6tables binaries, exec helper.
- **Integration role:** Intended regression/behavior coverage for checkpoint API.
- **Risks:** Entire test is `t.Skip` as broken (`#38963`); heavy host coupling and shelling out.
- **Study notes:** Keep as historical behavior spec; current operational value is low until unskipped.

## FILE: `sources/virtualization-containers/moby/integration/container/container_test.go`
- **Purpose:** Validates JSON/content-type error handling for POST container-related endpoints.
- **Important symbols/config:** Endpoint list (`/containers/create`, `/exec/...` etc), invalid content-type/JSON/extra-content/empty-body subtests.
- **Dependencies:** low-level `request.Post`, HTTP status and body assertions.
- **Integration role:** Guards API input validation consistency and prevents 5xx on malformed requests.
- **Risks:** Error-message text coupling can break on wording changes.
- **Study notes:** Good canonical test for JSON decoder contract across multiple handlers.

## FILE: `sources/virtualization-containers/moby/integration/container/copy_linux_test.go`
- **Purpose:** Regression test for `docker cp` failure with absolute symlink in mount target path (GHSA-related hardening fallout).
- **Important symbols/config:** Custom image with `/sockets -> /root`, bind mount to `/sockets/docker.sock`, `CopyToContainer`.
- **Dependencies:** Linux-only; build helper + rootless-accessible temp dir (`testutil.TempDir`).
- **Integration role:** Protects security fix compatibility with common distro symlink layouts (`/var/run -> /run` analog).
- **Risks:** Sensitive to path resolution semantics in container FS handling.
- **Study notes:** Clear example of security-hardening regression test design.

## FILE: `sources/virtualization-containers/moby/integration/container/copy_test.go`
- **Purpose:** Broad copy API coverage: missing paths, file-vs-dir errors, empty archives, UID/GID mapping, path/symlink semantics, xz execution security regression.
- **Important symbols/config:** `CopyFromContainer`, `CopyToContainer`, `CopyUIDGID`, `makeEmptyArchive`, cross-OS expected errors, GHSA-x86f-5xw2-fm2r test.
- **Dependencies:** go-archive tar prep, image builds, daemon fixture for env-token exploit probe.
- **Integration role:** Core correctness and security suite for archive copy behavior and extraction boundaries.
- **Risks:** High complexity; cross-platform error text variance; archive semantics can be brittle across runtime/storage changes.
- **Study notes:** `TestCopyToContainerXZBinaryNotExecutedOnDaemon` is key security invariant (no container `xz` exec in daemon context).

## FILE: `sources/virtualization-containers/moby/integration/container/create_test.go`
- **Purpose:** Extensive create-path validation: image references, env validation, mount/path validation, healthcheck param bounds, platform mismatch, host-config validation, API-version compatibility.
- **Important symbols/config:** `ContainerCreateOptions`, `oci.DefaultSpec()` path defaults, restart-policy validation, API version gates (`1.43/1.44/1.46`), custom MAC tests.
- **Dependencies:** client API wrappers, raw HTTP request checks, containerd client for image info assertion.
- **Integration role:** Major contract testbed for create semantics and backward compatibility.
- **Risks:** Many message-string assertions; high matrix may produce flaky/version-sensitive failures.
- **Study notes:** Strong source for “expected daemon validation behavior” and API version behavior shifts.

## FILE: `sources/virtualization-containers/moby/integration/container/daemon_linux_test.go`
- **Purpose:** Linux daemon-restart resilience tests (container/shim crash scenarios, IPC default persistence, host-gateway mapping, tampered states).
- **Important symbols/config:** `d.Kill`, `TamperWithContainerConfig`, `--default-ipc-mode`, `--host-gateway-ip`, restart-policy state expectations.
- **Dependencies:** local daemon control, direct `/proc` parsing (`getContainerdShimPid`), `unix.Kill`.
- **Integration role:** Validates recovery logic from abnormal daemon/container lifecycle states.
- **Risks:** Timing and process-state races; manipulates on-disk state directly.
- **Study notes:** Useful for understanding startup reconciliation logic and restart-policy interactions.

## FILE: `sources/virtualization-containers/moby/integration/container/daemon_test.go`
- **Purpose:** Ensures daemon startup cleanup for stubborn running containers and stale network settings after unclean shutdown.
- **Important symbols/config:** `TestContainerKillOnDaemonStart`, `TestNetworkStateCleanupOnDaemonStart`.
- **Dependencies:** daemon kill/restart harness, inspect network settings fields.
- **Integration role:** Protects daemon boot-time state repair and cleanup guarantees.
- **Risks:** Rootless/remote unsupported; depends on specific startup cleanup ordering.
- **Study notes:** Short but important for startup reconciliation regressions.

## FILE: `sources/virtualization-containers/moby/integration/container/devices_windows_test.go`
- **Purpose:** Windows device assignment propagation tests across process/Hyper-V isolation and multiple device URI syntaxes.
- **Important symbols/config:** `WithWindowsDevice`, class GUID `5B45201D-...`, expected Hyper-V failures depending on runtime.
- **Dependencies:** Windows-only container exec/start behavior, runtime check `RuntimeIsWindowsContainerd`.
- **Integration role:** Verifies HostConfig device mapping reaches hcsshim/runtime as expected.
- **Risks:** Known Hyper-V instability (`#43395`) and conditional behavior by runtime backend.
- **Study notes:** Good matrix for Windows isolation/device compatibility constraints.

## FILE: `sources/virtualization-containers/moby/integration/container/diff_test.go`
- **Purpose:** Validates filesystem diff output for created files/dirs in running and stopped states.
- **Important symbols/config:** `ContainerDiff`, expected `FilesystemChange` list (`ChangeAdd`/Windows fallback).
- **Dependencies:** poll for stopped/exited states; OS-specific expectations.
- **Integration role:** Guards diff API correctness for layer change reporting.
- **Risks:** Windows semantics differ and partly skipped.
- **Study notes:** Minimal, deterministic diff behavior reference.

## FILE: `sources/virtualization-containers/moby/integration/container/exec_afalg_linux_test.go`
- **Purpose:** Security test that AF_ALG/AF_VSOCK socket creation is denied in container exec context (seccomp/LSM), including `socketcall` path on amd64.
- **Important symbols/config:** embedded C programs, `compileAndExecSocketDenied`, uid `1000`, LSM presence check (AppArmor/SELinux).
- **Dependencies:** Debian image + apt install toolchain, gcc compile in-container, exec helpers.
- **Integration role:** High-value syscall/socket confinement regression coverage.
- **Risks:** Slow/fragile due to package installation and toolchain; architecture/LSM-dependent branches.
- **Study notes:** Excellent example of validating both direct syscall filtering and compat-path enforcement.

## FILE: `sources/virtualization-containers/moby/integration/container/exec_linux_test.go`
- **Purpose:** Linux exec API checks for TTY console size and exit codes for exec failures.
- **Important symbols/config:** `ExecCreateOptions.ConsoleSize`, expected exit codes `127`/`126`.
- **Dependencies:** basic exec helper and busybox container.
- **Integration role:** Ensures shell/runtime-compatible exec semantics.
- **Risks:** Low; mostly deterministic.
- **Study notes:** Fast sanity checks for exec contract.

## FILE: `sources/virtualization-containers/moby/integration/container/exec_test.go`
- **Purpose:** Broad exec behavior tests: close-stdin behavior, env/workdir propagation, resize validation, user/group resolution, group-add retention.
- **Important symbols/config:** `ExecCreate/Attach/Inspect/Resize`, raw HTTP resize validation for malformed params, many user resolution matrices.
- **Dependencies:** build helper for custom passwd/group images, API-version/runtime-specific skips.
- **Integration role:** Central exec API correctness and backward behavior coverage.
- **Risks:** Some Windows runtime divergence noted; many string-exact errors.
- **Study notes:** Key file for exec lifecycle and user identity resolution rules.

## FILE: `sources/virtualization-containers/moby/integration/container/export_test.go`
- **Purpose:** Tests container export/import round-trip and export after daemon restart regression.
- **Important symbols/config:** `ContainerExport`, `ImageImport`, JSON stream status parsing, daemon restart.
- **Dependencies:** poll for stopped container; local daemon for restart case.
- **Integration role:** Validates export path robustness across daemon lifecycle.
- **Risks:** Message/status format assumptions in import output.
- **Study notes:** Compact verification of archive export usability.

## FILE: `sources/virtualization-containers/moby/integration/container/health_test.go`
- **Purpose:** Healthcheck behavior suite: workdir inheritance, signal interactions, timeout kill/log text, start-interval transition behavior.
- **Important symbols/config:** `HealthConfig` fields (`Interval`, `Timeout`, `StartInterval`, `StartPeriod`), helper poll funcs.
- **Dependencies:** repeated inspect polling, signal kill API, shell-based probes.
- **Integration role:** Protects nuanced health monitor semantics and scheduler timing transitions.
- **Risks:** Timing-sensitive; platform shell differences (Windows skips).
- **Study notes:** Valuable for understanding health state machine and log output expectations.

## FILE: `sources/virtualization-containers/moby/integration/container/inspect_test.go`
- **Purpose:** Container inspect correctness for annotations, network aliases behavior, manifest platform visibility by API version, raw inspect size fields.
- **Important symbols/config:** `ImageManifestDescriptor` (>=1.48), aliases nil on non-custom networks, `SizeRw/SizeRootFs`.
- **Dependencies:** runtime/platform checks, snapshotter gating, API-versioned clients.
- **Integration role:** Ensures inspect output schema/version compatibility and platform metadata behavior.
- **Risks:** Depends on daemon/storage backend features.
- **Study notes:** Good map of inspect field evolution across API versions.

## FILE: `sources/virtualization-containers/moby/integration/container/ipcmode_linux_test.go`
- **Purpose:** Comprehensive IPC namespace mode tests (`none/private/shareable/container/host`) and daemon default IPC mode behavior including config file and old client behavior.
- **Important symbols/config:** `/proc/self/mountinfo` parsing, `--default-ipc-mode`, API v1.39 fallback behavior.
- **Dependencies:** local host mountinfo visibility, daemon harness, helper funcs for sharedness checks.
- **Integration role:** Verifies IPC namespace semantics and compatibility guarantees.
- **Risks:** Rootless/userns/remote limitations; mountinfo heuristics can be environment-sensitive.
- **Study notes:** Strong reference for IPC mode interoperability and legacy-client handling.

## FILE: `sources/virtualization-containers/moby/integration/container/isolation_windows_test.go`
- **Purpose:** Windows isolation validation (process vs Hyper-V), coexistence, resource constraints, and volume mount behavior.
- **Important symbols/config:** `WithIsolation`, resource fields (`CPUShares`, `NanoCPUs`, `Memory`, `CPUCount`), simple connectivity/fs/env probes.
- **Dependencies:** Windows-only runtime behavior and container exec commands.
- **Integration role:** Functional smoke/regression coverage for Windows isolation modes and config persistence.
- **Risks:** Mostly config-level assertions; limited enforcement validation (explicitly noted for CPUShares).
- **Study notes:** Practical baseline suite for Windows runtime behavior.

## FILE: `sources/virtualization-containers/moby/integration/container/kill_test.go`
- **Purpose:** Kill API semantics: invalid signals, signal effects, restart-policy interaction with stop signal, stopped-container errors, OOMKilled flag.
- **Important symbols/config:** `ContainerKillOptions.Signal`, polling by expected state, OOM tests with memory limits.
- **Dependencies:** cgroup/memory capabilities and OS-specific polling timeouts.
- **Integration role:** Ensures signal handling and state transitions match API/runtime expectations.
- **Risks:** OOM tests can be flaky and cgroup-version constrained (explicit skips).
- **Study notes:** Good source for signal/restart-policy behavioral rules.

## FILE: `sources/virtualization-containers/moby/integration/container/links_linux_test.go`
- **Purpose:** Legacy link-related checks: host `/etc/hosts` passthrough in host network mode and linked-name visibility in container list names.
- **Important symbols/config:** `WithNetworkMode("host")`, `WithLinks`, list filter by name.
- **Dependencies:** local `/etc/hosts`, Linux legacy link behavior.
- **Integration role:** Regression coverage for old link/name metadata behavior.
- **Risks:** Legacy feature area; host-file exact equality can be environment-sensitive.
- **Study notes:** Small but useful for backward compatibility of links.

## FILE: `sources/virtualization-containers/moby/integration/container/list_test.go`
- **Purpose:** Container list ordering/filtering and versioned field exposure (annotations, image manifest platform, health summary).
- **Important symbols/config:** creation-order expectations, `since/before` filters, API `1.51` vs `1.52` health summary behavior.
- **Dependencies:** API-versioned clients, poll for health status through list endpoint.
- **Integration role:** Verifies list endpoint contracts, ordering, and schema evolution.
- **Risks:** Ordering assumptions require clean state (`RemoveAll` used).
- **Study notes:** Important for client-side list UX/data model compatibility.

## FILE: `sources/virtualization-containers/moby/integration/container/logs_test.go`
- **Purpose:** Logs API coverage across `local` and `json-file` drivers, TTY/non-TTY stream behavior, follow-tail-empty regression.
- **Important symbols/config:** `ContainerLogsOptions` combinations, `stdcopy` demux, Windows ANSI stripping helper.
- **Dependencies:** driver-specific behavior, OS-specific output quirks.
- **Integration role:** Ensures log retrieval semantics and stream framing remain stable.
- **Risks:** Windows terminal quirks and server-version-specific behavior (special casing 1809).
- **Study notes:** Good reference for expected stdout/stderr behavior matrix.

## FILE: `sources/virtualization-containers/moby/integration/container/main_test.go`
- **Purpose:** Package test bootstrap: tracing setup, execution environment creation, frozen image guarantee, per-test cleanup guard.
- **Important symbols/config:** `testEnv`, `baseContext`, `environment.EnsureFrozenImagesLinux`, `setupTest`.
- **Dependencies:** testutil tracing, environment harness, OpenTelemetry.
- **Integration role:** Shared test infrastructure and cleanup contract for all container integration tests.
- **Risks:** Fail-fast panic on env setup failures; global state coupling.
- **Study notes:** Start here to understand lifecycle/context/cleanup used by all tests.

## FILE: `sources/virtualization-containers/moby/integration/container/mounts_linux_test.go`
- **Purpose:** Large Linux mount semantics suite: propagation, daemon-root bind restrictions, recursive/non-recursive bind behavior, shared/slave propagation, anonymous volume labels, copy mount-leak regression, recursive read-only behavior.
- **Important symbols/config:** `BindOptions` (`Propagation`, `NonRecursive`, `ReadOnly*`), kernel gate `isRROSupported()`, volume anonymous label `com.docker.volume.anonymous`.
- **Dependencies:** host mount syscalls (`mount`, `syscall`), mountinfo, local daemon/root privileges.
- **Integration role:** Core mount behavior regression coverage across security and compatibility boundaries.
- **Risks:** Highly environment-sensitive; rootless/userns/remote heavily constrained; kernel-version branching.
- **Study notes:** Dense file with many mount edge cases; key for Linux storage/mount correctness.

## FILE: `sources/virtualization-containers/moby/integration/container/nat_test.go`
- **Purpose:** NAT connectivity tests via external interface, localhost, and loopback-from-container network namespace.
- **Important symbols/config:** server container with explicit port binding, `getExternalAddress()` from `eth0`, `nc` probes.
- **Dependencies:** host networking layout (`eth0` required), local daemon, poll-based connect retries.
- **Integration role:** Validates port publish/NAT path and container namespace loopback behavior.
- **Risks:** CI/network-topology sensitivity; explicit skip for known flaky GH Actions case.
- **Study notes:** Clear end-to-end publish/connectivity checks.

## FILE: `sources/virtualization-containers/moby/integration/container/overlayfs_linux_test.go`
- **Purpose:** Ensures operations (`diff/export/cp`) do not trigger overlayfs kernel warnings about undefined behavior.
- **Important symbols/config:** `dmesgLines`, `diffDmesg`, warning pattern matching.
- **Dependencies:** local root daemon and kernel log access (`unix.Klogctl`), Linux overlayfs.
- **Integration role:** Guards against kernel-level unsafe overlayfs interactions introduced by daemon operations.
- **Risks:** dmesg parsing is noisy and environment-dependent; needs privileged access.
- **Study notes:** Useful for kernel-facing regression detection strategy.

## FILE: `sources/virtualization-containers/moby/integration/container/pause_test.go`
- **Purpose:** Pause/unpause behavior, event emission ordering, Windows process-isolation not-implemented path, stop-while-paused behavior.
- **Important symbols/config:** `ContainerPause/Unpause`, event filtering and `getEventActions`.
- **Dependencies:** events stream API, cgroup capability checks.
- **Integration role:** Validates pause state transitions and event API consistency.
- **Risks:** Event stream timing/EOF handling; platform feature gaps.
- **Study notes:** Good template for asserting daemon events around state changes.

## FILE: `sources/virtualization-containers/moby/integration/container/pidmode_linux_test.go`
- **Purpose:** PID namespace tests for `host` and `container:<id>` modes across non-existing, stopped, and running donor containers.
- **Important symbols/config:** `/proc/.../ns/pid` comparison, expected create/start error classes/messages.
- **Dependencies:** Linux namespaces, create/start/inspect helpers.
- **Integration role:** Confirms PID namespace join semantics and validation boundaries.
- **Risks:** Error-type expectations differ by stage (create vs start), may vary with backend internals.
- **Study notes:** Concise behavioral spec for PID mode edge cases.

## FILE: `sources/virtualization-containers/moby/integration/container/remove_test.go`
- **Purpose:** Container removal semantics: missing bind source, volume removal, conflict on running container, force remove, invalid ID, daemon-restart cleanup of auto-remove containers.
- **Important symbols/config:** `RemoveVolumes`, platform path prefix helper, dead container cleanup after restart.
- **Dependencies:** fs setup/teardown, daemon restart harness.
- **Integration role:** Protects deletion/lifecycle invariants and cleanup behavior.
- **Risks:** Remote/Windows constraints for some scenarios.
- **Study notes:** Covers both API-level errors and lifecycle cleanup side effects.

## FILE: `sources/virtualization-containers/moby/integration/container/rename_test.go`
- **Purpose:** Rename behavior across stopped/running/anonymous/linked containers, reuse of old names, invalid/same-name errors, multi-step rename regression.
- **Important symbols/config:** link metadata assertions, network DNS behavior after rename (requires stop/start).
- **Dependencies:** legacy links and bridge-network name resolution.
- **Integration role:** Ensures rename updates references consistently and preserves service-discovery behavior.
- **Risks:** Legacy link paths and odd registration behavior (explicit FIXME stop/start note).
- **Study notes:** Key historical regressions around metadata/link updates.

## FILE: `sources/virtualization-containers/moby/integration/container/resize_test.go`
- **Purpose:** Container TTY resize API: success case, malformed query parameter validation, invalid state behavior.
- **Important symbols/config:** `ContainerResize`, raw POST for malformed `h/w` values, expected `400` messages.
- **Dependencies:** manual request utility plus standard client.
- **Integration role:** Guards API validation and running-state enforcement for resize endpoint.
- **Risks:** Error-message text coupling.
- **Study notes:** Mirrors exec-resize tests; useful for endpoint-specific validation patterns.

## FILE: `sources/virtualization-containers/moby/integration/container/restart_test.go`
- **Purpose:** Restart behavior across daemon restart modes (`live-restore`, kill vs stop), auto-remove restart semantics, cancelled restart-request regression.
- **Important symbols/config:** restart policy matrix, healthcheck continuity checks, event-based restart verification.
- **Dependencies:** daemon fixture lifecycle, events API, poll helpers, OS-specific retry logic.
- **Integration role:** High-value lifecycle reliability suite for restart and daemon recovery behavior.
- **Risks:** Timing-heavy and state-race-prone; Windows-specific timing workaround.
- **Study notes:** Excellent reference for restart semantics under cancellation and daemon interruption.

## FILE: `sources/virtualization-containers/moby/integration/container/run_cgroupns_linux_test.go`
- **Purpose:** Cgroup namespace mode behavior with daemon defaults, privileged interactions, explicit mode overrides, invalid mode errors, old-client compatibility.
- **Important symbols/config:** daemon option `WithDefaultCgroupNamespaceMode`, container `WithCgroupnsMode`, namespace comparisons via `GetContainerNS`.
- **Dependencies:** Linux, local daemon, cgroup namespace feature check.
- **Integration role:** Verifies cgroup namespace policy/compatibility across daemon and client versions.
- **Risks:** Depends on cgroup version and kernel capability; privileged behavior differs on cgroup v2.
- **Study notes:** Clear matrix for cgroupns default vs override behavior.

## FILE: `sources/virtualization-containers/moby/integration/container/run_linux_test.go`
- **Purpose:** Broad Linux run-time behavior: hostname/domainname, DNS resolution, unprivileged ping/ports sysctls, privileged device visibility, console sizing, custom runtime shim, MAC handling with legacy API, static IP outside subpool, workdir normalization, seccomp and writable-cgroups behavior, shm size defaults.
- **Important symbols/config:** many daemon/client version gates, `createLegacyContainer`, custom seccomp profile JSON, `writable-cgroups` security opt parsing.
- **Dependencies:** daemon restart/custom runtime path, networking helpers, unix device creation, request raw API calls.
- **Integration role:** Major integration surface for runtime defaults, security opts, and network/runtime compatibility.
- **Risks:** Very broad and environment-sensitive; multiple feature gates and backend differences.
- **Study notes:** One of the most informative files for Linux runtime behavior contracts.

## FILE: `sources/virtualization-containers/moby/integration/container/stats_test.go`
- **Purpose:** Stats endpoint behavior for stream/non-stream modes, `PreCPUStats` presence toggle, and not-found handling.
- **Important symbols/config:** `ContainerStatsOptions{Stream, IncludePreviousSample}`, decode EOF behavior, memory limit compared to daemon `MemTotal`.
- **Dependencies:** cgroup/memory capability checks; JSON decode from stats stream.
- **Integration role:** Confirms stats API response-shape semantics and error mapping.
- **Risks:** Host resource assumptions may vary in constrained environments.
- **Study notes:** Compact reference for one-shot vs include-previous-sample behavior.

