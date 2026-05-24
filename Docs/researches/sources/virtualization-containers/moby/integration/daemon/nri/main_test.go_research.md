# Research: sources/virtualization-containers/moby/integration/daemon/nri/main_test.go

Source group: `group-032716-2193ea4b1759`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/daemon/nri/main_test.go`

- **Purpose:** Test suite bootstrap for NRI daemon integration tests: tracing setup, environment detection, Linux frozen-image preflight, and process exit handling.
- **Important symbols/configuration:**
  - `testEnv *environment.Execution`: shared execution metadata for skip logic in tests.
  - `baseContext context.Context`: shared traced context used by test cases.
  - `TestMain`: initializes tracing via `testutil.ConfigureTracing()`, runs `environment.New`, `EnsureFrozenImagesLinux`, then `m.Run()`, and exits with the test code.
- **Dependencies:** `internal/testutil`, `internal/testutil/environment`, OpenTelemetry (`otel`, `codes`), `os`, `testing`, `context`.
- **Integration role:** Centralizes suite-wide setup so each NRI test can assume a prepared daemon test environment and consistent tracing context.
- **Risks/quirks:**
  - `os.Exit(code)` skips deferred cleanup after this point; cleanup must happen before exit (handled here, but easy to regress).
  - Span name string is `"integration/plugin/volume.TestMain"` (appears copy-pasted, not NRI-specific), which may reduce trace clarity.
  - Panics on environment setup failures; intended for hard-fail behavior but abrupt.
- **Study notes:** This file defines global test invariants; understanding `testEnv` fields is key to interpreting skip conditions in downstream tests.

---

## `sources/virtualization-containers/moby/integration/daemon/nri/nri_test.go`

- **Purpose:** Validates Docker daemon behavior when NRI is enabled, focusing on container creation adjustments, unsupported adjustment rejection, mount injection semantics, and runtime config reload behavior.
- **Important symbols/configuration:**
  - Common skip gates: remote daemon, Windows daemon, rootless mode.
  - Daemon startup flags: `--nri-opts=enable=true,socket-path=...` plus iptables disabled.
  - `startBuiltinPlugin(...)` supplies per-test `ContainerAdjustment`.
  - Core tests:
    - `TestNRIContainerCreateEnvVarMod`: env add/modify via NRI adjustment.
    - `TestNRIContainerCreateUnsupportedAdj`: asserts daemon rejects unsupported fields (`hooks`, `CDI`, `linux.resources.cpu`) with specific errors.
    - `TestNRIContainerCreateAddMount`: bind/volume + ro/rw mount behavior verified by read/write exec checks.
    - `TestNRIReload`: hot reload of daemon NRI config and plugin config; verifies env var appears/updates/disappears across reloads.
- **Dependencies:** containerd NRI API, Docker client/types, Moby integration helpers (`daemon`, `container`, `testutil`), `gotest.tools` (`assert`, `cmp`, `icmd`, `skip`), `os`, `filepath`, `strings`.
- **Integration role:** End-to-end contract tests between Docker daemon NRI plumbing and plugin-driven container mutation paths, including daemon live-reload control plane.
- **Risks/quirks:**
  - Assertion pattern in unsupported-adjustment test checks `err` but still references `res.ID` in error branch; relies on API behavior around partial create failures.
  - External `go build` in `TestNRIReload` adds toolchain/runtime dependency and can increase flakiness/time.
  - Error-string matching is strict and may break on wording changes even if behavior is correct.
  - Parallel tests each start daemons/plugins; resource-heavy and potentially timing-sensitive.
- **Study notes:** This file is the behavioral spec for what NRI adjustments Docker currently accepts vs rejects on create, plus expected reload semantics.

---

## `sources/virtualization-containers/moby/integration/daemon/nri/plugin.go`

- **Purpose:** In-process test plugin implementation (via containerd NRI `stub`) used by integration tests to inject deterministic container adjustments and exercise daemon/plugin lifecycle.
- **Important symbols/configuration:**
  - `builtinPluginConfig`: plugin identity, socket path, and injected `ctrCreateAdj`.
  - `startBuiltinPlugin(...)`: constructs `stub.New(...)`, starts plugin, waits for `Synchronize` signal, returns stop function.
  - `builtinPlugin.synchronized chan struct{}`: handshake to ensure runtime-plugin sync before tests proceed.
  - `CreateContainer(...)`: returns configured `ContainerAdjustment`; main mutation hook used by tests.
  - Lifecycle callbacks (`Configure`, `Synchronize`, `Run/Stop/RemovePodSandbox`, `Post*`, `UpdateContainer`, `StopContainer`, `onClose`) mostly log and no-op.
- **Dependencies:** `github.com/containerd/nri/pkg/stub`, `.../api`, `github.com/containerd/log`, `gotest.tools/assert`, `context`, `errors`, `testing`.
- **Integration role:** Test harness bridge between Docker daemon’s NRI client path and deterministic plugin behavior; enables focused verification without external plugin binaries (except dedicated reload test).
- **Risks/quirks:**
  - `Configure` rejects non-empty config (`"plugin config from yaml is not implemented"`), so this helper cannot model config-driven behavior.
  - `Synchronize` wait in `startBuiltinPlugin` depends on runtime callback; if not reached, test blocks until context cancellation.
  - Most callbacks are stubs; good for focused create-path tests but limited for broader NRI behavior coverage.
- **Study notes:** This is intentionally minimal scaffolding; the key mechanism is `CreateContainer` returning `cfg.ctrCreateAdj`, with synchronization ensuring plugin readiness before container operations.

