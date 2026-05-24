# Research: sources/virtualization-containers/moby/daemon/server/middleware/version_test.go

Source group: `group-032644-52b7f7a14202`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/server/middleware/debug.go`
- **Purpose**: Request-debug middleware for daemon HTTP handlers. Logs method/URL/path vars for all requests, and optionally logs sanitized JSON POST bodies for small payloads.
- **Important symbols/config**:
  - `DebugRequestMiddleware(...)`: wraps handler and emits debug logs before/after execution.
  - `maxBodySize := 4096`: only attempts body inspection for JSON POST bodies up to 4KB.
  - `maskSecretKeys(inp any)`: recursive scrubber for sensitive keys (`data`, `password`, `secret`, `jointoken`, `signingcakey`, `unlockkey`, case-insensitive).
- **Dependencies**:
  - Logging: `github.com/containerd/log`, `github.com/sirupsen/logrus`.
  - API plumbing: `httpstatus.FromError`, `httputils.CheckForJSON`.
  - Body wrapping: `ioutils.NewReadCloserWrapper`.
- **Integration role**:
  - Sits in middleware chain around daemon route handlers (`func(ctx, w, r, vars) error` signature).
  - Preserves request body consumption for downstream handlers by peeking via buffered reader and reassigning `r.Body`.
- **Risks**:
  - Scrub list is static; newly introduced secret-like fields could leak unless added.
  - For non-JSON or large JSON bodies, no body logging occurs (intentional, but may reduce observability).
  - TODO notes logging-path inconsistency with other server error logging (`Server.makeHTTPHandler`).
- **Study notes**:
  - `Peek(maxBodySize)` logic expects `io.EOF` for “entire body fits”; any other result skips form-data logging.
  - Formatter check toggles whether `form-data` is stored as object or JSON string for log output ergonomics.

### `sources/virtualization-containers/moby/daemon/server/middleware/debug_test.go`
- **Purpose**: Unit tests for secret masking behavior.
- **Important symbols/config**:
  - `TestMaskSecretKeys`: table-driven cases for:
    - `Data` masking (secret/config API payload scenario),
    - recursive masking in nested maps,
    - case-insensitive key matching.
- **Dependencies**:
  - `gotest.tools/v3/assert` and `assert/cmp` (`DeepEqual`).
- **Integration role**:
  - Guards logging-safety contract of `debug.go` by enforcing redaction semantics.
- **Risks**:
  - Tests focus on `map[string]any`; array recursion path in `maskSecretKeys` is not explicitly covered.
- **Study notes**:
  - Mutating behavior is in-place; expected maps reflect post-mutation inputs.

### `sources/virtualization-containers/moby/daemon/server/middleware/experimental.go`
- **Purpose**: Adds `Docker-Experimental` response header for every request.
- **Important symbols/config**:
  - `ExperimentalMiddleware{experimental string}` stores `"true"`/`"false"` string.
  - `NewExperimentalMiddleware(experimentalEnabled bool)`.
  - `WrapHandler(...)` sets header then calls next handler.
- **Dependencies**:
  - Standard library only (`context`, `net/http`).
- **Integration role**:
  - Lightweight metadata middleware in API chain; communicates daemon experimental mode to clients.
- **Risks**:
  - Header value is stringly typed (`"true"/"false"`), but consistent with current API expectations.
- **Study notes**:
  - No branching in wrapper beyond fixed header set; negligible runtime overhead.

### `sources/virtualization-containers/moby/daemon/server/middleware/middleware.go`
- **Purpose**: Defines common middleware contract for daemon API filters.
- **Important symbols/config**:
  - `type Middleware interface { WrapHandler(...) ... }`
- **Dependencies**:
  - Standard library only.
- **Integration role**:
  - Unifies middleware composition around shared handler signature (`ctx, w, r, vars -> error`).
- **Risks**:
  - None in implementation; risk is architectural coupling to custom handler signature rather than `http.Handler`.
- **Study notes**:
  - This interface enables struct-based middlewares (`VersionMiddleware`, `ExperimentalMiddleware`) to compose consistently.

### `sources/virtualization-containers/moby/daemon/server/middleware/version.go`
- **Purpose**: Validates requested API version against daemon-supported range and injects version metadata/headers.
- **Important symbols/config**:
  - `VersionMiddleware` fields:
    - `serverVersion`
    - `defaultAPIVersion` (typically latest supported)
    - `minAPIVersion`
  - `NewVersionMiddleware(...)`: validates configured bounds against `config.MinAPIVersion`/`config.MaxAPIVersion`.
  - `versionUnsupportedError`: error type for too-old/too-new clients; includes `InvalidParameter()` marker.
  - `WrapHandler(...)`:
    - sets response headers: `Server`, `Api-Version`, `Ostype`,
    - resolves requested version from `vars["version"]` or default,
    - rejects out-of-range versions,
    - stores resolved API version in context via `httputils.APIVersionKey{}`.
- **Dependencies**:
  - Version compare: `daemon/internal/versions`.
  - Bounds: `daemon/config`.
  - Context key utilities: `daemon/server/httputils`.
  - Runtime OS for headers: `runtime`.
- **Integration role**:
  - Core compatibility gate in request pipeline; downstream handlers rely on version in context and standardized headers.
- **Risks**:
  - Correctness depends on route var extraction (`vars["version"]`); missing/incorrect vars fallback to default.
  - If config bounds are mis-set at creation, constructor blocks startup path (fail-fast).
- **Study notes**:
  - Headers are set **before** version validation, so even error responses include server/version metadata.

### `sources/virtualization-containers/moby/daemon/server/middleware/version_test.go`
- **Purpose**: Verifies constructor validation, runtime version gating, context propagation, and header behavior on errors.
- **Important symbols/config**:
  - `TestNewVersionMiddlewareValidation`: invalid/valid config matrix and exact error messages.
  - `TestVersionMiddlewareVersion`: checks default-version fallback, accepted minimum version, and old/new rejection.
  - `TestVersionMiddlewareWithErrorsReturnsHeaders`: confirms headers still present when validation fails.
- **Dependencies**:
  - `config` constants, `httputils.VersionFromContext`.
  - `net/http/httptest`, `gotest.tools` assertions.
- **Integration role**:
  - Locks down API compatibility guarantees and client-facing error text.
- **Risks**:
  - Some assertions use `assert.Check(t, err)` idiom for nil checks; readable but non-obvious to new contributors.
- **Study notes**:
  - Tests intentionally verify both behavioral contract (accept/reject) and protocol surface (response headers).

