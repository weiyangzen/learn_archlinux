# Research: sources/virtualization-containers/moby/integration-cli/docker_cli_service_health_test.go

Source group: `group-032696-a9d50b81dfe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_service_create_test.go`
- Purpose: Swarm service-create integration coverage for mounts, secrets, configs, tmpfs, and network alias behavior.
- Important symbols/config: `TestServiceCreateMountVolume`, `TestServiceCreateWithSecret*`, `TestServiceCreateWithConfig*`, `TestServiceCreateMountTmpfs`, `TestServiceCreateWithNetworkAlias`; heavy use of `--no-resolve-image`, `poll.WaitOn`, `service inspect` templates.
- Dependencies: `swarm`, `container`, `mount` API types; daemon helpers (`AddDaemon`, `GetServiceTasks`, `nodeCmd`).
- Integration role: Verifies CLI flags map to Swarm spec and actual container runtime state on worker nodes.
- Risks: Timing/polling flakiness; map iteration order in source/target path tests; cleanup omissions can leak swarm objects.
- Study notes: Cross-check with parser/validation code for `--secret/--config` target path normalization and duplicate reference handling.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_service_health_test.go`
- Purpose: Validates service task lifecycle transitions under container health checks.
- Important symbols/config: `TestServiceHealthRun`, `TestServiceHealthStart`; custom-built images with `HEALTHCHECK`.
- Dependencies: `cli.BuildCmd`, `swarm.TaskState*`, `container.ErrContainerUnhealthy`.
- Integration role: Ensures scheduler reacts correctly to healthy/unhealthy states (starting, running, failed).
- Risks: Tight timing windows (`1s` intervals) and health propagation delays can cause flakes.
- Study notes: Compare with orchestrator restart policy and health monitor internals.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_service_logs_test.go`
- Purpose: End-to-end service logs behavior: completeness, ordering, `tail`, `since`, `follow`, per-task logs, TTY/raw/details, deleted-container edge case.
- Important symbols/config: `countLogLines`, `TestServiceLogs*`; uses `icmd`, streaming via `exec.Command` + pipe reader.
- Dependencies: daemon command wrapper, poll helpers, service/task APIs.
- Integration role: Regression guard for log multiplexing, stream stability, and formatting semantics.
- Risks: Race-prone follow tests, line ordering assumptions, long-lived command handling.
- Study notes: Correlate with engine log drivers and swarm task log aggregator code paths.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_service_scale_test.go`
- Purpose: Validates `docker service scale` behavior for replicated vs global services and bad replica values.
- Important symbols/config: `TestServiceScale`; checks messages like “invalid replicas value” and global-mode rejection.
- Dependencies: basic daemon command wrapper, assertions.
- Integration role: CLI contract tests for scale validation and error UX.
- Risks: Error string brittleness across CLI versions.
- Study notes: Pair with service mode validation in CLI option parsing and API error mapping.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_sni_test.go`
- Purpose: Intended TLS SNI verification for registry pull client behavior.
- Important symbols/config: `TestClientSetsTLSServerName` (currently `c.Skip("Flakey test")`).
- Dependencies: `httptest.NewTLSServer`, raw `exec.Command` docker pull.
- Integration role: Dormant regression test for TLS server name propagation.
- Risks: Fully skipped; no active coverage.
- Study notes: If re-enabling, stabilize around retries/deterministic registry interactions.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_start_test.go`
- Purpose: `docker start` behavior validation: attach errors, exit codes, paused containers, multi-container semantics, rename race, restart policy interactions.
- Important symbols/config: `TestStartAttachReturnsOnError`, `TestStartAttachCorrectExitCode`, `TestStartRecordError`, etc.
- Dependencies: shared helpers `dockerCmdWithError`, `inspectField`, `runSleepingContainer`, `cli` wrappers.
- Integration role: Core CLI reliability/regression coverage for container restart/start flows.
- Risks: Race-prone rename/attach test; platform-dependent behavior; string-based error checks.
- Study notes: Map each test to historical issues referenced in comments (#7843, #8555, #23716).

### `sources/virtualization-containers/moby/integration-cli/docker_cli_stats_test.go`
- Purpose: Validates `docker stats` output/filters (`--no-stream`, `--all`, formatting, missing container, dynamic container appearance).
- Important symbols/config: `TestStats*`; regex checks for non-zero stats data.
- Dependencies: `exec.Command`, `cli.DockerCmd`, polling/timeouts.
- Integration role: Ensures stats endpoint/CLI output reflects running/stopped state and format options.
- Risks: Parsing table text is fragile; time-based stream tests may flake.
- Study notes: Prefer JSON format coverage where possible to reduce formatting coupling.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_swarm_test.go`
- Purpose: Large swarm integration suite covering init/update flags, networking, service options, filters, events, autolock/unlock key rotation, plugin constraints, and cluster node lifecycle.
- Important symbols/config: helper funcs (`waitForEvent`, `getUnlockKey`, `checkSwarm*`), constants (`defaultRetryCount`, plugin names), many `TestSwarm*` cases.
- Dependencies: swarm/client APIs, CLI wrappers, libnetwork/plugin APIs, cert parsing (`cfssl/helpers`), netlink, polling/log scan utilities.
- Integration role: Primary behavioral contract suite for Swarm CLI + daemon integration across control-plane and data-plane features.
- Risks: Very high flake surface (timing, distributed state convergence, log-message matching, environment/network assumptions); some tests branch on CLI version behavior.
- Study notes: Split mentally into domains: swarm config/certs, network/ingress, service spec flags, events filtering, autolock/key rotation.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_swarm_unix_test.go`
- Purpose: Unix-only swarm plugin tests for volume and network plugin behavior across nodes.
- Important symbols/config: `TestSwarmVolumePlugin`, `TestSwarmNetworkPluginV2`; plugin install/disable and pending task checks.
- Dependencies: custom plugin harness (`newVolumePlugin`), polling across multiple daemons.
- Integration role: Confirms plugin availability gating and scheduling behavior in swarm.
- Risks: Long waits (`time.Sleep(20s)`), external plugin dependency (`aragunathan/global-net-plugin`), architecture gating.
- Study notes: Good target for reducing fixed sleeps with state-based readiness checks.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_top_test.go`
- Purpose: `docker top` behavior for args handling, privileged/non-privileged containers, and Windows core-process listing.
- Important symbols/config: `TestTopMultipleArgs`, `TestTopNonPrivileged`, `TestTopWindowsCoreProcesses`, `TestTopPrivileged`.
- Dependencies: platform checks via `testEnv.DaemonInfo.OSType`, `cli.DockerCmd`.
- Integration role: Verifies process listing correctness and platform-specific UX.
- Risks: Output-content checks depend on runtime/process naming differences.
- Study notes: Linux vs Windows expectations are explicitly split; keep this if refactoring top output.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_update_test.go`
- Purpose: Defines `DockerCLIUpdateSuite` shell type shared by update tests.
- Important symbols/config: `type DockerCLIUpdateSuite struct { ds *DockerSuite }`.
- Dependencies: `DockerSuite` lifecycle wiring.
- Integration role: Anchor file so platform-specific update tests attach to one suite.
- Risks: None significant; structural only.
- Study notes: Actual behavior coverage is in `docker_cli_update_unix_test.go`.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_update_unix_test.go`
- Purpose: Unix-only `docker update` integration tests for memory/cpu/swap/nanocpus/restart-policy interactions.
- Important symbols/config: `TestUpdate*` cases; cgroup file assertions; `onlyCgroupsv2` skips; API stats checks via `/containers/{id}/stats`.
- Dependencies: `cli`, API client, `pty` for attach/restart-policy scenario.
- Integration role: Confirms runtime config mutations propagate to HostConfig and kernel cgroup state.
- Risks: Cgroup v1 path assumptions; kernel feature gating; potential host variability.
- Study notes: Strongly tied to cgroup internals; useful when porting to cgroup v2 coverage.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_userns_test.go`
- Purpose: Daemon user-namespace remap validation (uid/gid maps, volume ownership, `--userns=host` bypass).
- Important symbols/config: `TestDaemonUserNamespaceRootSetting`, helper `findUser`.
- Dependencies: host `/proc/<pid>/{uid_map,gid_map}`, filesystem ownership checks.
- Integration role: Validates daemon-level userns remap effects on container process identity and mounted paths.
- Risks: Host permission/environment sensitivity; assumes specific daemon root naming format `<uid>.<gid>`.
- Study notes: Good bridge between daemon config and runtime filesystem semantics.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_v2_only_test.go`
- Purpose: Ensures daemon/CLI do not hit v1 registry endpoints during common image workflows.
- Important symbols/config: `TestV2Only`; mock registry handlers for `/v2/` and `/v1/.*`.
- Dependencies: `internal/testutil/registry` mock, daemon insecure-registry startup.
- Integration role: Regression guard for registry protocol selection.
- Risks: Commands ignore returned errors (`_, _ = ...`), so only v1-contact assertion is enforced.
- Study notes: If tightening test, capture and assert command outcomes too.

### `sources/virtualization-containers/moby/integration-cli/docker_cli_volume_test.go`
- Purpose: Extensive volume CLI coverage: create/inspect/list/filter/remove/options/labels/force/in-use semantics and duplicate mountpoint precedence.
- Important symbols/config: `assertVolumesInList`, many `TestVolumeCLI*` and duplicate mountpoint tests (`--volumes-from`, bind, API `Mounts`).
- Dependencies: CLI wrappers, API client for container create, build helpers.
- Integration role: Defines user-visible behavior for volume lifecycle and mount conflict resolution.
- Risks: Some tests depend on global host paths (`/tmp/data`), output formatting, and platform-specific path logic.
- Study notes: Duplicate-target tests are explicit backward-compat contracts (issue #21845).

### `sources/virtualization-containers/moby/integration-cli/docker_hub_pull_suite_test.go`
- Purpose: Defines isolated suite daemon used by pull/push tests requiring clean image state.
- Important symbols/config: `DockerHubPullSuite` lifecycle (`SetUpSuite`, `TearDownTest`, `Cmd` wrappers).
- Dependencies: `daemon.New`, shared `DockerSuite` cleanup.
- Integration role: Test infrastructure layer to avoid polluted global daemon image cache.
- Risks: Aggressive image cleanup in teardown may be expensive; network requirement for all tests.
- Study notes: Reusable pattern for other tests needing isolated daemon state.

### `sources/virtualization-containers/moby/integration-cli/docker_utils_test.go`
- Purpose: Shared test utilities for command execution, inspect helpers, polling combinators, file IO, goroutine stabilization, and image loading.
- Important symbols/config: `dockerCmdWithError`, `inspectField*`, `pollCheck`, `reducedCheck`, `loadSpecialImage`, `daemonUnixTime`.
- Dependencies: `cli`, `daemon`, API client, `go-archive`, `poll`.
- Integration role: Core plumbing reused by many integration tests.
- Risks: Several helpers marked deprecated but still widely used; some parse human-readable CLI output.
- Study notes: Central file to understand common idioms (polling, error handling, daemon-time semantics).

### `sources/virtualization-containers/moby/integration-cli/events_utils_test.go`
- Purpose: Utilities for observing/parsing `docker events` streams and matching expected actions.
- Important symbols/config: `eventObserver`, `newEventObserver*`, `Match`, `CheckEventError`, `matchEventLine`.
- Dependencies: `eventstestutils.ScanMap`, `exec.Command`, `cli.DockerCmd`.
- Integration role: Shared event-stream verification toolkit for cluster/local event tests.
- Risks: Stream disconnect handling adds complexity; parser depends on event text format stability.
- Study notes: `CheckEventError` fallback query is key for reducing flaky stream misses.

### `sources/virtualization-containers/moby/integration-cli/fixtures_linux_daemon_test.go`
- Purpose: Builds/ensures fixture images (`syscall-test`, `nnp-test`) used by Linux daemon tests.
- Important symbols/config: `ensureSyscallTest`, `ensureNNPTest`, fallback `*Build` paths, `DOCKER_BUILD_ARGS`.
- Dependencies: host `gcc`, `load.FrozenImagesLinux`, `cli.DockerCmd`.
- Integration role: Test asset preparation layer balancing native build speed vs docker-build portability.
- Risks: Toolchain dependency (`gcc`), architecture conditionals, typo risk (`npp-test` in fallback tag).
- Study notes: Investigate `npp-test` vs `nnp-test` naming inconsistency.

### `sources/virtualization-containers/moby/integration-cli/requirements_test.go`
- Purpose: Central environment capability checks and `testRequires` skipping mechanism.
- Important symbols/config: predicates (`DaemonIsLinux`, `Network`, `UserNamespaceInKernel`, etc.), `testRequires`.
- Dependencies: `testEnv`, API client, runtime reflection for skip reason labels.
- Integration role: Standardized test gating to reduce false failures in unsupported environments.
- Risks: `Network()` panics on timeout instead of returning false; capability checks may be stale vs modern setups.
- Study notes: High leverage file when adding new feature gates or stabilizing CI behavior.

### `sources/virtualization-containers/moby/integration-cli/requirements_unix_test.go`
- Purpose: Unix-specific capability predicates (cgroup features, seccomp, swap, cgroup v2 detection).
- Important symbols/config: `setupLocalInfo`, `onlyCgroupsv2`, `memoryLimitSupport`, `unprivilegedUsernsClone`.
- Dependencies: `sysinfo.New()`, `containerd/cgroups/v3`.
- Integration role: Backing checks for Unix-only tests and skip logic.
- Risks: Some checks rely on local daemon assumptions (`testEnv.IsLocalDaemon()`).
- Study notes: Important for interpreting skip patterns in update/resource tests.

### `sources/virtualization-containers/moby/integration-cli/requirements_windows_test.go`
- Purpose: Windows stubs for requirement helpers.
- Important symbols/config: no-op `setupLocalInfo`, `onlyCgroupsv2() bool { return false }`.
- Dependencies: none significant.
- Integration role: Keeps cross-platform build/test interfaces consistent.
- Risks: Minimal; behavior intentionally simple.
- Study notes: Extend here if Windows-specific feature gates are added later.

### `sources/virtualization-containers/moby/integration-cli/test_vars_test.go`
- Purpose: Platform-sensitive sleep command helper for long-running containers.
- Important symbols/config: `sleepCommandForDaemonPlatform()`.
- Dependencies: `testEnv.DaemonInfo.OSType`.
- Integration role: Shared abstraction for tests that need idle containers on both Linux and Windows.
- Risks: Hardcoded commands (`top`/`sleep`) assume image tool availability.
- Study notes: Used widely; changing it affects many test suites.

### `sources/virtualization-containers/moby/integration-cli/test_vars_unix_test.go`
- Purpose: Unix constants for test behavior and expected file mode string.
- Important symbols/config: `isUnixCli = true`, `expectedFileChmod = "-rw-r--r--"`.
- Dependencies: build tags.
- Integration role: Cross-platform expectation switch.
- Risks: File mode string can vary with underlying environment quirks.
- Study notes: Check references when chmod-related tests fail.

### `sources/virtualization-containers/moby/integration-cli/test_vars_windows_test.go`
- Purpose: Windows constants matching Unix counterpart.
- Important symbols/config: `isUnixCli = false`, `expectedFileChmod = "-rwxr-xr-x"`.
- Dependencies: Windows build tag.
- Integration role: Platform-specific expectation values.
- Risks: Mode string is historical compatibility behavior, not native POSIX semantics.
- Study notes: Keep aligned with Windows test expectations and issue references.

### `sources/virtualization-containers/moby/integration-cli/utils_test.go`
- Purpose: General utility helpers for path handling, cgroup parsing, pipeline execution, and filtering existing Docker elements.
- Important symbols/config: `ParseCgroupPaths`, `RandomTmpDirPath`, `RunCommandPipelineWithOutput`, `ExistingContainerIDs`, `RemoveOutputForExistingElements`.
- Dependencies: `cli`, `testutil`, `pkg/errors`.
- Integration role: Shared low-level helpers used across suites (especially legacy-style tests).
- Risks: Deprecated pipeline helper complexity; string-based output filtering can be brittle.
- Study notes: Candidate for gradual migration to `icmd`/structured APIs.

### `sources/virtualization-containers/moby/integration-cli/utils_unix_test.go`
- Purpose: Unix no-op implementation of `getLongPathName`.
- Important symbols/config: returns input path unchanged.
- Dependencies: build tags.
- Integration role: Platform abstraction symmetry with Windows implementation.
- Risks: None meaningful.
- Study notes: Only relevant via shared helper interface.

### `sources/virtualization-containers/moby/integration-cli/utils_windows_test.go`
- Purpose: Windows implementation of `getLongPathName` using Win32 API.
- Important symbols/config: UTF16 conversion and `windows.GetLongPathName`.
- Dependencies: `golang.org/x/sys/windows`.
- Integration role: Normalizes short/8.3 paths in Windows test scenarios.
- Risks: Buffer sizing/API edge handling complexity; but includes resize retry.
- Study notes: Useful reference for other Windows path canonicalization needs.

