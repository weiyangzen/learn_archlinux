# Research: sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/cert_error_go120.go

Source group: `group-037318-de7669773c45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/.gitignore`
- **Purpose:** Excludes local IDE/editor artifacts and Go test binaries from VCS in the upstream library.
- **Important config:** Ignores `.idea/`, `*.iml`, `*.test`, `.vscode/`.
- **Dependencies:** None (repo hygiene only).
- **Integration role:** No runtime effect in vendored use; relevant only if maintaining/updating vendored source.
- **Risks:** Minimal; may not cover all local tooling artifacts.
- **Study notes:** Confirms this subtree is copied from a normal upstream development repo.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/.go-version`
- **Purpose:** Pins preferred Go toolchain version for upstream dev environments.
- **Important config:** `1.23`.
- **Dependencies:** Tooling that reads `.go-version` (e.g., asdf, goenv).
- **Integration role:** Informational for vendored consumers; build system may ignore it.
- **Risks:** Potential mismatch with host project’s Go version expectations.
- **Study notes:** Useful clue when reproducing upstream behavior or tests.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/.golangci.yml`
- **Purpose:** Lint configuration for upstream quality checks.
- **Important config:** `disable-all: true`; enables `errcheck`, `staticcheck`, `gosimple`, `govet`.
- **Dependencies:** `golangci-lint`.
- **Integration role:** Not used at runtime; relevant if rerunning upstream lint standards locally.
- **Risks:** Narrow linter set may miss issues other linters would catch.
- **Study notes:** Emphasis is correctness/static analysis over style-heavy linting.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/CHANGELOG.md`
- **Purpose:** Version history and behavior changes.
- **Important symbols/config:** Recent entries 0.7.3–0.7.7; highlights `RetryPrepare`, `Retry-After` HTTP-date support, cert-check fix, body preservation fixes, URL credential redaction fix.
- **Dependencies:** None directly.
- **Integration role:** Critical for understanding retry semantics/security changes in vendored snapshot.
- **Risks:** If vendor version predates fixes, behavior/security regressions can persist.
- **Study notes:** Cross-check vendored commit/version against these entries when debugging retry or logging issues.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/CODEOWNERS`
- **Purpose:** Defines review ownership upstream.
- **Important config:** Default owners `@hashicorp/team-ip-compliance` and `@hashicorp/go-retryablehttp-maintainers`.
- **Dependencies:** GitHub CODEOWNERS feature.
- **Integration role:** No effect in vendored runtime; governance metadata.
- **Risks:** None for execution.
- **Study notes:** Indicates maintenance and compliance ownership upstream.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/LICENSE`
- **Purpose:** Legal terms for library usage/distribution.
- **Important config:** Mozilla Public License 2.0.
- **Dependencies:** Legal/compliance process.
- **Integration role:** Governs redistribution/modification of vendored code.
- **Risks:** Compliance obligations (notices, source availability for covered modifications) if redistributed.
- **Study notes:** MPL-2.0 is file-level copyleft; keep notices intact and track local modifications.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/Makefile`
- **Purpose:** Upstream test/lint convenience targets.
- **Important config:** `test` runs `go vet` + `go test -v -race -coverprofile`; `updatedeps` runs broad `go get -u`.
- **Dependencies:** Go toolchain with race detector support.
- **Integration role:** Helpful for validating vendored code in isolation.
- **Risks:** `updatedeps` is aggressive and unsuitable for deterministic vendor builds without pinning.
- **Study notes:** `default: test` signals upstream expectation that vet+race are baseline checks.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/README.md`
- **Purpose:** User-facing behavior and API overview.
- **Important symbols/config:** Retry on transport errors and most 5xx, rewindable request-body strategies, `StandardClient()` adapter.
- **Dependencies:** `net/http`; package docs at `pkg.go.dev`.
- **Integration role:** Explains why this vendor dependency can replace stdlib client with minimal call-site changes.
- **Risks:** Body rewind caveats and status handling responsibility remain with caller.
- **Study notes:** Version compatibility notes in README may lag current Go support; verify against actual code/build tags.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/cert_error_go119.go`
- **Purpose:** Go-version-specific TLS cert error classification for `< go1.20`.
- **Important symbols/config:** Build tag `!go1.20`; `isCertError(err)` checks `x509.UnknownAuthorityError`.
- **Dependencies:** `crypto/x509`.
- **Integration role:** Feeds retry policy to avoid retrying on non-recoverable cert trust failures.
- **Risks:** Type matching is narrow; other cert failures may rely on regex/path in main policy.
- **Study notes:** Part of compatibility split; only one cert file compiles depending on Go version.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/cert_error_go120.go`
- **Purpose:** Go-version-specific TLS cert error classification for `go1.20+`.
- **Important symbols/config:** Build tag `go1.20`; `isCertError(err)` checks `*tls.CertificateVerificationError`.
- **Dependencies:** `crypto/tls`.
- **Integration role:** Same policy role as go119 variant, aligned to Go 1.20 error types.
- **Risks:** Go runtime changes to TLS error wrapping/types could affect non-retry detection.
- **Study notes:** Added to fix cert-check behavior break in newer Go (matches changelog note).

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/client.go`
- **Purpose:** Core retryable HTTP client implementation and API surface.
- **Important symbols/config:**  
  - Request/body handling: `Request`, `ReaderFunc`, `SetBody`, `getBodyReaderAndContentLength`, `FromRequest`, `NewRequest*`.  
  - Retry policy: `CheckRetry`, `DefaultRetryPolicy`, `ErrorPropagatedRetryPolicy`, `baseRetryPolicy`.  
  - Backoff: `DefaultBackoff`, `LinearJitterBackoff`, `RateLimitLinearJitterBackoff`, `parseRetryAfterHeader`.  
  - Client lifecycle/hooks: `Client`, `NewClient`, `Do`, `RequestLogHook`, `ResponseLogHook`, `PrepareRetry`, `ErrorHandler`, `PassthroughErrorHandler`.  
  - Safety/observability: `redactURL`, `drainBody`, logger interfaces.
- **Dependencies:** Stdlib (`net/http`, `context`, `url`, `time`, etc.) plus `github.com/hashicorp/go-cleanhttp`.
- **Integration role:** Main engine used directly or via `StandardClient()`/`RoundTripper` to add retries to HTTP flows in consuming projects.
- **Risks:**  
  - Retrying non-idempotent operations can duplicate side effects if caller policy/body semantics are wrong.  
  - `io.ReadSeeker` path notes potential data races with some implementations.  
  - Response body ownership is explicit; misuse can leak resources.  
  - Regex/type-based error classification can miss edge cases across Go/network stack changes.
- **Study notes:** `Do` has a clear retry loop with body rewind, hook invocation, retry decision, backoff wait, shallow request copy before retry, and final error shaping; this is the key path to trace in incidents.

### `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-retryablehttp/roundtripper.go`
- **Purpose:** Adapter implementing `http.RoundTripper` backed by retryable `Client`.
- **Important symbols/config:** `RoundTripper` struct, lazy `init()` with `sync.Once`, `RoundTrip()` conversion via `FromRequest`, URL error unwrapping.
- **Dependencies:** Stdlib `net/http`, `net/url`, `errors`, `sync`; internal `Client`.
- **Integration role:** Enables drop-in use inside stdlib `http.Client{Transport: ...}` pipelines.
- **Risks:** Notes explicitly that retry behavior may diverge from strict RoundTripper expectations; can alter semantics in middleware stacks.
- **Study notes:** Error unwrapping avoids nested `url.Error` wrapping when surfacing errors through stdlib call chains.

