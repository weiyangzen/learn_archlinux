# Research: sources/virtualization-containers/moby/integration/system/cgroupdriver_systemd_test.go

Source group: `group-032758-026c7e782ceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/system/api_test.go`
- **Purpose:** Verifies daemon `404` responses are returned as JSON error payloads, not just status code.
- **Important symbols/config:** `TestAPIErrorNotFoundJSON`, `request.Get(..., request.JSON)`, `common.ErrorResponse`, expected `http.StatusNotFound`.
- **Dependencies:** `internal/testutil/request` transport helpers; `api/types/common` error model; `gotest.tools/assert`.
- **Integration role:** Guards API error contract consistency for unknown routes (`/notfound`), especially a known special 404 code path.
- **Risks:** Asserts exact message `"page not found"`; brittle if server message text changes while semantics remain valid.
- **Study notes:** Good example of validating both HTTP-level and JSON-level error behavior.

### `sources/virtualization-containers/moby/integration/system/cgroupdriver_systemd_test.go`
- **Purpose:** Regression test for systemd cgroup driver memory-limit handling (`moby#35123`).
- **Important symbols/config:** `hasSystemd()` checks `/run/systemd/system`; daemon started with `--exec-opt native.cgroupdriver=systemd`; memory set to `64MiB`.
- **Dependencies:** local daemon harness (`internal/testutil/daemon`), container fixture (`integration/internal/container`), API client inspect/start/remove flow.
- **Integration role:** Confirms end-to-end container resource config survives daemon + runtime path with systemd cgroups.
- **Risks:** Host-environment sensitivity (systemd presence, Linux behavior); skip coverage on Windows/non-systemd systems.
- **Study notes:** Useful pattern for “configure daemon + create container + inspect effective host config”.

### `sources/virtualization-containers/moby/integration/system/disk_usage_prune_test.go`
- **Purpose:** Reproduces/guards race where `DiskUsage` could fail during concurrent image deletion (`moby#51978`).
- **Important symbols/config:** `TestDiskUsageConcurrentPrune`; snapshotter-only gate; synthetic multilayer images (`numImages=10`, `layersPerImage=10`); concurrent `DiskUsage` + `ImageRemove`.
- **Dependencies:** daemon harness, image loaders (`integration/internal/image`, `specialimage.MultiLayerCustom`), OCI index type.
- **Integration role:** Exercises daemon/storage concurrency correctness under containerd image store.
- **Risks:** Timing-based test (`Sleep(1ms)`) may be flaky across slow/fast environments; ignores `ImageRemove` errors by design.
- **Study notes:** Uses buffered error channel and post-join assertions to capture transient API failures cleanly.

### `sources/virtualization-containers/moby/integration/system/disk_usage_test.go`
- **Purpose:** Comprehensive behavioral matrix for `/system/df` (`DiskUsage`) across empty state, after image load, and after running container.
- **Important symbols/config:** stepwise table (`empty`, `after LoadBusybox`, `after container.Run`); option-combination subtests for `Containers/Images/Volumes/BuildCache`; `Verbose: true`.
- **Dependencies:** local daemon, busybox fixture, container run helper, cmp options (`netip` comparable + ignore `containertypes.Summary.Status`).
- **Integration role:** Validates aggregate counters, reclaimable size, item details, and filtering semantics of disk-usage API response.
- **Risks:** Environment-conditional assertion for rootless snapshotter 4096-byte quirk (`moby#47119`); known non-parallel subtests due to pending fix.
- **Study notes:** Strong reference for expected invariants (e.g., active image count, reclaimable transitions, image/container linkage fields).

### `sources/virtualization-containers/moby/integration/system/event_test.go`
- **Purpose:** Validates event stream correctness for exec completion, non-blocking behavior, and volume-create dedup semantics.
- **Important symbols/config:** `apiClient.Events` with filters; checks `events.ActionExecDie` attributes (`execID`, `exitCode`); timing windows (`3s` timeout); `Since/Until` bounded queries.
- **Dependencies:** events/mount API types, container helper, request helper for daemon clock (`DaemonUnixTime`), channel-based event consumption.
- **Integration role:** Protects event API guarantees used by clients relying on real-time and historical filtered events.
- **Risks:** Timeout/race sensitivity; platform divergence (Windows skips); assumptions around EOF termination of bounded event query.
- **Study notes:** `getEvents` helper pattern demonstrates robust stream drain with EOF handling and timeout fallback.

### `sources/virtualization-containers/moby/integration/system/info_linux_test.go`
- **Purpose:** Linux-only API version-compat tests for `/info` field evolution.
- **Important symbols/config:** ad-hoc `legacyInfo/legacyCommit` structs; compares `/info` vs `/v1.48/info`; validates legacy bridge netfilter fields present in `v1.49` and removed in `v1.50`.
- **Dependencies:** raw HTTP request helper + manual JSON decode; map-based field presence checks.
- **Integration role:** Ensures backward compatibility and controlled deprecation behavior across versioned API endpoints.
- **Risks:** Tight coupling to exact version boundaries and field names; future version shifts require updates.
- **Study notes:** Good template for testing “field removed in latest but retained in older API versions”.

### `sources/virtualization-containers/moby/integration/system/info_test.go`
- **Purpose:** General `/info` correctness checks plus daemon-config-specific behaviors (warnings, debug mode, registry config).
- **Important symbols/config:** `TestInfoAPI`, `TestInfoAPIWarnings` (`-H=0.0.0.0:23756` warning text), `TestInfoDebug` (`--debug`), insecure registries and mirrors flags.
- **Dependencies:** daemon harness for isolated startup flags, `registry.IndexInfo` assertions, skip guards for remote/windows constraints.
- **Integration role:** Verifies that daemon runtime configuration is faithfully surfaced through Info API and that baseline fields are populated.
- **Risks:** String-contains checks for warning text can break on wording changes; ordering normalized manually for mirrors via `sort.Strings`.
- **Study notes:** Demonstrates split between “remote shared daemon” tests and “spawn dedicated daemon” tests for deterministic state.

### `sources/virtualization-containers/moby/integration/system/login_test.go`
- **Purpose:** Regression test for failed registry login path with invalid Docker Hub credentials (`GitHub 22244`).
- **Important symbols/config:** `RegistryLogin` with known bad creds; asserts unauthorized message and registry URL includes default host.
- **Dependencies:** internet connectivity gate (`requirement.HasHubConnectivity`), registry default host constant from daemon registry package.
- **Integration role:** Confirms user-facing auth failure error shape/content from registry client path.
- **Risks:** External dependency on Hub availability and error wording; network-dependent test skipped when no connectivity.
- **Study notes:** Simple negative test that validates both reason and target endpoint in error text.

### `sources/virtualization-containers/moby/integration/system/main_test.go`
- **Purpose:** Test harness bootstrap for `integration/system` package.
- **Important symbols/config:** global `testEnv`, `baseContext`; tracing setup/shutdown; `environment.New`, `EnsureFrozenImagesLinux`, `ProtectAll`, `Clean`.
- **Dependencies:** internal environment/tracing utilities and OpenTelemetry span/status APIs.
- **Integration role:** Centralizes per-suite environment initialization, cleanup discipline, and shared context propagation.
- **Risks:** Hard `panic` on setup failures; global mutable state means helper functions rely on `TestMain` execution order.
- **Study notes:** `setupTest` is the key entrypoint used by most tests for safety guards and automatic cleanup.

### `sources/virtualization-containers/moby/integration/system/ping_test.go`
- **Purpose:** Validates `/_ping` endpoint semantics and headers, plus swarm/buildkit capability headers via client ping response.
- **Important symbols/config:** `TestPingCacheHeaders`, `TestPingGet`, `TestPingHead`; swarm state transitions (inactive→active→inactive); builder version under default and buildkit-disabled config file.
- **Dependencies:** request helper for raw endpoint tests; daemon harness for swarm node and config-file startup; API `build`/`swarm` enums.
- **Integration role:** Protects lightweight health/version endpoint contract and feature-advertisement behavior consumed by clients.
- **Risks:** Multi-daemon/swarm tests skipped on remote/windows; config-file write/start order assumptions.
- **Study notes:** Clear distinction between raw HTTP behavior checks and higher-level client `Ping` struct assertions.

### `sources/virtualization-containers/moby/integration/system/version_test.go`
- **Purpose:** Validates server version payload structure and API minimum-version rejection behavior.
- **Important symbols/config:** finds `Engine` component in `version.Components`; checks detail keys (`ApiVersion`, `MinAPIVersion`, `Os`, `Experimental` parseable bool); constructs one-version-too-old client.
- **Dependencies:** API client with version override (`client.WithAPIVersion`), `testEnv.DaemonMinAPIVersion`, string/strconv parsing.
- **Integration role:** Enforces compatibility contract between daemon and version-negotiating clients.
- **Risks:** Exact full error-string assertion for old client can be brittle to message changes.
- **Study notes:** Good pattern for semantic + schema checks in version metadata, and for explicit min-version failure coverage.

