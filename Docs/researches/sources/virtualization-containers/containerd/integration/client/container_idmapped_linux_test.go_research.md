# Research: sources/virtualization-containers/containerd/integration/client/container_idmapped_linux_test.go

Source group: `group-028442-80844b974d3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/integration/client/benchmark_test.go`
- **Purpose:** Microbenchmarks container lifecycle hot paths: `NewContainer` creation and task start.
- **Important symbols/config:** `BenchmarkContainerCreate`, `BenchmarkContainerStart`, `b.ResetTimer()`, shared `spec` from `oci.GenerateSpec`, cleanup via `WithSnapshotCleanup`.
- **Dependencies:** containerd client API (`NewContainer`, `NewTask`, `Start`), `oci` spec generation, seed image from `testImage`.
- **Integration role:** Performance guardrail for client-side container creation/start behavior in integration environment.
- **Risks:** Benchmarks include real daemon/image/snapshot overhead; results sensitive to host snapshotter/runtime and cached image state.

### `sources/virtualization-containers/containerd/integration/client/client.go`
- **Purpose:** Common test harness state and context wiring for integration client tests.
- **Important symbols/config:** globals `address`, `testSnapshotter`, `ctrd`; `testContext()` injects namespace `testing`; `createShimDebugConfig()` writes temp config enabling runtime v1 shim debug.
- **Dependencies:** `flag`, `namespaces`, `logtest`, `defaults`.
- **Integration role:** Central setup primitive used by most tests/benchmarks.
- **Risks:** `testContext` still uses `context.Background()` (comment notes migration needed); global mutable state can couple tests.

### `sources/virtualization-containers/containerd/integration/client/client_test.go`
- **Purpose:** Main integration suite bootstrap and broad client behavior tests (pull, fetch, reconnect, runtime info, tracing, concurrency limits).
- **Important symbols/config:** `TestMain` starts/stops dedicated daemon unless `-no-daemon`; sets namespace default snapshotter label; pre-pulls `testImage`; flags `-no-criu`, `-no-shim-cgroup`.
- **Dependencies:** daemon helper, containerd APIs (images/content/leases/namespaces), OpenTelemetry, `platforms`, `errdefs`, `testutil.RequiresRootM`.
- **Integration role:** Orchestrates full test environment and validates foundational client contract across image/task/runtime surfaces.
- **Risks:** Heavy global setup; external registry/network and CI-specific flakiness (explicit Cirrus skip); behavior differs by env vars (`TEST_RUNTIME`, `TEST_SNAPSHOTTER`).

### `sources/virtualization-containers/containerd/integration/client/client_ttrpc_test.go`
- **Purpose:** Validates ttrpc client construction, reconnect, and close semantics.
- **Important symbols/config:** `ttrpcutil.NewClient(address + ".ttrpc")`, `EventsService().Forward(...)`, expected `ttrpc.ErrClosed` post-close.
- **Dependencies:** ttrpc events API, namespace defaults, protobuf timestamp utilities.
- **Integration role:** Coverage for non-gRPC control path reliability.
- **Risks:** Assumes `.ttrpc` endpoint exists and is healthy; short-mode skips.

### `sources/virtualization-containers/containerd/integration/client/client_unix.go`
- **Purpose:** Unix default integration daemon paths.
- **Important symbols/config:** `defaultRoot=/var/lib/containerd-test`, `defaultState=/run/containerd-test`, `defaultAddress=/run/containerd-test/containerd.sock`.
- **Dependencies:** build tag `!windows`.
- **Integration role:** Baseline path constants consumed by daemon/test setup.
- **Risks:** Requires root/system paths; potential conflict with stale state if cleanup fails.

### `sources/virtualization-containers/containerd/integration/client/client_unix_test.go`
- **Purpose:** Unix-specific tests around runtime options propagation into task create requests.
- **Important symbols/config:** `fakeTaskService` intercepts `CreateTaskRequest`; verifies merge/override of runtime `options.Options` vs `NewTaskOpts` (`WithUIDOwner`, `WithShimCgroup`).
- **Dependencies:** task API proto, runc options typeurl marshaling, cmp/prototestutil.
- **Integration role:** Guards option precedence and client request-shaping correctness.
- **Risks:** Uses fake service for request inspection (good isolation) but only covers selected fields.

### `sources/virtualization-containers/containerd/integration/client/client_windows.go`
- **Purpose:** Windows default daemon address constant.
- **Important symbols/config:** `defaultAddress=\\.\pipe\containerd-containerd-test`.
- **Dependencies:** build tag `windows`.
- **Integration role:** Windows equivalent of unix address defaults.
- **Risks:** File has duplicated copyright header block (non-functional but noisy).

### `sources/virtualization-containers/containerd/integration/client/client_windows_test.go`
- **Purpose:** Windows test image/runtime defaults by host OS build.
- **Important symbols/config:** build-to-image mapping via `osversion.Build()`; fallback to `ltsc2022` for newer builds; sets `defaultRoot/defaultState`, command helpers.
- **Dependencies:** `hcsshim/osversion`, integration images list.
- **Integration role:** Ensures tests choose compatible nanoserver image for host kernel compatibility.
- **Risks:** Unknown/older unmapped builds panic; image availability depends on external registry.

### `sources/virtualization-containers/containerd/integration/client/container_checkpoint_test.go`
- **Purpose:** Linux CRIU checkpoint/restore integration coverage, including TTY and image-path restore flow.
- **Important symbols/config:** `supportsCriu` gate; checkpoint opts (`WithCheckpointRuntime/RW/Task/...`), restore opts, `WithCheckpointImagePath`/`WithRestoreImagePath`.
- **Dependencies:** task/container APIs, `cio` for interactive IO, `syscall` signals.
- **Integration role:** Verifies lifecycle correctness across checkpoint state transitions and restored process behavior.
- **Risks:** High flake potential (timing, CRIU/kernel/runtime compatibility); long-running and resource-heavy.

### `sources/virtualization-containers/containerd/integration/client/container_fuzz_test.go`
- **Purpose:** OSS-Fuzz-style integration fuzzers for daemon startup, import, and container creation.
- **Important symbols/config:** staged init flags (`haveDownloaded...`), optional runtime binary download/extract, `doFuzz` imports random tar archives and creates containers with fuzzed specs.
- **Dependencies:** `go-fuzz-headers`, HTTP download, shell `tar`, daemon helpers, containerd APIs.
- **Integration role:** Stresses robustness against malformed/edge-case image/container inputs.
- **Risks:** Global mutable state across iterations; network/download path in fuzz mode; potential leftover socket/state management complexity.

### `sources/virtualization-containers/containerd/integration/client/container_idmapped_linux_test.go`
- **Purpose:** Validates overlayfs idmapped mount behavior and ownership mapping outcomes.
- **Important symbols/config:** checks `overlayutils.SupportsIDMappedMounts`; test matrix for single/multi maps and parallel unpack; verifies `upperdir` UID/GID.
- **Dependencies:** userns mapping types, snapshot remapper opts, overlay snapshotter.
- **Integration role:** Ensures userns remapping + snapshot labels produce expected filesystem ownership semantics.
- **Risks:** Kernel/snapshotter feature-dependent; assumes overlay mount option parsing shape.

### `sources/virtualization-containers/containerd/integration/client/container_linux_test.go`
- **Purpose:** Linux-focused task/container behavior suite: cgroups updates, shim cgroup placement, fd/socket leak checks, restart regressions, userns, capabilities, known issue regressions.
- **Important symbols/config:** tests for `task.Update` resources, `WithShimCgroup`, daemon restart handling, runc failpoint profiles (`issue9103`, `delayExec`), parallel unpack regression (`Issue13030`).
- **Dependencies:** cgroups v1/v2 libs, runc options/failpoint infra, unix syscalls, `fifosync`.
- **Integration role:** Deep runtime correctness and regression safety net for Linux container execution paths.
- **Risks:** Many timing-sensitive and environment-sensitive cases (runc flavor, kernel/cgroup mode, binary availability).

### `sources/virtualization-containers/containerd/integration/client/container_test.go`
- **Purpose:** Cross-platform core container/task API integration tests (create/start/wait/kill/exec/io/spec/labels/events/restarts/PTY/etc.).
- **Important symbols/config:** helper IO wrappers (`directIO`), broad coverage of `Container`/`Task` methods, event regression tests (`Issue4769`, `Issue6429`).
- **Dependencies:** containerd client/core image APIs, OCI spec opts, event service/typeurl, runtime-conditional behavior.
- **Integration role:** Primary end-to-end correctness suite for client-facing container lifecycle semantics.
- **Risks:** Very large surface; parallel tests with shared daemon/global namespace can expose race/cross-test interference if isolation assumptions break.

### `sources/virtualization-containers/containerd/integration/client/content_test.go`
- **Purpose:** Runs containerd content-store testsuite against remote client-backed store.
- **Important symbols/config:** `newContentStore` wraps tests in per-run namespace + lease; cleanup aborts writers and deletes content per generated namespace.
- **Dependencies:** `core/content/testsuite`, namespace and lease APIs.
- **Integration role:** Adapts generic content testsuite to integration client transport.
- **Risks:** Cleanup relies on complete status/list/walk calls; failures can leave residual content.

### `sources/virtualization-containers/containerd/integration/client/convert_test.go`
- **Purpose:** Verifies image conversion pipeline (Docker->OCI media types, compressed->uncompressed layers, platform narrowing).
- **Important symbols/config:** `converter.Convert` with `WithDockerToOCI`, `uncompress.LayerConvertFunc`, `WithPlatform`.
- **Dependencies:** image converter packages, content store manifest/platform helpers.
- **Integration role:** Ensures conversion feature outputs structurally correct OCI artifacts.
- **Risks:** Depends on source image fetch and expected media-type assumptions.

### `sources/virtualization-containers/containerd/integration/client/daemon.go`
- **Purpose:** Thin process manager for starting/stopping/restarting a `containerd` daemon in tests.
- **Important symbols/config:** `daemon.start`, `waitForStart` (polls `IsServing`, validates plugin init errors), `Restart` with OS-specific stop signal.
- **Dependencies:** `os/exec`, containerd client introspection API, plugin error filtering (`ErrSkipPlugin`).
- **Integration role:** Core infra enabling controlled daemon lifecycle during integration tests.
- **Risks:** Holds mutex while doing blocking operations (`Wait`/`Restart` paths); restart race/error handling complexity.

### `sources/virtualization-containers/containerd/integration/client/daemon_config_linux_test.go`
- **Purpose:** Validates daemon config options are honored (`runtime_root`, cgroup path).
- **Important symbols/config:** uses `newDaemonWithConfig`; `TestDaemonRuntimeRoot`; cgroup1-only `TestDaemonCustomCgroup`.
- **Dependencies:** cgroups library, runtime options, proc mountinfo parsing.
- **Integration role:** Config-level regression tests for daemon behavior.
- **Risks:** Host cgroup topology dependent; cleanup of custom cgroup paths is best-effort.

### `sources/virtualization-containers/containerd/integration/client/export_test.go`
- **Purpose:** Exercises export permutations across platforms, missing content handling, docker manifest inclusion, and OCI annotation correctness.
- **Important symbols/config:** table-driven `TestExportAllCases`; `archive.WithSkipMissing`, `WithSkipDockerManifest`, `WithPlatform`; helpers inspect tar content and descriptor closure.
- **Dependencies:** archive/image/content APIs, OCI spec structures, UUID namespaces.
- **Integration role:** Ensures exported tarballs are structurally valid and policy-compliant for selected export modes.
- **Risks:** Complex matrix; relies on fetched content shape and platform availability (Windows skips).

### `sources/virtualization-containers/containerd/integration/client/helpers_unix.go`
- **Purpose:** Unix helper shims.
- **Important symbols/config:** `forceRemoveAll` passthrough to `os.RemoveAll`; `SkipTestOnHost` always false.
- **Dependencies:** stdlib only.
- **Integration role:** OS abstraction for cleanup/host gating hooks.
- **Risks:** Simple remove may fail on mounted/busy resources (handled elsewhere).

### `sources/virtualization-containers/containerd/integration/client/helpers_unix_test.go`
- **Purpose:** Unix-specific test helper constructors for command/spec/io behavior.
- **Important symbols/config:** newline constant `\n`, `withExitStatus`, `withProcessArgs`, `newDirectIO` using FIFO-backed `cio.NewDirectIO`.
- **Dependencies:** OCI/cio/container types.
- **Integration role:** Shared utility layer for unix test cases.
- **Risks:** Helper semantics (e.g., shell wrapping) influence many tests; changes ripple broadly.

### `sources/virtualization-containers/containerd/integration/client/helpers_windows.go`
- **Purpose:** Windows-aware recursive cleanup for containerd root, including WCOW snapshot layer teardown.
- **Important symbols/config:** `forceRemoveAll` detects windows snapshotter dir, calls `cleanupWCOWLayers`/`cleanupWCOWLayer` using hcsshim unprepare/deactivate/destroy; `SkipTestOnHost` for WS2025.
- **Dependencies:** hcsshim, Windows error codes, filesystem walk.
- **Integration role:** Critical for reliable Windows test teardown where plain `RemoveAll` is insufficient.
- **Risks:** Layer ordering/error handling is sensitive; partial cleanup can poison later tests.

### `sources/virtualization-containers/containerd/integration/client/helpers_windows_test.go`
- **Purpose:** Windows test helpers mirroring unix helpers with cmd semantics.
- **Important symbols/config:** newline `\r\n`, command wrappers prepend `cmd /c`, in-memory `newDirectIO`.
- **Dependencies:** OCI/cio, bytes/io.
- **Integration role:** Keeps cross-platform tests uniform while adapting process invocation/IO behavior.
- **Risks:** In-memory IO differs from FIFO behavior on unix; may mask timing/io edge cases.

### `sources/virtualization-containers/containerd/integration/client/image_test.go`
- **Purpose:** Image API behavior checks: unpack status, distribution source labels, usage accounting, snapshotter compatibility validation.
- **Important symbols/config:** `Image.IsUnpacked/Unpack/Usage`, `WithUsageManifestLimit`, `WithManifestUsage`, `WithSnapshotterPlatformCheck`.
- **Dependencies:** image/content/labels/platform APIs, defaults snapshotter.
- **Integration role:** Validates image metadata/usage semantics exposed by client.
- **Risks:** External registry dependence and platform-specific expected failures.

### `sources/virtualization-containers/containerd/integration/client/import_test.go`
- **Purpose:** Comprehensive import/export and transfer import tests across Docker/OCI formats, malformed/missing content, ref translation, labels, digest refs.
- **Important symbols/config:** large table-driven `TestImport`; synthetic tar assembly helpers (`createManifest`, `createIndex`, etc.); `TestTransferImport` with transfer APIs.
- **Dependencies:** archive/tar test utilities, transfer framework, image/content APIs, UUID namespaces.
- **Integration role:** Major compatibility and correctness coverage for import pipelines and reference mapping rules.
- **Risks:** High complexity; subtle descriptor/ref expectation coupling can be brittle.

### `sources/virtualization-containers/containerd/integration/client/lease_test.go`
- **Purpose:** Validates lease resource tracking and GC interaction with content vs snapshot retention.
- **Important symbols/config:** create lease, add/list/delete `leases.Resource` (`snapshots/<name>`), verify content deleted but snapshot retained until lease removal.
- **Dependencies:** leases/image/content/snapshot services, chainID computation.
- **Integration role:** Ensures lease semantics protect referenced resources as intended.
- **Risks:** Snapshotter differences by OS (`native` vs `windows`) may affect behavior.

### `sources/virtualization-containers/containerd/integration/client/migration_test.go`
- **Purpose:** Tests `containerd config migrate` output against expected current-default config and historical fixtures.
- **Important symbols/config:** `currentDefaultConfig()`, conditional historical tests only on linux/amd64 with specific plugin markers, value-replacement helper for custom fixture expectation.
- **Dependencies:** `exec.Command("containerd"... )`, regex text rewriting.
- **Integration role:** Guards config migration stability/compatibility across versions.
- **Risks:** Strict string equality can fail from benign formatting/order changes.

### `sources/virtualization-containers/containerd/integration/client/mount_manager_linux_test.go`
- **Purpose:** Tests MountManager listing/info and runtime rootfs mount composition (`format/overlay` with template refs).
- **Important symbols/config:** `TestMountAtRuntime` builds loopback xfs image, overlay mount chain, verifies state via `MountManager().Info` and cross-container persistence.
- **Dependencies:** mount manager/snapshot/content/image APIs, external `mkfs.xfs`.
- **Integration role:** Validates dynamic rootfs mount orchestration and mount bookkeeping.
- **Risks:** Host tool/kernel/filesystem prerequisites; privileged mount operations are environment-sensitive.

### `sources/virtualization-containers/containerd/integration/client/restart_monitor_test.go`
- **Purpose:** Verifies restart monitor plugin behavior (`always`, paused task behavior, `on-failure` policy counts/events).
- **Important symbols/config:** `newDaemonWithConfig` launches daemon with custom TOML; plugin `io.containerd.monitor.container.v1.restart` interval; label `restart.CountLabel`.
- **Dependencies:** restart runtime package, event subscriptions/typeurl decoding, daemon lifecycle helpers.
- **Integration role:** End-to-end validation of container auto-restart service plugin.
- **Risks:** Timing-driven assertions around interval/restart windows can be flaky on slow hosts.

### `sources/virtualization-containers/containerd/integration/client/snapshot_test.go`
- **Purpose:** Runs generic snapshotter testsuite against remote snapshot service.
- **Important symbols/config:** `newSnapshotter` returns `client.SnapshotService(defaults.DefaultSnapshotter)` and closer.
- **Dependencies:** `core/snapshots/testsuite`.
- **Integration role:** Confirms remote snapshotter implementation satisfies snapshot API contract.
- **Risks:** Test behavior depends on selected default snapshotter and host support.

