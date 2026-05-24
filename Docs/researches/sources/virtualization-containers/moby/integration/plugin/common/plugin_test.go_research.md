# Research: sources/virtualization-containers/moby/integration/plugin/common/plugin_test.go

Source group: `group-032747-3d04a94d24e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/plugin/common/main_test.go`

**Purpose**
- Defines shared integration-test bootstrap for the `common` plugin test package.
- Initializes tracing, test environment discovery, and per-test cleanup plumbing.

**Important symbols / configuration**
- `testEnv *environment.Execution`: shared execution context (daemon capabilities, API client, platform flags).
- `baseContext context.Context`: root context created in `TestMain`, reused by tests/spans.
- `TestMain(m *testing.M)`:
  - Calls `testutil.ConfigureTracing()`.
  - Starts OTel span `integration/plugin/common.TestMain`.
  - Builds `testEnv` via `environment.New(ctx)`.
  - Prints environment (`testEnv.Print()`), runs tests, reports non-zero exit in span attributes/status, shuts down tracing, exits with `os.Exit(ec)`.
- `setupTest(t *testing.T) context.Context`:
  - Creates test span from `baseContext`.
  - Calls `environment.ProtectAll(ctx, t, testEnv)` (guardrails for shared env state).
  - Registers cleanup `testEnv.Clean(ctx, t)`.

**Dependencies**
- Internal test infra: `internal/testutil`, `internal/testutil/environment`.
- Observability: `go.opentelemetry.io/otel` + `attribute`, `codes`.

**Integration role**
- Central lifecycle harness used by plugin integration tests in this package.
- Ensures consistent span structure and environment protection/cleanup across subtests.

**Risks**
- Heavy reliance on global mutable state (`testEnv`, `baseContext`); misuse outside `TestMain` flow can panic or leak state.
- `panic(err)` in `TestMain` hard-fails all tests if environment init fails (intentional but broad impact).

**Study notes**
- This file is foundational: read first to understand skip conditions and shared helpers used in `plugin_test.go`.
- Trace instrumentation is first-class; failures are expected to surface in telemetry as well as test output.

---

## `sources/virtualization-containers/moby/integration/plugin/common/plugin_test.go`

**Purpose**
- End-to-end integration coverage for Docker plugin API behavior:
  - request validation,
  - install flows (auth/digest/insecure),
  - runtime interaction after daemon restart,
  - backward compatibility of pushed plugin manifest media types.

**Important symbols / configuration**
- `TestPluginInvalidJSON`:
  - Validates POST endpoints (`/plugins/...`) reject wrong content-type, malformed JSON, trailing content.
  - Asserts empty body never causes `5xx`.
- `TestPluginInstall` subtests:
  - `no auth`: install plugin from local v2 registry without creds.
  - `with digest`: push, extract manifest digest from JSON stream aux payload, reinstall pinned by digest.
  - `with htpasswd`: registry auth via base64-url-encoded `registrytypes.AuthConfig`.
  - `with insecure`: starts dedicated daemon with `--insecure-registry=<ip:5000>`, installs from insecure registry.
- `TestPluginsWithRuntimes`:
  - Creates temp runtime wrapper script (`myrt`) that touches marker files then execs `runc`.
  - Writes daemon runtime config JSON with runtimes:
    - `"myrt"` path only,
    - `"myrtArgs"` path + arg `someArg`.
  - Restarts daemon with `--default-runtime` and validates expected marker file.
- `TestPluginBackCompatMediaTypes`:
  - Pushes plugin, resolves/fetches manifest via containerd resolver using explicit `Accept: application/vnd.docker.distribution.manifest.v2+json`.
  - Asserts manifest/layer media types remain Docker schema2-compatible.

**Dependencies**
- Docker/Moby test stack:
  - `internal/testutil`, `daemon`, `fixtures/plugin`, `registry`, `request`.
- API/client/types:
  - `github.com/moby/moby/client`, `api/types/system`, `api/types/registry`, `jsonmessage/jsonstream`.
- Container distribution/OCI:
  - containerd image/remotes resolver, OCI manifest spec.
- Assertion/skip utilities:
  - `gotest.tools/v3/assert`, `cmp`, `skip`.

**Integration role**
- Validates plugin behavior across HTTP API, daemon runtime config, registry auth, and content-distribution compatibility.
- Bridges multiple subsystems: daemon lifecycle, registry fixture, plugin fixture, client API, and OCI/containerd resolution.

**Risks**
- Environment sensitivity:
  - Many tests skip for remote daemon, rootless, Windows.
  - Insecure registry test depends on finding a non-loopback IPv4 interface; can be flaky in constrained CI/network namespaces.
- Potential brittleness in error-message assertions (exact substrings for JSON/content-type errors).
- `TestPluginsWithRuntimes` relies on daemon restart behavior and executable script permissions; platform/filesystem differences may affect reliability.

**Study notes**
- Read alongside helper fixtures (`internal/testutil/fixtures/plugin`, `registry`, `daemon`) to understand artifact creation and daemon orchestration.
- The digest-install path demonstrates legacy trust/aux stream coupling; comments indicate deprecated trust-related payload usage.
- Back-compat media type test is important for older registries and resolver header quirks; custom `Accept` header is deliberate.

