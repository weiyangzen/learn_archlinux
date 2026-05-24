# Research: sources/virtualization-containers/moby/integration-cli/docker_cli_registry_user_agent_test.go

Source group: `group-032694-e3cee5659e14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_info_test.go`
- **Purpose:** Validates `docker info` output shape and container state counters (`Containers`, `Running`, `Paused`, `Stopped`) across run/pause/stop transitions.
- **Important symbols/config:** `DockerCLIInfoSuite`, `TestInfoEnsureSucceeds`, `existingContainerStates()`, conditionals on `testEnv.DaemonInfo` (`OSType`, `ExperimentalBuild`) and `DaemonIsLinux()`.
- **Dependencies:** `integration-cli/cli` for command execution, `gotest.tools` assertions, JSON decode of `docker info --format "{{json .}}"`.
- **Integration role:** Guards CLI contract for human-readable and machine-readable `info` output; catches regressions in daemon info fields and accounting.
- **Risks:** String-prefix assertions are brittle to output wording changes; numeric extraction via `map[string]any` + `float64` casts can panic if fields change type/missing.
- **Study notes:** Compare this with API-level `Info` tests to separate formatting regressions from daemon data regressions.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_info_unix_test.go`
- **Purpose:** Confirms security options exposed by daemon (`apparmor`, `seccomp`) are present in API `Info`.
- **Important symbols/config:** `TestInfoSecurityOptions`, `seccompEnabled()`, `Apparmor()`, `config.SeccompProfileDefault`.
- **Dependencies:** `client.New(client.FromEnv)` + `apiClient.Info(...)`, Unix build tag `!windows`.
- **Integration role:** Verifies daemon security feature reporting consistency to clients.
- **Risks:** Environment-sensitive; skips unless local Linux daemon with seccomp/AppArmor available.
- **Study notes:** This is API-object validation (`info.SecurityOptions`), not CLI text parsing.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_inspect_test.go`
- **Purpose:** Broad validation of `docker inspect` behavior across image/container/plugin objects, type selection, formatting, mounts, network fields, timestamps, and error paths.
- **Important symbols/config:** `DockerCLIInspectSuite`; helper usage (`inspectField`, `inspectFieldJSON`, `dockerCmdWithError`); fixed image ID checks in `TestInspectImage`; `--type`, `-s`, template error tests.
- **Dependencies:** container/image API structs (`container.MountPoint`, `image.InspectResponse`), `specialimage`, CLI helpers, cross-platform gating.
- **Integration role:** High-coverage compatibility net for inspect semantics, including ambiguous names and partial IDs.
- **Risks:** Stable-hash assertion is intentionally strict and can break on serialization changes; many tests rely on exact error strings/format output.
- **Study notes:** Useful map of inspect edge-cases: object resolution precedence, fail-fast vs continue-on-error behavior, and network/mount JSON expectations.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_links_test.go`
- **Purpose:** Tests legacy `--link` behavior: name/alias resolution, hosts injection, updates across restart/rename, and invalid combinations.
- **Important symbols/config:** `DockerCLILinksSuite`, `testLinkPingOnNetwork`, `HostConfig.Links` inspection, `/etc/hosts` checks.
- **Dependencies:** Linux-only constraints, CLI run/exec/inspect flow, regex parsing for host-IP lines.
- **Integration role:** Preserves compatibility for legacy link networking semantics while coexisting with newer network modes.
- **Risks:** Link feature is legacy and behavior differs by network type; tests use ping timing and mutable container state (potential flake).
- **Study notes:** Pay attention to constraints around `--net=host`, user namespaces, and multiple links sharing alias names.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_login_test.go`
- **Purpose:** Covers login failure without TTY and auth flow to private registry.
- **Important symbols/config:** `TestLoginWithoutTTY`, `DockerRegistryAuthHtpasswdSuite.TestLoginToPrivateRegistry`.
- **Dependencies:** `os/exec` for raw command behavior, registry fixture suite with username/password.
- **Integration role:** Ensures CLI auth UX and error handling in interactive/non-interactive contexts.
- **Risks:** TTY behavior differs by platform/CLI version (explicit Windows skip note).
- **Study notes:** Distinguish CLI process/terminal behavior tests from registry auth protocol tests.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_logout_test.go`
- **Purpose:** Validates logout behavior with external credential helper and hostname/scheme normalization.
- **Important symbols/config:** `credsStore: "shell-test"` config, fixture helper binary path injection, config.json assertions before/after logout.
- **Dependencies:** temp config dirs/files, `docker-credential-shell-test`, private registry auth suite.
- **Integration role:** Protects auth config lifecycle correctness (store/login/push/logout/pull-fail).
- **Risks:** Depends on fixture binary availability and exact config JSON key patterns.
- **Study notes:** Good reference for credsStore precedence and cleanup semantics under mixed hostname formats.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_logs_test.go`
- **Purpose:** Exercises `docker logs` correctness: pagination boundaries, timestamps, stream routing, tail/since/follow semantics, and resource-leak regressions.
- **Important symbols/config:** `testLogsContainerPagination`, `ConsumeWithSpeed`, follow tests with `exec.Command`, goroutine-count stability checks.
- **Dependencies:** `daemon.New` isolated daemons, `containerd/log` timestamp format, polling and process control.
- **Integration role:** Verifies log transport reliability and daemon robustness under backpressure and follow termination.
- **Risks:** Time-sensitive/follow tests can be flaky; platform-specific skips indicate known instability.
- **Study notes:** Key for understanding STDOUT/STDERR multiplexing differences with/without TTY and follow lifecycle cleanup.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_netmode_test.go`
- **Purpose:** Validates allowed/forbidden `--net` combinations with hostname, links, DNS, add-host, publish/expose options.
- **Important symbols/config:** `dockerCmdWithFail`, `stringCheckPS`, conflict error message assertions.
- **Dependencies:** Linux daemon checks, CLI error-path testing.
- **Integration role:** Enforces network-mode option validation contract.
- **Risks:** Some validations are marked missing daemon-side (`Skip` FIXME), so coverage is partial.
- **Study notes:** Central place for explicit incompatibility matrix around `container:` and `host` modes.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_network_test.go`
- **Purpose:** Defines network-related suite scaffolding (`DockerCLINetworkSuite`, `DockerNetworkSuite`) and shared fields.
- **Important symbols/config:** Suite structs with `daemon.Daemon` and `httptest.Server`.
- **Dependencies:** `integration-cli/daemon`.
- **Integration role:** Structural anchor for network test files split by platform.
- **Risks:** No direct tests here; meaning depends entirely on companion files.
- **Study notes:** Read together with `docker_cli_network_unix_test.go` for actual behavior coverage.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_network_unix_test.go`
- **Purpose:** Large Unix network integration matrix: network create/list/inspect/connect/disconnect, IPAM behavior, DNS/alias/link semantics, restart persistence, plugin-driver interactions, conntrack cleanup.
- **Important symbols/config:** `setupRemoteNetworkDrivers` mock plugin endpoints; helpers (`assertNwList`, `getNwResource`, `verifyIPAddressConfig`, etc.); many `testRequires` gates.
- **Dependencies:** libnetwork plugin APIs (`driverapi`, `ipamapi`, remote APIs), netlink/nlwrap/unix conntrack, temporary daemon instances.
- **Integration role:** Core regression suite for networking stack and CLI->daemon contract, including daemon restart recovery scenarios.
- **Risks:** High environment coupling (root/networking/kernel features, plugin files under `/etc/docker/plugins`), long-running/stateful tests, potential flakes.
- **Study notes:** Treat as canonical map of legacy + user-defined network behaviors, especially around address assignment and multi-network endpoint state.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_plugins_logdriver_test.go`
- **Purpose:** Tests logging driver plugins for runtime log retrieval and `info` plugin listing behavior.
- **Important symbols/config:** `TestPluginLogDriver`, `TestPluginLogDriverInfoList`, plugin name `cpuguy83/docker-logdriver-test`.
- **Dependencies:** plugin install lifecycle, API `Info` inspection.
- **Integration role:** Ensures plugin log drivers function but do not appear incorrectly in v2 plugin list fields.
- **Risks:** External plugin availability/network dependency; architecture/OS gated.
- **Study notes:** Distinguishes active log-driver usage from informational metadata representation.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_plugins_test.go`
- **Purpose:** Comprehensive plugin lifecycle and behavior tests: install/enable/disable/remove/inspect/set/create/upgrade/metrics and in-use constraints.
- **Important symbols/config:** constants (`pNameWithTag`, `npNameWithTag`), `DockerPluginSuite` cases, `plugin.Create` fixture APIs.
- **Dependencies:** plugin fixtures, private registry/network access, daemon root dir filesystem checks, temporary configs.
- **Integration role:** Regression coverage for plugin subsystem state transitions and CLI ergonomics.
- **Risks:** External plugin pulls and timing-sensitive upgrade flows can flake; many tests assume Linux/amd64/local daemon.
- **Study notes:** Good source for expected error messages around “enabled/in use/already enabled/disabled” and prefix-ID operations.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_port_test.go`
- **Purpose:** Validates port mapping display and behavior (`docker port`, `ps` output, range allocation/exhaustion, publish/expose semantics, internal network behavior).
- **Important symbols/config:** `assertPortList`, `assertPortRange` (API-based validation), `verifyPortMap`.
- **Dependencies:** CLI + API client inspect, regex checks for dynamic published ports.
- **Integration role:** Ensures CLI presentation and actual port binding state remain coherent across networking changes.
- **Risks:** Output-format compatibility logic includes legacy IPv6 display fallback; port reuse tests can race with environment.
- **Study notes:** Useful for understanding precedence between explicit mappings and dynamic host-port selection.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_proxy_test.go`
- **Purpose:** Confirms CLI proxy behavior with Unix socket (proxy bypass) vs TCP daemon endpoint (proxy applies unless `NO_PROXY` set).
- **Important symbols/config:** `appendBaseEnv`, daemon start with `-H tcp://...:2375`, interface address discovery.
- **Dependencies:** environment variable handling (`HTTP_PROXY`, `NO_PROXY`, `DOCKER_HOST`), `icmd`.
- **Integration role:** Protects transport-layer proxy semantics for CLI daemon communication.
- **Risks:** Picks first non-loopback interface address; may vary across hosts.
- **Study notes:** Explicitly notes Go’s localhost proxy bypass behavior as test design constraint.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_prune_test.go`
- **Purpose:** Suite definition placeholder for prune tests.
- **Important symbols/config:** `DockerCLIPruneSuite`.
- **Dependencies:** none beyond suite embedding.
- **Integration role:** Organizational split; real coverage in Unix file.
- **Risks:** None in this file itself.
- **Study notes:** Use as entry point to locate platform-specific prune behavior tests.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_prune_unix_test.go`
- **Purpose:** Tests prune behavior for networks/images/containers/volumes with filters (`until`, `label`, negated label) and swarm network usage preservation.
- **Important symbols/config:** `pruneNetworkAndVerify`, config-based `pruneFilters`, daemon/image build helpers.
- **Dependencies:** polling utilities, swarm daemon setup, CLI build helpers.
- **Integration role:** Ensures prune safety (do not remove in-use resources) and filter precedence (CLI filters override config).
- **Risks:** Time-based filters (`until`) and reconciliation polling may be timing-sensitive.
- **Study notes:** Strong reference for filter semantics consistency across resource types.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_ps_test.go`
- **Purpose:** Extensive `docker ps` coverage: ordering, limits, size reporting, multiple filters (status/health/id/name/ancestor/label/network/ports/volume), display fields.
- **Important symbols/config:** `assertContainerList`, `checkPsAncestorFilterOutput`, many filter combinator tests.
- **Dependencies:** build helpers, health checks, legacy helper funcs for removing pre-existing containers.
- **Integration role:** Core CLI UX contract for container listing and filter logic.
- **Risks:** Relies on output table parsing and relative-time text; environment noise mitigated via helper filtering but still complex.
- **Study notes:** Useful to understand AND/OR behavior in multi-filter scenarios and image-reference resolution in ancestor filtering.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_pull_local_test.go`
- **Purpose:** Private-registry pull scenarios: alias tag isolation, concurrent pulls, failing concurrent pulls, ID stability, manifest-list handling, external auth helpers, implicit run-pull tag behavior.
- **Important symbols/config:** concurrent goroutine pull patterns; handcrafted OCI index injection in registry storage; external credsStore config.
- **Dependencies:** registry fixture internals, build helpers, OCI specs/digests.
- **Integration role:** Verifies pull correctness under concurrency, auth variations, and registry metadata edge cases.
- **Risks:** Direct manipulation of registry filesystem layout is brittle; concurrency tests can expose timing flakes.
- **Study notes:** Manifest-list injection test documents expected selection of platform-matching manifest and digest reporting.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_pull_test.go`
- **Purpose:** Central registry pull behavior checks: default tag/repo expansion, digest output, implicit reference variants, `scratch` rejection, all-tags behavior, cancel-on-client-disconnect, cross-OS manifest mismatch failures.
- **Important symbols/config:** `DockerHubPullSuite` pull helper usage, digest regex parsing, rate-limit skip logic.
- **Dependencies:** Docker Hub/network availability, platform requirements, snapshotter-specific skip for malformed fixture.
- **Integration role:** Protects user-facing pull workflow and error semantics from common registry interactions.
- **Risks:** External dependency on public registry and rate limits; fallback-to-v1 handling introduces retry complexity.
- **Study notes:** Good source for expected CLI messaging strings (“Using default tag”, “Image is up to date”, manifest mismatch text).

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_push_test.go`
- **Purpose:** Push-path coverage: basic/private pushes, invalid push targets, multi-tag/all-tags behavior, empty-layer push, concurrent push, cross-repo layer mount, auth/token-service error handling.
- **Important symbols/config:** token service mock (`getTestTokenService`), reference digest extraction, errgroup concurrency.
- **Dependencies:** private registry suites, HTTP test server, snapshotter-aware assertions.
- **Integration role:** Ensures push robustness, auth error translation, and distribution-optimized layer reuse behavior.
- **Risks:** Message assertions differ by backend (classic vs snapshotter/containerd), network/plugin dependencies.
- **Study notes:** Cross-repo push case is key for validating “Mounted from” optimization and digest stability across repos.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_registry_user_agent_test.go`
- **Purpose:** Verifies registry requests include expected combined User-Agent format with upstream client details.
- **Important symbols/config:** `regexpCheckUA`, `unescapeBackslashSemicolonParens`, mock registry handler capturing `User-Agent`.
- **Dependencies:** mock registry utility, daemon insecure-registry startup, regex-based validation.
- **Integration role:** Protects observability/attribution behavior for registry interactions (login/pull/push).
- **Risks:** Regex is format-sensitive; comments indicate known BuildKit deviation.
- **Study notes:** Useful for understanding expected UA passthrough shape: engine UA + escaped upstream client UA.

### FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_restart_test.go`
- **Purpose:** Validates restart command and restart-policy semantics, including logs after restart, volume mount stability, network interactions, process-kill auto-restart, and auto-remove behavior.
- **Important symbols/config:** policy tests (`no`, `always`, `on-failure:N`), `waitInspect` polling, direct PID kill path.
- **Dependencies:** OS process handling, container inspect fields (`RestartCount`, `State`, `HostConfig.RestartPolicy`), polling utilities.
- **Integration role:** Regression coverage for daemon restart manager and container lifecycle correctness under manual/automatic restart paths.
- **Risks:** Timing-sensitive waits and host PID kill assumptions (special handling/skips for Windows isolation modes).
- **Study notes:** Distinguish `docker restart` behavior from daemon-triggered policy restarts; both are explicitly covered.

