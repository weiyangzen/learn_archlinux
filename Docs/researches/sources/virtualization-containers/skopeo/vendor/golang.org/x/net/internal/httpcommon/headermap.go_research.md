# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/internal/httpcommon/headermap.go

Source group: `group-037616-7f840656b183`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/internal/httpcommon/ascii.go`
- **Purpose:** Provides ASCII-only string helpers for HTTP semantics, avoiding unsafe Unicode-aware behavior in protocol-critical paths.
- **Important symbols/config:**
  - `asciiEqualFold(s,t)`: case-insensitive equality for ASCII bytes only.
  - `lower(b)`: ASCII uppercase-to-lowercase conversion.
  - `isASCIIPrint(s)`: enforces printable ASCII (`' '`..`'~'`).
  - `asciiToLower(s)`: lowercases only if input is printable ASCII; otherwise returns `ok=false`.
- **Dependencies:** `strings.ToLower` (used only after ASCII-print validation).
- **Integration role:** Safety layer used by header handling paths (notably lowercasing and case-insensitive matching) to keep HTTP/2+/HTTP/3 header rules strict.
- **Risks:** Any caller expecting Unicode behavior will get strict ASCII rejection (`ok=false`) or mismatch; that is correct for HTTP names but can surprise misuse.
- **Study notes:** This file is a guardrail: “use Unicode APIs only behind explicit ASCII validation.”

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/internal/httpcommon/headermap.go`
- **Purpose:** Fast-path normalization/canonicalization of common HTTP header names with one-time map initialization.
- **Important symbols/config:**
  - `commonLowerHeader` (`Canonical -> lower`) and `commonCanonHeader` (`lower -> Canonical`).
  - `buildCommonHeaderMapsOnce()` with `sync.Once` for thread-safe lazy init.
  - `LowerHeader(v)`: returns lowercase wire form (HTTP/2, HTTP/3), fallback to `asciiToLower`.
  - `CanonicalHeader(v)`: returns Go canonical form, fallback to `textproto.CanonicalMIMEHeaderKey`.
  - `CachedCanonicalHeader(v)`: lookup-only for known lowercase keys.
- **Dependencies:** `net/textproto`, `sync`, and `asciiToLower` from `ascii.go`.
- **Integration role:** Shared normalization utility that reduces repeated allocations/work for common header names while preserving correctness via fallbacks.
- **Risks:** Common-header list staleness impacts performance/cache hit rate, not correctness (fallback handles unknowns).
- **Study notes:** Map directionality matters: call sites should know whether they have canonical-case or lowercase input.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/internal/httpcommon/request.go`
- **Purpose:** Core request/header translation and validation logic shared by HTTP/2 and HTTP/3 client/server paths without importing `net/http` (avoids dependency cycle).
- **Important symbols/config:**
  - Data structs: `Request`, `EncodeHeadersParam`, `EncodeHeadersResult`, `ServerRequestParam`, `ServerRequestResult`.
  - Error: `ErrRequestHeaderListSize` when HPACK header list size exceeds peer limit.
  - `EncodeHeaders(...)`: validates and emits pseudo-headers + regular headers, handles CONNECT/`:protocol`, cookie splitting, trailer declaration, optional gzip/user-agent injection, optional max-header-list preflight, and tracing via `httptrace`.
  - Validators/helpers: `checkConnHeaders`, `validateHeaders`, `validPseudoPath`, `commaSeparatedTrailers`, `shouldSendReqContentLength`, `IsRequestGzip`.
  - `NewServerRequest(...)`: reconstructs server-side request URL/URI/trailers from pseudo-headers and validates authority/path constraints.
- **Dependencies:** `context`, `errors`, `fmt`, `net/http/httptrace`, `net/textproto`, `net/url`, `sort`, `strconv`, `strings`, plus `golang.org/x/net/http/httpguts` and `golang.org/x/net/http2/hpack`.
- **Integration role:** Central protocol conformance layer between higher-level request objects and HTTP/2/3 wire-format headers.
- **Risks:**
  - `checkConnHeaders` checks specific map keys (`"Upgrade"`, `"Transfer-Encoding"`, `"Connection"`); behavior assumes expected header-key casing in input map.
  - Non-ASCII header names are silently dropped at emit time (`LowerHeader` returns `ascii=false`), which is spec-compliant but can hide upstream bad input unless separately monitored.
  - Several behaviors intentionally mirror `net/http`; divergence risk exists if upstream logic changes.
- **Study notes:**
  - The two-pass encode (size preflight then actual emit) is crucial to avoid mutating HPACK state on rejected requests.
  - CONNECT handling and `:protocol` rules are subtle and worth targeted tests (normal CONNECT vs extended CONNECT).


