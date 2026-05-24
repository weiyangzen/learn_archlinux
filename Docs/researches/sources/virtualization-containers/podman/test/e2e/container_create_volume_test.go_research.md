# Research: sources/virtualization-containers/podman/test/e2e/container_create_volume_test.go

Source group: `group-034829-d8d107f2eaf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/e2e/common_test.go`
- **Purpose:** Core Linux/FreeBSD E2E harness for Podman: suite lifecycle, tempdir/cache/lock setup, remote/local option plumbing, helper assertions, cleanup, skip gates, and utility routines reused by most tests.
- **Important symbols/config:** `PodmanTestIntegration`, `PodmanSessionIntegration`, `PodmanTestCreateUtil`, `makeOptions`, `SynchronizedBeforeSuite/AfterSuite`, `GetSafeIPAddress`, `GetPort`, `setupRegistry`, `populateCache`, `Cleanup`, `PodmanExitCleanly*`, many `SkipIf*`.
- **Dependencies:** Ginkgo/Gomega test runtime, Podman test utils, podman binaries (`podman`, `podman-remote`, `quadlet`, `conmon`), storage lockfile/reexec/stringid libs, host tools (`jq`, `systemctl`, `journalctl`, `ip`), TLS/x509 generation.
- **Integration role:** This is the test substrate; nearly every E2E file depends on these wrappers and global vars (`podmanTest`, `ImageCacheDir`, `LockTmpDir`, runtime/env setup behavior).
- **Risks:** Heavy global mutable state + env vars can cause inter-test coupling; parallel safety is heuristic in IP/port helpers; remote/local behavior divergence; cleanup checks are runtime-dependent (`runc` stderr exceptions); cache/registry assumptions can flake in constrained CI.
- **Study notes:** Understand `makeOptions` first (remote vs local path), then suite sync hooks, then helper semantics (`Podman`, `PodmanNoCache`, `PodmanExitCleanly`) before reading individual test files.

### FILE: `sources/virtualization-containers/podman/test/e2e/common_windows_test.go`
- **Purpose:** Minimal Windows-specific E2E harness.
- **Important symbols/config:** Windows `PodmanTestIntegration`, `PodmanTestCreate`, `makeOptions` passthrough, `skipIfNotAdmin`.
- **Dependencies:** Ginkgo/Gomega, Podman utils, `pkg/machine/windows` for admin-right checks.
- **Integration role:** Replaces Linux harness on Windows build tags with lightweight setup/teardown and `podman.exe` path selection.
- **Risks:** Much less helper coverage than Linux; tests relying on Linux-only helpers won’t port; admin-only scenarios gated manually.
- **Study notes:** Treat as compatibility shim, not feature-equivalent harness.

### FILE: `sources/virtualization-containers/podman/test/e2e/config.go`
- **Purpose:** Shared image constants and runtime cache-dir variable.
- **Important symbols/config:** `ALPINE`, `BB`, `FEDORA_MINIMAL`, digest/ID pins, `ImageCacheDir`.
- **Dependencies:** Referenced broadly by tests and cache warm-up in `common_test.go`.
- **Integration role:** Central test image vocabulary across suites.
- **Risks:** Image tags can drift; pinned digests/IDs may require coordinated refresh.
- **Study notes:** Distinguish mutable tags (`:latest`) vs digest/ID assertions.

### FILE: `sources/virtualization-containers/podman/test/e2e/config_amd64.go`
- **Purpose:** amd64-specific storage defaults and cache image list.
- **Important symbols/config:** `STORAGE_FS`, `STORAGE_OPTIONS`, `CACHE_IMAGES`, architecture image constants.
- **Dependencies:** Consumed by harness init and many tests expecting cached images.
- **Integration role:** Architecture-conditioned fixture selection.
- **Risks:** Cache list completeness affects test latency/stability.
- **Study notes:** Compare with other arch files for feature parity gaps.

### FILE: `sources/virtualization-containers/podman/test/e2e/config_arm64.go`
- **Purpose:** arm64-specific equivalent config.
- **Important symbols/config:** Arm-specific `NGINX_IMAGE`, `CACHE_IMAGES` includes `FEDORA_MINIMAL`.
- **Dependencies:** Same pattern as amd64.
- **Integration role:** Ensures arm64-compatible fixtures.
- **Risks:** Alternate registries/images (`quay.io/lsm5/...`) may behave differently.
- **Study notes:** Useful for diagnosing arch-only failures.

### FILE: `sources/virtualization-containers/podman/test/e2e/config_ppc64le.go`
- **Purpose:** ppc64le-specific config with reduced cache set.
- **Important symbols/config:** `NGINX_IMAGE` ppc64le variant, `REGISTRY_IMAGE` left empty string.
- **Dependencies:** Test paths touching registry may require special handling.
- **Integration role:** Adapts coverage for ppc64le constraints.
- **Risks:** Empty `REGISTRY_IMAGE` is a sharp edge for generic helpers/tests.
- **Study notes:** Check skips/guards around registry usage on ppc64le.

### FILE: `sources/virtualization-containers/podman/test/e2e/config_test.go`
- **Purpose:** Extra shared image constant for volume plugin tests.
- **Important symbols/config:** `volumeTest`.
- **Dependencies:** Pulled during suite cache prep.
- **Integration role:** Small config extension used by specific tests.
- **Risks:** Stale tag can break initialization early.
- **Study notes:** Impacts startup even if specific tests are not run.

### FILE: `sources/virtualization-containers/podman/test/e2e/container_clone_test.go`
- **Purpose:** Validate `podman container clone` behavior across naming, images, resources, pod/network membership, env/secrets/healthcheck, destroy/force flows.
- **Important symbols/config:** Uses `container clone` flags (`--name`, `--pod`, `--destroy`, `-f`, `--cpus`, `--run`), inspect assertions on `HostConfig`, `Config`, `Pod`.
- **Dependencies:** Harness helpers, inspect JSON structs, ALPINE/FEDORA/NGINX images.
- **Integration role:** Regression suite for clone semantics and metadata preservation.
- **Risks:** High coupling to exact inspect fields and warning behavior; remote unsupported and skipped.
- **Study notes:** Good map of clone inheritance rules and override precedence.

### FILE: `sources/virtualization-containers/podman/test/e2e/container_create_volume_test.go`
- **Purpose:** Tests `prepare_volume_on_create` behavior from `containers.conf`.
- **Important symbols/config:** `buildDataVolumeImage`, `createContainersConfFile`, `checkDataVolumeContainer`.
- **Dependencies:** Runtime config env (`CONTAINERS_CONF`), volume inspect data.
- **Integration role:** Verifies data-volume copy policy during create/run.
- **Risks:** Relies on temp config and remote service restart correctness.
- **Study notes:** Clear example of server-side config impact on container initialization.

### FILE: `sources/virtualization-containers/podman/test/e2e/container_iface_name_test.go`
- **Purpose:** Validates interface naming inside containers for bridge/macvlan/ipvlan under `interface_name` config and parent-device scenarios.
- **Important symbols/config:** `createContainersConfFileWithDeviceIfaceName`, `createNetworkDevice/deleteNetworkDevice`, network create/connect flows.
- **Dependencies:** `ip` tool on host/container, root privileges for parent NIC creation.
- **Integration role:** Covers network namespace/interface naming policy correctness.
- **Risks:** Network setup teardown in parallel tests can flake; rootless limitations; physical host networking assumptions.
- **Study notes:** Good reference for `ethX` vs parent-name expectations.

### FILE: `sources/virtualization-containers/podman/test/e2e/container_inspect_test.go`
- **Purpose:** Ensures inspect output correctness for annotations, exposed ports, volumes-from metadata, and secret env masking.
- **Important symbols/config:** Assertions on `define.InspectContainerData`, annotation keys, `NetworkSettings.Ports`, `Config.ExposedPorts`, `VolumesFrom`.
- **Dependencies:** inspect structs, `annotations` package constants.
- **Integration role:** Contract tests for CLI/API inspect schema and redaction behavior.
- **Risks:** Output formatting/order (`ps --format`) can be brittle.
- **Study notes:** Useful for downstream tooling relying on inspect JSON guarantees.

### FILE: `sources/virtualization-containers/podman/test/e2e/containers_conf_test.go`
- **Purpose:** Broad validation of `containers.conf` and override semantics (limits, caps, namespaces, journald, dns, sysctl, tz, umask, hosts handling, runtime, infra image, remote/client split).
- **Important symbols/config:** Extensive env switching (`CONTAINERS_CONF`, `_OVERRIDE`), helper `verifyNSHandling`, nested `base_hosts_file` contexts.
- **Dependencies:** Systemd/journald availability, runtime differences (`crun`/`runc`), remote service restart, host namespace files.
- **Integration role:** Primary behavior contract for config-driven defaults/overrides and remote-vs-local precedence.
- **Risks:** Highly environment-sensitive; many tests can flake on host policy differences; contains historical FIXME and behavior quirks.
- **Study notes:** Key file for understanding Podman configuration layering and precedence.

### FILE: `sources/virtualization-containers/podman/test/e2e/cp_test.go`
- **Purpose:** Smoke tests for `podman cp` (file roundtrip, pid host mode, symlink, volume path resolution, ownership behavior, rootfs copy, stopped-container volume copy).
- **Important symbols/config:** `cp` with various source/dest forms, `--pause=false`, ownership checks via `ls -l`.
- **Dependencies:** Host filesystem semantics, container states, volume inspect/mountpoints.
- **Integration role:** Sanity and regression coverage for copy path resolution and metadata behavior.
- **Risks:** Ownership assertions can vary by user namespace/rootless mode; intentionally limited breadth (system tests hold deeper coverage).
- **Study notes:** Focus on path interpretation rules and stopped-container volume handling.

### FILE: `sources/virtualization-containers/podman/test/e2e/create_staticip_test.go`
- **Purpose:** Validates `create --ip` parsing, allocation checks, and duplicate-IP conflict handling.
- **Important symbols/config:** `GetSafeIPAddress`, explicit expected error strings, rootless skip branches.
- **Dependencies:** Default network behavior, inspect polling for assignment race.
- **Integration role:** Static IP assignment correctness and conflict detection.
- **Risks:** Known heuristic IP allocator; race windows mitigated by polling but still environment-sensitive.
- **Study notes:** Demonstrates when static IP is accepted at create time vs rejected at start time.

### FILE: `sources/virtualization-containers/podman/test/e2e/create_staticmac_test.go`
- **Purpose:** Tests `--mac-address` on default and custom networks.
- **Important symbols/config:** Rootless error expectation, custom network create/remove.
- **Dependencies:** Network backend support for static MAC.
- **Integration role:** Basic coverage for static MAC assignment.
- **Risks:** Rootless/bridge mode differences can change expected outcomes.
- **Study notes:** Small targeted suite; complements static IP tests.

### FILE: `sources/virtualization-containers/podman/test/e2e/create_test.go`
- **Purpose:** Large matrix for `podman create` behavior: image pull/auth/policy, mounts/pods/platform, labels, restart policy, resource flags, tz/umask, pod conflicts, chrootdirs, etc.
- **Important symbols/config:** Many flag combinations, inspect-field assertions, helper usage (`RunTopContainerInPod`, `BuildImage`, etc.).
- **Dependencies:** Registry setup, arch manifests/digests constants, runtime-specific paths, remote/local flag support.
- **Integration role:** Core command-contract suite for create semantics and regressions.
- **Risks:** Very broad and brittle to CLI text changes; includes arch/runtime conditional branches and known skips.
- **Study notes:** Read by topic (network/pod, image resolution, resource limits) rather than linearly.

### FILE: `sources/virtualization-containers/podman/test/e2e/diff_test.go`
- **Purpose:** Tests `podman diff` and `podman image diff` output/format/error behavior.
- **Important symbols/config:** Comparisons across container vs committed image, same-name image/container ambiguity, `--format=json`.
- **Dependencies:** Build helper and deterministic file creation.
- **Integration role:** Verifies filesystem delta reporting semantics.
- **Risks:** Output ordering handled via sort in some tests but not all; remote/local message differences.
- **Study notes:** Highlights resolution precedence (`diff name` prefers image over container).

### FILE: `sources/virtualization-containers/podman/test/e2e/events_test.go`
- **Purpose:** Validates event generation/filtering/formatting across containers, pods, networks, healthchecks, artifacts, and time windows.
- **Important symbols/config:** `events --filter`, `--since/--until`, JSON decode into `system.Event`, async goroutine test for future `--until`.
- **Dependencies:** Event backend reliability/timing, artifact/registry helpers, remote ordering quirks.
- **Integration role:** Contract suite for observability/event stream behavior.
- **Risks:** Time-based tests are naturally flaky; explicit remote order workaround indicates nondeterminism.
- **Study notes:** Strong reference for expected event payload fields and filter semantics.

### FILE: `sources/virtualization-containers/podman/test/e2e/exec_test.go`
- **Purpose:** Comprehensive `podman exec` coverage: errors, env/user/workdir, capabilities, privileged interactions, TTY, detach, secrets, wait/no-session behavior.
- **Important symbols/config:** Many capability checks via `/proc/self/status`, `--privileged`, `--user`, `--wait`, `--no-session`, exit-code assertions.
- **Dependencies:** Runtime differences (`runc` vs others), remote feature gaps, container images with required tools.
- **Integration role:** Critical runtime behavior suite for exec process model and security semantics.
- **Risks:** Multiple similarly named tests (`podman exec --privileged`) reduce readability; capability masks and error text can vary by runtime/kernel.
- **Study notes:** Useful for privilege/capability inheritance rules and exec lifecycle edge cases.

### FILE: `sources/virtualization-containers/podman/test/e2e/exists_test.go`
- **Purpose:** Verifies `image/container/pod exists` exit-code semantics across identifiers (name/full/short ID).
- **Important symbols/config:** Direct `exists` command checks with expected code `0` vs `1`.
- **Dependencies:** Minimal; uses harness create/run helpers.
- **Integration role:** CLI scripting contract for existence probes.
- **Risks:** Historically noted pod exit-code mismatch comment; behavior may regress across remote/local.
- **Study notes:** Good baseline for automation-friendly checks.

### FILE: `sources/virtualization-containers/podman/test/e2e/export_test.go`
- **Purpose:** Tests `export` output path handling and event emission.
- **Important symbols/config:** `export -o`, filename validation (`:` invalid), follow-up `events` filter for `export`.
- **Dependencies:** Host filesystem and event backend.
- **Integration role:** Ensures container filesystem export path validation and observability.
- **Risks:** Event lookup uses recent-time window, may be timing-sensitive on slow CI.
- **Study notes:** Small focused suite linking command side effect to events.

### FILE: `sources/virtualization-containers/podman/test/e2e/farm_test.go`
- **Purpose:** Validates `podman farm` management commands (create/list/update/rm/rm --all) using synthetic system connections config.
- **Important symbols/config:** `setupContainersConfWithSystemConnections`, `farmListCmd`, update flags `--add/--remove/--default`.
- **Dependencies:** `PODMAN_CONNECTIONS_CONF` and `CONTAINERS_CONF` file wiring; no live API service required in this context.
- **Integration role:** Command-level coverage for build-farm metadata/state operations.
- **Risks:** Assertions depend on exact list output formatting/order; config-file JSON shape is hardcoded.
- **Study notes:** Good reference for expected farm UX and error paths for nonexistent farms/connections.

