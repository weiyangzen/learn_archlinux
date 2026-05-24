# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/internal/httpcommon/headermap.go

Source group: `group-035831-3807382b9004`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ascii.go`
**Purpose**
- Provides ASCII-only string helpers for HTTP processing, avoiding Unicode-aware behavior where protocol rules require strict ASCII.

**Important symbols / configuration**
- `asciiEqualFold(s, t)`: case-insensitive compare for ASCII bytes only.
- `lower(b)`: ASCII lowercase transform (`A-Z` only).
- `isASCIIPrint(s)`: validates printable ASCII range (`' '` to `'~'`).
- `asciiToLower(s)`: returns lowercase + `ok=false` if non-printable/non-ASCII is present.

**Dependencies**
- `strings.ToLower` (guarded by prior ASCII-printable validation).

**Integration role**
- Called by header/path logic in this package (`headermap.go`, `request.go`) to normalize/compare header names safely for HTTP/2/3 wire requirements.

**Risks**
- `isASCIIPrint` excludes bytes outside printable ASCII (including tabs/control chars), so callers must expect rejection behavior.
- `asciiToLower` correctness depends on validating with `isASCIIPrint` first (done internally).

**Study notes**
- This is a defensive boundary: “use standard library helpers only after constraining input domain to safe ASCII”.

---

### `headermap.go`
**Purpose**
- Centralizes fast header-name canonicalization/lowercasing for common HTTP headers, with one-time cached maps.

**Important symbols / configuration**
- Global caches:
  - `commonLowerHeader`: canonical form (`Host`) -> lowercase (`host`)
  - `commonCanonHeader`: lowercase (`host`) -> canonical (`Host`)
- Init flow:
  - `buildCommonHeaderMapsOnce()` + `sync.Once`.
  - `buildCommonHeaderMaps()` seeds a fixed list of common headers.
- APIs:
  - `LowerHeader(v) (lower, ascii)` for HTTP/2/3 wire-lowercase names.
  - `CanonicalHeader(v)` for Go-style MIME canonical form.
  - `CachedCanonicalHeader(v)` for known-header fast path.

**Dependencies**
- `net/textproto` (`CanonicalMIMEHeaderKey`)
- `sync.Once`
- Internal `asciiToLower` from `ascii.go`.

**Integration role**
- Used by request encoding/validation paths to avoid repeated allocations/work and enforce ASCII expectations for header names.

**Risks**
- Header cache list is static; uncommon headers use fallback path.
- Fallback lowercasing rejects non-ASCII-printable names (`ascii=false`), which can silently skip writes in callers that choose skip-on-invalid behavior.

**Study notes**
- Design mixes performance (cache for common keys) with safety (ASCII gate).

---

### `request.go`
**Purpose**
- Implements shared HTTP/2 + HTTP/3 request/header processing: client-side header encoding and server-side pseudo-header/request reconstruction.

**Important symbols / configuration**
- Core types:
  - `Request` (minimal request model decoupled from `net/http`).
  - `EncodeHeadersParam` / `EncodeHeadersResult`.
  - `ServerRequestParam` / `ServerRequestResult`.
- Key functions:
  - `EncodeHeaders(...)`: validates request + emits pseudo-headers and headers via callback.
  - `IsRequestGzip(...)`: policy for auto `Accept-Encoding: gzip`.
  - `NewServerRequest(...)`: builds server-side URL/request metadata from pseudo-headers.
- Validation helpers:
  - `checkConnHeaders`, `validateHeaders`, `validPseudoPath`, `commaSeparatedTrailers`, `shouldSendReqContentLength`.
- Error contract:
  - `ErrRequestHeaderListSize` when HPACK-sized header list exceeds peer-advertised limit.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`, `sort`, `strconv`, `strings`, `net/url`, `net/textproto`, `net/http/httptrace`.
- x/net: `httpguts` (strict header/host validation), `http2/hpack` (header size calculation).

**Integration role**
- Client path:
  - Enforces RFC constraints (pseudo-header rules, connection-specific header handling, host/path sanity, trailer restrictions).
  - Performs two-pass emission (size check first, emit second) to avoid polluting HPACK state on failure.
  - Normalizes names via `LowerHeader` and traces writes via `httptrace`.
- Server path:
  - Handles `Expect: 100-continue`, trailer declaration parsing, cookie merge behavior, authority/userinfo restriction, CONNECT/path branching.

**Risks**
- Header map iteration order is nondeterministic; behavior relies on protocol tolerance except where explicitly sorted (`Trailer` keys).
- Invalid non-ASCII header names are skipped during final emit (`LowerHeader` returns `ascii=false`) rather than hard-failing at that exact point.
- Special handling of `:protocol` and CONNECT is strict; malformed combinations reject requests.
- Security-sensitive host/path validation correctness depends heavily on `httpguts` and RFC alignment.

**Study notes**
- Two-pass approach (size then encode) is a key correctness/perf detail for HPACK state reuse.
- Many rules intentionally mirror `net/http` behavior to preserve compatibility while operating in an internal transport-neutral layer.

