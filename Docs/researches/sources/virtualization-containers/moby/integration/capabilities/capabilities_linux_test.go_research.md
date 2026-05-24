# Research: sources/virtualization-containers/moby/integration/capabilities/capabilities_linux_test.go

Source group: `group-032709-8397a3609c94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/capabilities/capabilities_linux_test.go`

### Purpose
Validates Linux container behavior for `no-new-privileges=true` when executing a file with Linux file capabilities (`setcap`). It checks whether requested/dropped container capabilities affect ability to read a root-only file via `/bin/cat` carrying `CAP_DAC_OVERRIDE`.

### Important symbols / configuration
- `TestNoNewPrivileges(t *testing.T)`: main integration test.
- Inline Dockerfile (`withFileCapability`):
  - Base: `debian:trixie-slim`
  - Installs `libcap2-bin`
  - Applies `setcap CAP_DAC_OVERRIDE=+eip /bin/cat`
  - Creates `/txt` with mode `700`, owner `root`
  - Adds non-root user `test` (`uid 1500`)
- Image tag: `captest`
- Security option under test: `container.WithSecurityOpt("no-new-privileges=true")`
- Test matrix:
  - `container.WithCapability("CAP_DAC_OVERRIDE")` -> expect stdout `hello`
  - `container.WithDropCapability("CAP_DAC_OVERRIDE")` -> expect stderr `exec /bin/cat: operation not permitted`

### Dependencies
- Docker API client/build/log flow:
  - `apiClient.ImageBuild(...)`
  - `apiClient.ContainerLogs(...)`
- Integration helpers:
  - `container.Run`, `container.IsInState`, option helpers (`WithUser`, `WithCmd`, etc.)
  - `testutil.StartSpan`, `fakecontext.New`
- Output parsing:
  - `stdcopy.StdCopy` to split stdout/stderr from multiplexed logs
- Assertions/polling:
  - `gotest.tools/assert`, `gotest.tools/poll`

### Integration role
Acts as a targeted regression/invariant test in Moby’s capabilities integration suite, exercising runtime security semantics at container start/exec boundaries with real image build + container execution.

### Risks / edge considerations
- Relies on exact stderr text (`operation not permitted`), which can be brittle across runtime/kernel/error-path changes.
- Uses distro package install in test image build; external package behavior/versioning can affect stability.
- Asynchronous state wait uses `StateExited` polling; log timing/order issues could still create flakiness in slow CI environments.
- Assumes Linux capability behavior and `setcap` support in the test host/runtime.

### Study notes
- Good example of combining file capabilities and container capability flags under NNP to prove privilege-escalation constraints.
- Demonstrates canonical pattern in this suite: build ephemeral image -> run with matrixed options -> wait for exit -> assert demuxed logs.

---

## FILE: `sources/virtualization-containers/moby/integration/capabilities/main_linux_test.go`

### Purpose
Provides suite-level setup/teardown for `integration/capabilities` Linux tests, including tracing, environment initialization, frozen image checks, and per-test cleanup wiring.

### Important symbols / configuration
- Globals:
  - `testEnv *environment.Execution`
  - `baseContext context.Context`
- `TestMain(m *testing.M)`:
  - `testutil.ConfigureTracing()` and OTel span setup
  - `environment.New(ctx)` to initialize execution environment
  - `environment.EnsureFrozenImagesLinux(ctx, testEnv)` precondition
  - `testEnv.Print()` diagnostic output
  - Runs test suite via `m.Run()`
  - Marks span status on errors/non-zero exit, shuts down tracing, `os.Exit(code)`
- `setupTest(t *testing.T) context.Context`:
  - Starts per-test span from `baseContext`
  - `environment.ProtectAll(ctx, t, testEnv)` safety guards
  - Registers cleanup: `testEnv.Clean(ctx, t)`

### Dependencies
- Internal test infra:
  - `internal/testutil`
  - `internal/testutil/environment`
- Observability:
  - OpenTelemetry (`otel`, `codes`)
- Standard test harness: `testing`, `context`, `os`

### Integration role
Central lifecycle scaffold for all tests in this package; ensures consistent environment guarantees and cleanup behavior, reducing cross-test interference in integration runs.

### Risks / edge considerations
- Initialization failures panic early (intentional fail-fast) and abort suite.
- Global mutable state (`testEnv`, `baseContext`) depends on strict `TestMain` ordering; unsuitable for ad hoc direct calls outside normal `go test` flow.
- Cleanup quality depends on `testEnv.Clean` correctness; leaks here can cascade into later tests.

### Study notes
- This is the package’s contract point for environment hygiene.
- `setupTest` is the required entry for individual tests to inherit protections and cleanup.

