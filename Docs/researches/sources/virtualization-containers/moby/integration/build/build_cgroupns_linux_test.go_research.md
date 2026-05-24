# Research: sources/virtualization-containers/moby/integration/build/build_cgroupns_linux_test.go

Source group: `group-032707-43cf74bf3ae7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/build/build_cgroupns_linux_test.go`

- **Purpose:** Validates cgroup namespace behavior during `docker build` `RUN` steps, based on daemon default cgroupns mode (`private` vs `host`) on Linux.
- **Important symbols/config:**
  - `getCgroupFromBuildOutput(io.Reader)`: parses JSON build stream and extracts first line starting with `cgroup:`.
  - `testBuildWithCgroupNs(...)`: starts an ephemeral daemon with `WithDefaultCgroupNamespaceMode`, builds a tiny Dockerfile, returns container cgroup namespace link output and daemon cgroup namespace.
  - `TestCgroupNamespacesBuild`: expects container ns differs from daemon when daemon mode is `private`.
  - `TestCgroupNamespacesBuildDaemonHostMode`: expects equality when daemon mode is `host`.
- **Dependencies:** integration daemon harness, `fakecontext`, Docker API client `ImageBuild`, requirement gate `CgroupNamespacesEnabled`, JSON stream messages.
- **Integration role:** Regression/contract coverage for daemon default namespace policy being applied to build-time containers, not just run-time containers.
- **Risks:** Output parsing is string-prefix based (`"cgroup:"`) and depends on stream formatting from build output; if log format changes, test can silently return empty and fail indirectly.
- **Study notes:** Useful reference for how build tests compare daemon-level namespace state vs build container state without direct container inspect APIs.

## `sources/virtualization-containers/moby/integration/build/build_squash_test.go`

- **Purpose:** Verifies `--squash` behavior preserves final filesystem/content semantics while changing layer/history structure.
- **Important symbols/config:**
  - `TestBuildSquashParent`: builds image once (baseline ID), rebuilds with `Squash: true`, validates runtime file content (`/hello`), deletion (`/remove_me` absent), env var (`HELLO=world`), then checks image history/layer counts.
  - Uses daemon-with-experimental fallback when current daemon lacks experimental build support.
- **Dependencies:** `container.Run`, `ContainerLogs`, `stdcopy.StdCopy`, image inspect/history APIs, `poll.WaitOn`.
- **Integration role:** End-to-end assertion that squash is functionally non-breaking and structurally observable (history + rootfs layers).
- **Risks:** Assumes specific layer-count relationship (`len(layers)==2`) which may be storage-driver/build backend sensitive; explicitly skipped for containerd snapshotter.
- **Study notes:** Good specimen of asserting both user-visible correctness and low-level image metadata after a build feature toggle.

## `sources/virtualization-containers/moby/integration/build/build_test.go`

- **Purpose:** Core regression suite for build behavior across caching, multi-stage semantics, metadata propagation, eventing, invalid inputs, and platform/backend edge cases.
- **Important symbols/config:**
  - `TestBuildWithRemoveAndForceRemove`: matrix test for `Remove`/`ForceRemove` and failed/successful Dockerfile steps; counts leftover intermediate containers.
  - `buildContainerIdsFilter`: extracts intermediate container IDs from build log lines containing `" ---> Running in "`.
  - Multi-stage regressions: `TestBuildMultiStageCopy`, `TestBuildMultiStageParentConfig`, `TestBuildMultiStageOnBuild`, `TestBuildMultiStageLayerLeak`.
  - Metadata/config regressions: `TestBuildLabelWithTargets`, `TestBuildPreserveOwnership`, `TestBuildWorkdirNoCacheMiss`.
  - Input/error handling: `TestBuildWithEmptyDockerfile`, `TestBuildPlatformInvalid`, `TestBuildUncleanTarFilenames`.
  - Observability/lifecycle: `TestBuildEmitsImageCreateEvent`, `TestBuildHistoryDoesNotPreventRemoval`.
  - Helpers: `readBuildImageIDs`, `writeTarRecord`, `getImageIDsFromBuild`.
- **Dependencies:** Docker API build/inspect/history/events/remove/list, tar stream crafting, `fakecontext`, `jsonstream`, OCI platform structs, containerd errdefs.
- **Integration role:** Acts as high-value compatibility net for builder v1/BuildKit and OS/backend permutations; many tests map to explicit historical issues.
- **Risks:** Several assertions rely on build log text parsing (`Using cache`, `Successfully built`, intermediate ID marker); backend output changes can destabilize tests. Some tests are skipped/flaky (`HugeFile`, WCOW sandbox), leaving known coverage gaps.
- **Study notes:** This file is the primary map of historical build regressions; issue numbers in comments are key breadcrumbs for intent behind each test.

## `sources/virtualization-containers/moby/integration/build/build_traces_test.go`

- **Purpose:** Confirms BuildKit trace context eventually appears in build history records.
- **Important symbols/config:**
  - `TestBuildkitHistoryTracePropagation`: starts BuildKit client against daemon host, solves minimal LLB, subscribes to active build history, then polls by ref until `Record.Trace != nil`.
  - `testWriter`: pipes progress UI output into test logs.
- **Dependencies:** BuildKit control API/history stream, LLB client, progress UI, `errgroup`, OpenTelemetry SDK trace, poll utilities.
- **Integration role:** Verifies observability pipeline linkage between build execution and persisted history trace metadata.
- **Risks:** Async propagation plus timeout (`30s`) may be timing-sensitive in slow CI; polling stream setup/teardown is non-trivial and could be flaky under transport hiccups.
- **Study notes:** Good example of testing eventual consistency in telemetry features instead of immediate synchronous guarantees.

## `sources/virtualization-containers/moby/integration/build/build_userns_linux_test.go`

- **Purpose:** Validates build behavior under Linux user namespace remapping, including capability xattr serialization correctness and general BuildKit operability.
- **Important symbols/config:**
  - `TestBuildUserNamespaceValidateCapabilitiesAreV2`: builds image in userns-remapped daemon, saves tar, loads into non-remapped daemon, checks `getcap -n /bin/sleep` output to ensure capability survives in expected form.
  - `TestBuildUserNamespaceRemap`: smoke test that BuildKit build succeeds under `WithUserNsRemap("default")`.
- **Dependencies:** dual daemon lifecycle management, frozen base image loading, image save/load APIs, container run/logs, `jsonmessage.DisplayStream`.
- **Integration role:** Cross-daemon interoperability/regression coverage for a subtle security/metadata boundary (capabilities format across userns modes).
- **Risks:** Heavyweight flow (apt install, image export/import, multiple daemons) increases runtime and flake surface; strict stdout string compare can fail on minor tooling output changes.
- **Study notes:** Demonstrates a strong pattern for validating on-disk image artifact compatibility by round-tripping through tar transport.

## `sources/virtualization-containers/moby/integration/build/main_test.go`

- **Purpose:** Test harness bootstrap for the `integration/build` package: tracing, environment initialization, frozen image preconditions, and per-test cleanup scaffolding.
- **Important symbols/config:**
  - Globals: `testEnv`, `baseContext`.
  - `TestMain`: configures tracing, creates `environment.Execution`, ensures frozen Linux images, prints environment, runs tests, reports non-zero result to trace span, shuts down tracing.
  - `setupTest`: starts per-test span, applies `environment.ProtectAll`, registers cleanup via `testEnv.Clean`.
- **Dependencies:** internal `testutil` tracing and `environment` lifecycle APIs, OpenTelemetry.
- **Integration role:** Centralizes consistent environment protection/cleanup and shared context for all build integration tests.
- **Risks:** `panic` on environment setup failures aborts entire suite; global state (`testEnv`, `baseContext`) means harness correctness is critical for all tests.
- **Study notes:** This file defines the test contract: every integration test should call `setupTest(t)` unless it intentionally manages custom daemons/context itself.

