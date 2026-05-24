# Research: sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/proxy_headers.go

Source group: `group-035280-ff58c587f95b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/.editorconfig`
- **Purpose:** Repository-wide formatting policy for contributors/tools.
- **Important config:** Default 2-space indent; tabs for Go/Make/module files; Markdown uses 4 spaces and preserves trailing whitespace; UTF-8; final newline required.
- **Dependencies:** EditorConfig-compatible editors/linters.
- **Integration role:** Keeps vendored upstream style consistent, reducing noisy diffs.
- **Risks:** Mixed tab/space rules can cause accidental formatting churn if editor ignores sections.
- **Study notes:** Check Go files with tab indentation expectations before mass formatting.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/.gitignore`
- **Purpose:** Ignore coverage artifact from tests.
- **Important config:** `coverage.coverprofile`.
- **Dependencies:** `go test -coverprofile`.
- **Integration role:** Prevents transient test output from entering VCS.
- **Risks:** None significant.
- **Study notes:** Coverage file name matches `Makefile` test target.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/LICENSE`
- **Purpose:** BSD-style license terms for `gorilla/handlers`.
- **Important symbols/config:** Redistribution allowed with attribution and disclaimer requirements.
- **Dependencies:** Legal/compliance workflows.
- **Integration role:** Governs reuse inside Podman vendor tree.
- **Risks:** Compliance risk if notices are removed in redistribution.
- **Study notes:** Standard permissive license; low operational impact, high legal relevance.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/Makefile`
- **Purpose:** Upstream quality/verification automation.
- **Important symbols/config:** Targets `verify`, `lint`, `sec`, `govulncheck`, `test`; auto-installs missing tools via `go install ...@latest`.
- **Dependencies:** `golangci-lint`, `gosec`, `govulncheck`, Go toolchain.
- **Integration role:** Defines expected CI/local verification for this library.
- **Risks:** `@latest` may make results non-reproducible over time; security tools can add flaky/noisy findings across versions.
- **Study notes:** `test` uses `-race` + atomic coverage profile `coverage.coverprofile`.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/README.md`
- **Purpose:** High-level package overview and usage examples.
- **Important symbols/config:** Documents middleware: logging, compression, CORS-related helpers, proxy headers, canonical host, recovery.
- **Dependencies:** `net/http` ecosystem; docs links to godoc and Gorilla site.
- **Integration role:** Entry point for intended behavior and API surface.
- **Risks:** README can lag code details.
- **Study notes:** Confirms middleware-chain style (`func(http.Handler) http.Handler`) used across files.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/canonical.go`
- **Purpose:** Middleware to redirect requests to a canonical domain.
- **Important symbols/config:** `CanonicalHost(domain, code)`, `canonical.ServeHTTP`, helper `cleanHost`.
- **Dependencies:** `net/http`, `net/url`, `strings`.
- **Integration role:** Normalizes host routing / SEO-style domain enforcement in handler chain.
- **Risks:** If domain parse fails or missing scheme/host, silently passes through; redirects compare sanitized `r.Host` to destination host only.
- **Study notes:** Preserves path and query; does not preserve fragment (server never receives it).

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/compress.go`
- **Purpose:** Response compression middleware (gzip/deflate) based on `Accept-Encoding`.
- **Important symbols/config:** `CompressHandler`, `CompressHandlerLevel`, `compressResponseWriter`, `acceptEncoding` constant, `Vary: Accept-Encoding`.
- **Dependencies:** `compress/gzip`, `compress/flate`, `github.com/felixge/httpsnoop`, `net/http`.
- **Integration role:** Wraps `ResponseWriter` hooks (`Write`, `WriteHeader`, `Flush`, `ReadFrom`) to transparently compress downstream output.
- **Risks:** Compression + TLS side-channel caveat noted in comments; simplistic encoding negotiation (first supported token, no q-values); skips upgrade requests.
- **Study notes:** Removes `Content-Length` and sets `Content-Encoding`; sanitizes request header by deleting `Accept-Encoding` before passing down.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/cors.go`
- **Purpose:** Configurable CORS middleware with functional options.
- **Important symbols/config:** `CORSOption`, `cors` struct, `CORS(...)`, options (`AllowedHeaders`, `AllowedMethods`, `AllowedOrigins`, `AllowedOriginValidator`, `OptionStatusCode`, `ExposedHeaders`, `MaxAge`, `IgnoreOptions`, `AllowCredentials`), constants for CORS headers.
- **Dependencies:** `net/http`, `strconv`, `strings`.
- **Integration role:** Handles preflight and actual cross-origin responses before delegating to next handler.
- **Risks:** `parseCORSOptions` ignores option errors (`_ = option(ch)`), so invalid option logic cannot surface; wildcard/credentials combinations rely on caller correctness; origin matching is exact string (no pattern support).
- **Study notes:** Default allows any origin when no origin list/validator set; sets `Vary: Origin` only when multiple allowed origins configured.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/doc.go`
- **Purpose:** Package-level Go doc summary.
- **Important symbols/config:** `package handlers` documentation block.
- **Dependencies:** Go doc tooling.
- **Integration role:** Canonical concise description for generated documentation.
- **Risks:** None significant.
- **Study notes:** Useful for quick orientation but not behavior details.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/handlers.go`
- **Purpose:** Core generic middleware/utilities (method dispatch, content-type checks, method override, response logging helper type).
- **Important symbols/config:** `MethodHandler`, `responseLogger`, `ContentTypeHandler`, `HTTPMethodOverrideHandler`, constants `HTTPMethodOverrideHeader` / `HTTPMethodOverrideFormKey`.
- **Dependencies:** `net/http`, `sort`, `strings`, `fmt`, `net`, `bufio`.
- **Integration role:** Foundational helpers used directly and by other middleware (e.g., logging uses `responseLogger` shape).
- **Risks:** `HTTPMethodOverrideHandler` only applies on POST (intentional); `responseLogger.Hijack` assumes wrapped writer supports `http.Hijacker` (type assertion via interface method call path).
- **Study notes:** `ContentTypeHandler` only validates PUT/POST/PATCH and strips parameters when comparing media type.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/logging.go`
- **Purpose:** Apache-style request logging middleware (common/combined/custom formats).
- **Important symbols/config:** `LogFormatterParams`, `LogFormatter`, `loggingHandler`, `makeLogger`, `appendQuoted`, `buildCommonLogLine`, `LoggingHandler`, `CombinedLoggingHandler`, `CustomLoggingHandler`.
- **Dependencies:** `net/http`, `net/url`, `time`, `strconv`, `unicode/utf8`, `github.com/felixge/httpsnoop`.
- **Integration role:** Wraps responses to capture status/size and emits formatted access logs after request completion.
- **Risks:** Logging writes ignore write errors; formatting path has complex escaping logic (sensitive area for malformed UTF-8 handling).
- **Study notes:** Special-cases HTTP/2 CONNECT URI logging; removes multipart temp files after handler execution.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/proxy_headers.go`
- **Purpose:** Populate request remote IP/scheme/host from reverse-proxy headers.
- **Important symbols/config:** `ProxyHeaders`, header constants (`X-Forwarded-*`, `X-Real-IP`, `Forwarded`), regexes `forRegex`/`protoRegex`, helpers `getIP`/`getScheme`.
- **Dependencies:** `net/http`, `regexp`, `strings`.
- **Integration role:** Trust-boundary middleware for deployments behind known proxies.
- **Risks:** Security-sensitive if used without a trusted proxy that strips spoofed forwarding headers; parsing is heuristic (first value extraction, regex-based).
- **Study notes:** Header precedence: IP uses `X-Forwarded-For` > `X-Real-IP` > `Forwarded`; scheme uses `X-Forwarded-Proto` > `X-Forwarded-Scheme` > `Forwarded`.

### `sources/virtualization-containers/podman/vendor/github.com/gorilla/handlers/recovery.go`
- **Purpose:** Panic recovery middleware with optional logger and stack trace.
- **Important symbols/config:** `RecoveryHandlerLogger`, `recoveryHandler`, `RecoveryOption`, `RecoveryHandler`, `RecoveryLogger`, `PrintRecoveryStack`.
- **Dependencies:** `net/http`, `log`, `runtime/debug`.
- **Integration role:** Prevents process crash from handler panics; converts panic to HTTP 500.
- **Risks:** Option functions do unchecked type assertions to `*recoveryHandler`; parse path cannot report option errors; only writes status code (no body) on panic.
- **Study notes:** Stack logging is opt-in; default logger is stdlib `log.Println`.

