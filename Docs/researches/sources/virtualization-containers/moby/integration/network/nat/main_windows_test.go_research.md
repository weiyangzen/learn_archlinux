# Research: sources/virtualization-containers/moby/integration/network/nat/main_windows_test.go

Source group: `group-032740-4d49b89c7d21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/network/nat/main_windows_test.go`

**Purpose**
- Defines suite-level test bootstrap for Windows NAT integration tests.
- Initializes tracing, shared execution environment, and cleanup lifecycle for all tests in package `nat`.

**Important symbols / configuration**
- `testEnv *environment.Execution`: shared environment handle for tests.
- `baseContext context.Context`: root context created in `TestMain`, reused by per-test spans.
- `TestMain(m *testing.M)`:
  - `testutil.ConfigureTracing()` for tracing setup/shutdown.
  - Starts OTel span `"integration/network/nat.TestMain"`.
  - `environment.New(ctx)` to construct execution environment.
  - `environment.EnsureFrozenImagesLinux(ctx, testEnv)` precondition check/setup.
  - `testEnv.Print()`, then `m.Run()`, sets span error status if non-zero exit.
  - Ensures `span.End()`, tracing shutdown, `os.Exit(code)`.
- `setupTest(t *testing.T)`:
  - Creates per-test span via `testutil.StartSpan(baseContext, t)`.
  - `environment.ProtectAll(ctx, t, testEnv)` safety guards.
  - Registers cleanup: `testEnv.Clean(ctx, t)`.

**Dependencies**
- Internal Moby test infra:
  - `internal/testutil`
  - `internal/testutil/environment`
- Observability:
  - `go.opentelemetry.io/otel`
  - `go.opentelemetry.io/otel/codes`
- Standard library: `context`, `os`, `testing`.

**Integration role**
- Serves as foundational harness for all tests in `integration/network/nat` on Windows.
- Centralizes environment creation, resource protection, and telemetry so individual test files can stay minimal.

**Risks / caveats**
- Hard `panic` on environment setup failures prevents test execution and may reduce graceful diagnostics.
- Use of `EnsureFrozenImagesLinux` inside a Windows-focused test package may be surprising; correctness depends on cross-platform behavior of that helper.
- Global state (`testEnv`, `baseContext`) assumes package-level serial bootstrap semantics and correct `TestMain` execution.

**Study notes**
- Verify intended behavior of `EnsureFrozenImagesLinux` in Windows CI context.
- Trace `environment.ProtectAll` and `testEnv.Clean` to understand resource isolation guarantees and cleanup scope.

---

## FILE: `sources/virtualization-containers/moby/integration/network/nat/nat_windows_test.go`

**Purpose**
- Validates Windows NAT network behavior: IPv4 disablement is rejected.

**Important symbols / configuration**
- `TestWindowsNoDisableIPv4(t *testing.T)`:
  - Uses `setupTest(t)` and `testEnv.APIClient()`.
  - Calls `network.Create` with:
    - network name: `"ipv6only"`
    - `network.WithDriver("nat")`
    - `network.WithIPv4(false)`
  - Asserts error contains `"IPv4 cannot be disabled on Windows"`.

**Dependencies**
- `integration/internal/network` helper for API-level network creation.
- `gotest.tools/v3/assert` + `cmp` for assertion semantics.

**Integration role**
- Behavioral contract test for daemon/network API validation in Windows NAT driver path.
- Ensures platform-specific restriction is enforced and message remains consistent enough for substring matching.

**Risks / caveats**
- Assertion depends on error message text; wording changes can cause brittle failures.
- Test checks only negative path (reject disable IPv4), not adjacent behaviors (successful NAT creation with default IPv4, IPv6 interactions, or alternate drivers).

**Study notes**
- Locate where `"IPv4 cannot be disabled on Windows"` is produced to map this test to daemon validation layer.
- Consider companion tests for positive-path NAT creation and broader Windows network option matrix.

