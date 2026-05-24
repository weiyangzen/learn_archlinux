# Research: sources/virtualization-containers/podman/vendor/github.com/hashicorp/go-cleanhttp/cleanhttp.go

Source group: `group-035284-57da03979d21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `LICENSE` (MPL 2.0)

- **Purpose**: Defines legal terms for `go-cleanhttp` usage, modification, and redistribution under Mozilla Public License 2.0.
- **Important terms/configuration**:
  - File-level copyleft model (`Covered Software`, `Modifications`, `Larger Work`).
  - Source distribution obligations (Sections 3.1, 3.2).
  - Optional compatibility path to certain GPL/LGPL/AGPL licenses unless marked “Incompatible With Secondary Licenses” (Section 3.3, Exhibit B).
  - Patent grant plus patent-assertion termination trigger (Sections 2.1(b), 5.2).
- **Dependencies**: Legal dependency only; no runtime/code dependency.
- **Integration role**: Governs how this vendored dependency can be shipped inside Podman source/binaries and how downstream redistributors must preserve notices and source availability terms.
- **Risks**:
  - Missing notice/source obligations during redistribution.
  - Patent-claim litigation can terminate granted rights.
  - Accidental notice alteration/removal violates Section 3.4.
- **Study notes**:
  - MPL 2.0 is weaker copyleft than GPL (mostly file-scoped).
  - For audits, verify LICENSE presence and preservation of required notices in vendor packaging.

## `README.md`

- **Purpose**: Explains why `cleanhttp` exists: avoid mutable global `http.DefaultClient` / `http.DefaultTransport` side effects.
- **Important symbols/configuration**:
  - “Clean” client means default-like settings without shared global state.
  - Highlights concurrency nuance: client use is safe, mutating shared client structs is not.
- **Dependencies**: Conceptually depends on Go `net/http` defaults and behavior.
- **Integration role**: Developer-facing rationale for choosing this package in vendored code; documents intended safety boundary around HTTP client construction.
- **Risks**:
  - Misreading “default-like” as bit-for-bit identical to stdlib defaults.
  - Ignoring pooling/reuse guidance can cause FD pressure.
- **Study notes**:
  - This README is short but critical context for why custom constructors exist rather than direct `&http.Client{}` or global defaults.

## `cleanhttp.go`

- **Purpose**: Provides constructors for isolated `http.Transport` and `http.Client` variants, with pooled and non-pooled modes.
- **Important symbols/configuration**:
  - `DefaultTransport()`: starts from pooled transport, then `DisableKeepAlives=true`, `MaxIdleConnsPerHost=-1`.
  - `DefaultPooledTransport()`: sets explicit defaults:
    - `Proxy: http.ProxyFromEnvironment`
    - Dialer timeout/keepalive 30s, `DualStack: true`
    - `MaxIdleConns: 100`, `IdleConnTimeout: 90s`
    - `TLSHandshakeTimeout: 10s`, `ExpectContinueTimeout: 1s`
    - `ForceAttemptHTTP2: true`
    - `MaxIdleConnsPerHost: runtime.GOMAXPROCS(0)+1`
  - `DefaultClient()` uses non-pooled transport.
  - `DefaultPooledClient()` uses pooled transport.
- **Dependencies**:
  - Stdlib: `net`, `net/http`, `runtime`, `time`.
- **Integration role**:
  - Central implementation consumed by callers that need safe, non-global HTTP clients in vendored dependency graph.
- **Risks**:
  - Using pooled variants for short-lived/transient clients may leak FDs over time.
  - Setting `DualStack` may age with Go runtime behavior changes.
  - Non-pooled defaults reduce reuse/perf for high-throughput repeated-host traffic.
- **Study notes**:
  - Clear split: safety for transient use (`DefaultClient`) vs efficiency for reused host communication (`DefaultPooledClient`).

## `doc.go`

- **Purpose**: Package-level documentation summarizing behavior and usage intent.
- **Important symbols/configuration**:
  - Emphasizes dangers of shared `http.DefaultClient` / `http.DefaultTransport`.
  - States `DefaultClient`/`DefaultTransport` disable idle connections and keepalives.
  - Recommends pooled client for repeated host access.
- **Dependencies**: Documentation only.
- **Integration role**: Sets expected semantics for anyone importing vendored package; explains operational failure mode (“too many open files”) motivating API split.
- **Risks**:
  - Minor typo (“esepcially”) only affects readability.
  - If docs drift from implementation, consumers may choose wrong constructor.
- **Study notes**:
  - Good source for intent when reviewing whether calling code should use pooled vs non-pooled constructors.

## `handlers.go`

- **Purpose**: Adds HTTP middleware utility to reject request paths containing non-printable Unicode runes.
- **Important symbols/configuration**:
  - `HandlerInput{ErrStatus int}` controls rejection status code.
  - `PrintablePathCheckHandler(next, input)`:
    - Defaults `ErrStatus` to `400 Bad Request` when `input` is nil or zero.
    - Uses `strings.IndexFunc` + `unicode.IsPrint` against `r.URL.Path`.
    - On failure: writes status and returns without calling `next`.
- **Dependencies**:
  - Stdlib: `net/http`, `strings`, `unicode`.
- **Integration role**:
  - Optional hardening middleware for inbound HTTP handling in applications using this utility package.
- **Risks**:
  - Only checks `URL.Path`, not query, headers, or body.
  - If `r` is nil, handler is effectively no-op.
  - No response body/message on rejection; observability/UX may be limited.
- **Study notes**:
  - Middleware is defensive but minimal; consumers may want logging/metrics wrappers and broader input validation.

