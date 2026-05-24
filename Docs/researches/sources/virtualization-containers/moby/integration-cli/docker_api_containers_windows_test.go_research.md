# Research: sources/virtualization-containers/moby/integration-cli/docker_api_containers_windows_test.go

Source group: `group-032691-2c919d281d94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration-cli/benchmark_test.go`
- **Purpose:** Defines performance/regression benchmarks for high-concurrency container lifecycle operations and log-follow under rotation.
- **Important symbols/config:** `DockerBenchmarkSuite`; `BenchmarkConcurrentContainerActions`; `BenchmarkLogsCLIRotateFollow`; uses `runtime.GOMAXPROCS`, `c.N`, `busybox`, `--log-opt max-size=1b`, `max-file=10`.
- **Dependencies:** `dockerCmdWithError`, `sleepCommandForDaemonPlatform`, `cli.DockerCmd`, `gotest.tools/assert`.
- **Integration role:** Stresses daemon + CLI behavior under parallel `run/cp/kill/start/rm` and long-lived `logs -f`, catching race/IO regressions.
- **Risks:** Very timing- and environment-sensitive; high churn may produce flakes under slow CI or constrained hosts.
- **Study notes:** Error fan-in via `chErr` is central; benchmark intentionally avoids `rm -f` to surface graphdriver errors.

### FILE: `sources/virtualization-containers/moby/integration-cli/check_test.go`
- **Purpose:** Main harness/bootstrap for integration-cli suites; wires environment, tracing, and suite registration.
- **Important symbols/config:** `TestMain`/`testRun`; globals `testEnv`, `dockerBinary`, `baseContext`; `ensureTestEnvSetup`; many `Test*Suite` entrypoints; suite types (`DockerSuite`, `DockerRegistry*Suite`, `DockerDaemonSuite`, `DockerSwarmSuite`, `DockerPluginSuite`).
- **Dependencies:** `environment.New`, `ienv.EnsureFrozenImagesLinux`, `suite.Run`, `daemon.New`, `registry.NewV2`, `plugin.CreateInRegistry`, OpenTelemetry.
- **Integration role:** Central dispatcher that ensures one-time environment setup and per-suite lifecycle/cleanup semantics.
- **Risks:** Heavy global state and large test surface; behavior differs local vs remote daemon; cleanup failures can cascade across suites.
- **Study notes:** `testRequires(...)` gates are critical to understand why tests skip/fail by platform/capability.

### FILE: `sources/virtualization-containers/moby/integration-cli/daemon_swarm_hack_test.go`
- **Purpose:** Utility helpers for swarm suite node lookup and per-node command execution.
- **Important symbols/config:** `getDaemon(nodeID)` and `nodeCmd(id,args...)` on `DockerSwarmSuite`.
- **Dependencies:** `s.daemons` managed in `check_test.go`; `daemon.Daemon.Cmd`.
- **Integration role:** Simplifies swarm tests that need to target a specific node by swarm node ID.
- **Risks:** Linear search; hard-fails test when node missing.
- **Study notes:** Locking via `daemonsLock` avoids races with concurrent swarm suite operations.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_attach_test.go`
- **Purpose:** Validates `/containers/{id}/attach` and websocket attach behavior, including muxing, TTY semantics, and not-found paths.
- **Important symbols/config:** `TestGetContainersAttachWebsocket`, `TestPostContainersAttach`, `requestHijack`, `readTimeout`, `bodyIsWritable`.
- **Dependencies:** low-level HTTP/websocket (`x/net/websocket`), `request` helpers, `client.ContainerAttach`, `stdcopy`.
- **Integration role:** Covers API contract for attach stream framing and client/server interoperability.
- **Risks:** Timeout-driven assertions can flake; manual hijack transport setup is brittle.
- **Study notes:** Non-TTY streams include 8-byte stdcopy headers; TTY collapses stdout/stderr behavior.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_build_test.go`
- **Purpose:** Broad API coverage for `/build` with remote Dockerfile/tar/git contexts, caching semantics, `ONBUILD`, `COPY/ADD`, ownership, and pull behavior.
- **Important symbols/config:** many `TestBuild*` cases; `getImageIDsFromBuild`; custom tar crafting; `dockerfile` query param handling; `pull=1`.
- **Dependencies:** `fakecontext`, `fakegit`, `fakestorage`, `request.Post`, API client image/build APIs.
- **Integration role:** Regression net for builder edge-cases and historical bugs (path normalization, cache invalidation, Dockerfile selection).
- **Risks:** Build output parsing and regex matching can break if output format changes; platform/runtime-specific skips.
- **Study notes:** `getImageIDsFromBuild` parses JSON stream lines via `Aux.ID`, useful for cache assertions.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_build_windows_test.go`
- **Purpose:** Windows-specific build regression around `$Recycle.Bin` handling.
- **Important symbols/config:** `//go:build windows`; `TestBuildWithRecycleBin`; Windows base image from `testEnv.PlatformDefaults.BaseImage`.
- **Dependencies:** `fakecontext`, `request.Post`.
- **Integration role:** Guards Windows path/case behavior in build context execution.
- **Risks:** Windows shell/path semantics can vary across base images.
- **Study notes:** Test ensures `dir $Recycle.Bin` fails while similarly-cased custom path still works as expected.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_containers_test.go`
- **Purpose:** Large API regression suite for container CRUD, stats, top, commit, mounts, validation, networking, and error handling.
- **Important symbols/config:** numerous `TestContainer*` and `TestContainers*`; helper types `ChannelBuffer`; helper funcs `UtilCreateNetworkMode`, `containerExit`.
- **Dependencies:** API types (`container`, `mount`, `network`), `client`, `request`, polling (`gotest.tools/poll`), CLI helpers.
- **Integration role:** Core compatibility coverage for container endpoints and daemon-side validation.
- **Risks:** Extremely broad and stateful; timing/polling and platform branches increase flake potential; many local-daemon assumptions.
- **Study notes:** Mount-validation matrix is especially important for platform differences and daemon-side error text expectations.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_containers_unix_test.go`
- **Purpose:** Unix implementation of `mountWrapper` helper for mount-propagation tests.
- **Important symbols/config:** `//go:build !windows`; `mountWrapper` calls `mount.Mount` and registers cleanup unmount.
- **Dependencies:** `github.com/moby/sys/mount`.
- **Integration role:** Enables Linux/Unix-only mount behavior checks used by container mount tests.
- **Risks:** Requires kernel/fs support; mount failures can be environmental.
- **Study notes:** Cleanup is tied to `t.Cleanup`, reducing leak risk in successful setup paths.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_containers_windows_test.go`
- **Purpose:** Windows-specific container mount test for named pipe (`npipe`) bind mount.
- **Important symbols/config:** `TestContainersAPICreateMountsBindNamedPipe`; Windows `winio.ListenPipe`; stub `mountWrapper` returns error.
- **Dependencies:** `go-winio`, container/mount/network API structs, API client.
- **Integration role:** Verifies host named pipe can be mounted and used inside container.
- **Risks:** Async pipe accept/read timing can flake under load.
- **Study notes:** `mountWrapper` deliberately unimplemented on Windows; shared helper name keeps call sites platform-neutral.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_exec_resize_test.go`
- **Purpose:** Covers `/exec/{id}/resize` validation and race regression when resizing immediately after exec start.
- **Important symbols/config:** `TestExecResizeAPIHeightWidthNoInt`; `TestExecResizeImmediatelyAfterExecStart`; concurrent loop (`n=10`) to amplify race.
- **Dependencies:** `request.Post`, `requestHijack`, JSON unmarshalling of exec create response.
- **Integration role:** Protects daemon against panic/race in exec startup/resize sequencing.
- **Risks:** Non-deterministic race repro; relies on concurrency pressure and timing.
- **Study notes:** Handles `io.ErrUnexpectedEOF` as potential daemon crash signal.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_exec_test.go`
- **Purpose:** Exec API behavior/regression tests: create/start validation, paused containers, detach semantics, repeated start, cleanup.
- **Important symbols/config:** helpers `createExecCmd`, `startExec`, `inspectExec`, `waitForExec`, `inspectContainer`.
- **Dependencies:** API client + raw request helpers, CLI container setup, polling.
- **Integration role:** Validates both API correctness and daemon internal exec state lifecycle.
- **Risks:** Busy-wait style `waitForExec` loop + timeouts; depends on daemon responsiveness.
- **Study notes:** `TestExecStateCleanup` checks on-disk state dir cleanup; explicitly marked as regression guard, not stable API.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_images_test.go`
- **Purpose:** Regression check that `/images/search` returns JSON content type.
- **Important symbols/config:** `TestAPIImagesSearchJSONContentType`; requires `Network`.
- **Dependencies:** `request.Get`.
- **Integration role:** Thin contract test for response headers/status.
- **Risks:** External/network dependency can add variability.
- **Study notes:** Minimal but important for client parsing expectations.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_inspect_test.go`
- **Purpose:** Validates inspect response shape/compatibility for containers and images across API versions.
- **Important symbols/config:** `TestInspectAPIContainerResponse`; `TestInspectAPIContainerVolumeDriver`; `TestInspectAPIBridgeNetworkSettings121`.
- **Dependencies:** API client inspect calls, `getInspectBody` helper (external in suite), container inspect types.
- **Integration role:** Protects backward-compatible inspect payload fields and migration of `VolumeDriver`.
- **Risks:** Field-presence assertions are sensitive to versioned schema changes.
- **Study notes:** Includes historical bug checks where JSON type conversion or field omission broke clients.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_logs_test.go`
- **Purpose:** Tests log endpoint behavior for follow, missing streams, not found, and `until` semantics.
- **Important symbols/config:** `TestLogsAPIWithStdout`, `TestLogsAPIFollowEmptyOutput`, `TestLogsAPIUntil*`.
- **Dependencies:** raw `request.Get`, API client `ContainerLogs`, `stdcopy`.
- **Integration role:** Verifies stream timing and server-side filtering/cutoff semantics.
- **Risks:** Time-based checks (`time.After`, elapsed thresholds) are prone to flakes.
- **Study notes:** `Until` tests parse RFC3339Nano timestamps and validate cutoff exclusion.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_network_test.go`
- **Purpose:** API tests for network inspect/create/connect/disconnect/delete and IPAM overlap rules.
- **Important symbols/config:** helpers `isNetworkAvailable`, `getNetworkResource`, `createNetwork`, `connectNetwork`, `disconnectNetwork`, `deleteNetwork`.
- **Dependencies:** network API types, request helpers, CLI for container setup.
- **Integration role:** Ensures daemon networking endpoint contracts and bridge/IPAM behavior.
- **Risks:** Linux-only assumptions in many tests; shared network namespace state can interfere if cleanup fails.
- **Study notes:** `createNetwork` supports both exact expected status and “not this status” via negative code convention.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_stats_test.go`
- **Purpose:** Stats endpoint tests for CPU/network metrics, stream behavior, and goroutine leak regression.
- **Important symbols/config:** `TestAPIStatsNoStreamGetCpu`; `TestAPIStatsNetworkStats`; helper `getNetworkStats`.
- **Dependencies:** `request.Get`, `system.Info`, `container.StatsResponse`, host `ping` command.
- **Integration role:** Confirms stats payload validity and daemon resource accounting side effects.
- **Risks:** Host tool dependency (`ping`), cgroup/runtime-specific skips, and timing make these environment-sensitive.
- **Study notes:** CPU formula differs Linux vs Windows; test explicitly guards unsupported combinations.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_swarm_node_test.go`
- **Purpose:** Swarm node API tests for listing, updating availability, removal, and drain/pause scheduling effects.
- **Important symbols/config:** `TestAPISwarmListNodes`, `TestAPISwarmNodeUpdate`, `TestAPISwarmNodeDrainPause`.
- **Dependencies:** `DockerSwarmSuite.AddDaemon`, daemon swarm helpers, polling/checker utilities.
- **Integration role:** Validates node-level control plane operations and task redistribution semantics.
- **Risks:** Cluster timing/race sensitivity; relies on reconciliation windows.
- **Study notes:** Uses active container counts as observable proxy for scheduler decisions.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_swarm_service_test.go`
- **Purpose:** Swarm service lifecycle tests: create/update/rollback, global mode, constraints, placement prefs, update order and failures.
- **Important symbols/config:** `setPortConfig`; tests for `UpdateOrderStartFirst`, failure action pause, role/label constraints.
- **Dependencies:** swarm API types, daemon helpers, `poll`, CLI fallback for rollback operations.
- **Integration role:** High-value coverage of scheduler/updater behavior and service-spec semantics.
- **Risks:** Long-running reconciliation and healthcheck gating can flake; depends on multi-daemon stability.
- **Study notes:** `insertDefaults` inspection path checks defaulted fields from service inspect API.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_swarm_test.go`
- **Purpose:** Broad swarm control-plane tests: init/join/leave, token rotation, manager role changes, leader election/quorum, cluster restart, CA rotation.
- **Important symbols/config:** `defaultReconciliationTimeout`; service constructors (`simpleTestService`, `serviceForUpdate`, `set*` mutators); `checkClusterHealth`.
- **Dependencies:** swarm APIs, daemon wrappers, request helpers, cfssl/swarmkit CA libs, polling.
- **Integration role:** Backbone regression suite for swarm cluster behavior under topology and failure transitions.
- **Risks:** Highest flake surface due to distributed timing, architecture-specific skips, and network/socket dependencies.
- **Study notes:** Many tests intentionally exercise failure paths and expect specific daemon error strings.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_api_test.go`
- **Purpose:** Defines `DockerAPISuite` scaffold and delegates teardown/timeout hooks to `DockerSuite`.
- **Important symbols/config:** `DockerAPISuite{ds *DockerSuite}`, `TearDownTest`, `OnTimeout`.
- **Dependencies:** shared suite infrastructure from `check_test.go`.
- **Integration role:** Base glue object so all `DockerAPISuite` tests share common lifecycle behavior.
- **Risks:** Minimal direct logic; correctness depends on `DockerSuite`.
- **Study notes:** Keep in sync with other suite wrappers (CLI/benchmark suites).

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_attach_test.go`
- **Purpose:** CLI attach behavior tests across multi-attach, restart/kill, TTY-without-stdin failure, disconnect semantics, paused-container errors.
- **Important symbols/config:** `DockerCLIAttachSuite`; `attachWait`; direct `exec.Command(dockerBinary, "attach", ...)`.
- **Dependencies:** CLI helpers, `icmd`, OS process pipes.
- **Integration role:** Verifies end-user `docker attach` UX/behavior beyond raw API.
- **Risks:** Process/pipe synchronization and timing prone to flakes.
- **Study notes:** Includes platform caveats and explicit Linux gating for unstable Windows behavior.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_attach_unix_test.go`
- **Purpose:** Unix-specific attach PTY behavior: attach exit on container stop, re-attach after detach, detach key sequence.
- **Important symbols/config:** `//go:build !windows`; uses `creack/pty`; escape sequence bytes `16,17` (`Ctrl-p`, `Ctrl-q`).
- **Dependencies:** pseudo-terminal handling, CLI helpers.
- **Integration role:** Validates interactive TTY control flow that only reproduces with PTY semantics.
- **Risks:** PTY timing and command wait races can be flaky.
- **Study notes:** Confirms detach does not stop container (`State.Running == true`) and attach session exits cleanly when expected.

