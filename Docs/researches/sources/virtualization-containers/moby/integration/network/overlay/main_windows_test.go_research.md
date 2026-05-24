# Research: sources/virtualization-containers/moby/integration/network/overlay/main_windows_test.go

Source group: `group-032741-30f62aa76b9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/network/overlay/main_test.go`

**Purpose**
- Defines Linux-only integration test bootstrap for overlay network tests.
- Centralizes test environment setup, tracing, image preconditions, and per-test cleanup wiring.

**Important symbols / configuration**
- `TestMain(m *testing.M)`: global lifecycle hook.
- `testEnv *environment.Execution`: shared execution context (capabilities, rootless flags, cleanup helpers).
- `baseContext context.Context`: root span context reused by tests.
- `testutil.ConfigureTracing()` + OpenTelemetry span (`integration/network/overlay/TestMain`).
- `environment.New(ctx)` and `environment.EnsureFrozenImagesLinux(ctx, testEnv)` enforce runtime preconditions.
- `setupTest(t *testing.T)`: creates per-test span, applies `environment.ProtectAll`, and registers `testEnv.Clean` via `t.Cleanup`.

**Dependencies**
- Internal test infra: `internal/testutil`, `internal/testutil/environment`.
- Observability: `go.opentelemetry.io/otel` (`attribute`, `codes`).
- Standard libs: `context`, `os`, `testing`.

**Integration role**
- Provides shared state (`testEnv`, `baseContext`) consumed by overlay test cases.
- Ensures daemon/network tests run with consistent environment and cleanup discipline.
- Converts setup failures into immediate panic/exit with trace error status.

**Risks**
- Uses package-level mutable globals; accidental parallel misuse across files could cause coupling.
- Panic on setup failure is correct for infra fatal errors, but can obscure partial diagnostic state if logs are sparse.
- Cleanup relies on `setupTest` being called by each test.

**Study notes**
- `ProtectAll`/`Clean` pattern is key to isolating integration side effects.
- `EnsureFrozenImagesLinux` suggests tests depend on deterministic base images.

---

## FILE: `sources/virtualization-containers/moby/integration/network/overlay/main_windows_test.go`

**Purpose**
- Windows placeholder for package-level test file separation.

**Important symbols / configuration**
- Only `package overlay`; no `TestMain`, no tests, no build tag.

**Dependencies**
- None imported.

**Integration role**
- Keeps package valid on Windows while Linux-specific logic is guarded elsewhere (`//go:build !windows` in other files).

**Risks**
- No Windows coverage for overlay integration behavior in this directory.
- Easy to assume parity that does not exist.

**Study notes**
- Platform behavior is intentionally split; Windows path likely tested in other suites/packages.

---

## FILE: `sources/virtualization-containers/moby/integration/network/overlay/overlay_test.go`

**Purpose**
- Linux-only overlay integration tests for two behaviors:
1. Custom endpoint interface naming inside containers.
2. Correct `ContainerList` host-port reporting for Swarm tasks on overlay networks (regression for issue `#49719`).

**Important symbols / configuration**
- `TestEndpointWithCustomIfname`:
  - Skips in rootless (`testEnv.IsRootless`).
  - Starts daemon + swarm (`StartAndSwarmInit`).
  - Creates attachable overlay network.
  - Runs container with endpoint `DriverOpts[netlabel.Ifname]="foobar"`.
  - Verifies `ip -o link show foobar` output contains `foobar@if`.
- `TestHostPortMappings`:
  - Skips in rootless.
  - Starts node with busybox (`StartNodeWithBusybox`), initializes swarm explicitly.
  - Creates overlay network; creates service with host publish `80:80/tcp`.
  - Waits for one running task (`poll.WaitOn`, `swarm.RunningTasksCount`).
  - Calls `ContainerList`, formats returned `Ports`, accepts IPv4-only or dual-stack (1–2 entries), asserts exact expected sorted values.

**Dependencies**
- Docker API types/clients: `api/types/network`, `api/types/swarm`, `client`.
- Integration helpers: `integration/internal/{container,network,swarm}`, `internal/testutil/daemon`.
- Network label constant: `daemon/libnetwork/netlabel`.
- Test libs: `gotest.tools/v3/{assert,poll,skip}`.
- Std libs: `fmt`, `net`, `slices`, `strconv`, `strings`, `testing`.

**Integration role**
- Exercises end-to-end daemon + swarm + networking behavior (not unit logic).
- Guards against regressions in API-visible port mapping and endpoint driver option plumbing.

**Risks**
- Timing sensitivity around task scheduling; mitigated with polling but still integration-flaky potential.
- Assumes available ports/network stack state on host; can vary by environment.
- Rootless mode excluded, so coverage gap for that runtime model.

**Study notes**
- Good example of asserting API contract from real runtime state (service task -> `ContainerList.Ports`).
- Dual-stack conditional expectation is explicitly encoded, avoiding false failures on single-stack hosts.

