# Research: sources/virtualization-containers/moby/internal/testutil/registry/registry_mock.go

Source group: `group-032776-1208961daf7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/internal/testutil/registry/ops.go`
**Purpose**
- Provides option helpers (`func(*Config)`) to configure test registry instances without exposing `Config` fields directly.

**Important symbols / configuration**
- `Htpasswd(c *Config)`: enables basic auth mode (`c.auth = "htpasswd"`).
- `Token(tokenURL string)`: enables token auth and sets `c.tokenURL`.
- `URL(registryURL string)`: overrides default listen address.
- `WithStdout(w io.Writer)`, `WithStderr(w io.Writer)`: wire registry process output streams for debugging.

**Dependencies**
- Standard library only: `io`.

**Integration role**
- Used by `NewV2(...ops)` in `registry.go` as functional options to shape runtime config before process startup.

**Risks**
- `auth` mode is stringly typed (`"htpasswd"`, `"token"`), so typos in future additions would silently fail unless handled in switch logic.
- Comment typo in `WithStderr` (“sets the stdout...”) can mislead readers.

**Study notes**
- This file is the configuration API surface for tests; behavior is implemented in `registry.go`.

---

### `sources/virtualization-containers/moby/internal/testutil/registry/registry.go`
**Purpose**
- Starts/stops a real Docker Registry v2 process for integration tests, waits for readiness, and provides helpers to inspect/mutate on-disk blob data.

**Important symbols / configuration**
- Constants: `V2binary = "registry"`, `DefaultURL = "127.0.0.1:5000"`.
- Types:
- `V2`: runtime handle (process, temp dir, auth creds, URL).
- `Config`: startup config (auth mode, token URL, URL, stdio writers).
- `NewV2(t, ops...)`:
- Applies options, creates temp dir/config YAML, supports `htpasswd` and `token` auth blocks, starts `registry serve`.
- For `htpasswd`, embeds fixed test credentials (`testuser` / `testpassword`).
- Readiness/health:
- `WaitReady`: retries `Ping` up to ~5s.
- `Ping`: GET `http://<registryURL>/v2/`, accepts `200` or `401` when auth is enabled.
- Lifecycle/data helpers:
- `Close`, `ReadBlobContents`, `WriteBlobContents`, `TempMoveBlobData`, `Path`, credential getters.

**Dependencies**
- Stdlib: process/file/http/time/path handling.
- External:
- `github.com/opencontainers/go-digest` for digest parsing.
- `gotest.tools/v3/assert` for test assertions.

**Integration role**
- Core test harness component for registry-dependent Moby tests, including negative/security-style tests that tamper with blob files directly.

**Risks**
- Requires `registry` binary on `PATH`; tests are environment-sensitive.
- `Close()` unconditionally kills process; no graceful shutdown path.
- Blob path logic assumes registry filesystem layout; upstream layout changes could break helpers.
- Some cleanup paths are manual with `FIXME` comments; failure branches may be less robust.
- `Ping` uses `http.Get` without explicit timeout (can hang under certain network/process states).

**Study notes**
- Useful for tests validating content-addressability/integrity behaviors by modifying stored blobs.
- Auth mode drives expected ping status semantics (`401` treated as healthy when auth enabled).

---

### `sources/virtualization-containers/moby/internal/testutil/registry/registry_mock.go`
**Purpose**
- Provides lightweight HTTP mock registry server for tests that need controllable request/response behavior without spawning a real registry binary.

**Important symbols / configuration**
- `Mock` struct: `httptest.Server`, stripped `hostport`, handler map, mutex.
- `RegisterHandler(path string, h handlerFunc)`: installs regex-based route handlers.
- `NewMock(t)`: starts server; for each request, iterates handlers, regex-matches URL, invokes first match, fails test if none.
- `URL()`: returns `host:port` (without scheme).
- `Close()`: stops test server.

**Dependencies**
- Stdlib: `net/http`, `net/http/httptest`, `regexp`, `strings`, `sync`, `testing`.

**Integration role**
- Alternate test double to simulate registry endpoints/responses deterministically, especially for protocol edge cases or failure injection.

**Risks**
- Request dispatch iterates map entries, so match precedence is non-deterministic if regexes overlap.
- Handler lookup in request path is unsynchronized while registration uses mutex; concurrent registration + requests could race.
- Matching uses full `r.URL.String()`, so regex authors must account for query/path formatting.

**Study notes**
- Best suited when tests need custom endpoint semantics; use real `V2` harness when storage/auth/process behavior is under test.

