# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/internal/httpcommon/headermap.go

Source group: `group-028096-4164258a45f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/internal/httpcommon/ascii.go`

- **Purpose:** Provides ASCII-only helpers for HTTP header/path handling, avoiding unsafe Unicode case-folding behavior in protocol-sensitive code.
- **Important symbols:**
  - `asciiEqualFold(s, t string) bool`: case-insensitive compare limited to ASCII bytes.
  - `lower(b byte) byte`: ASCII uppercase-to-lowercase byte conversion.
  - `isASCIIPrint(s string) bool`: enforces RFC20 printable ASCII range (`' '` to `'~'`).
  - `asciiToLower(s string) (string, bool)`: lowercases only if string is printable ASCII.
- **Dependencies:** `strings.ToLower` (guarded by ASCII validation first).
- **Integration role:** Foundation utilities used by header canonicalization/validation paths in this package (`request.go`, `headermap.go`).
- **Risks / edge cases:** Any non-printable or non-ASCII byte makes `asciiToLower` fail; callers must handle `ok=false` (some paths drop invalid headers silently).
- **Study notes:** This file is primarily a security/correctness guardrail: HTTP grammar is ASCII, so Unicode-aware APIs are wrapped with explicit checks.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/internal/httpcommon/headermap.go`

- **Purpose:** Fast-path normalization between canonical Go header casing and lowercase wire format (HTTP/2, HTTP/3).
- **Important symbols:**
  - Global caches: `commonLowerHeader`, `commonCanonHeader`.
  - Init control: `commonBuildOnce`, `buildCommonHeaderMapsOnce()`.
  - `LowerHeader(v) (lower string, ascii bool)`: canonical/mapped lowercase or ASCII-validated fallback.
  - `CanonicalHeader(v string) string`: returns Go canonical header form.
  - `CachedCanonicalHeader(v string) (string, bool)`: lookup without fallback canonicalization.
- **Dependencies:** `sync.Once`, `net/textproto.CanonicalMIMEHeaderKey`, `asciiToLower` from `ascii.go`.
- **Integration role:** Shared normalization layer used by request encoding and trailer handling; reduces repeated canonicalization cost for common headers.
- **Risks / edge cases:** Cache only includes a fixed header list; uncommon headers go through slower fallback path. `LowerHeader` can fail for non-ASCII/non-printable names, which upstream code may skip.
- **Study notes:** The dual-map design is directional:
  - canonical → lowercase (`commonLowerHeader`)
  - lowercase → canonical (`commonCanonHeader`)

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/internal/httpcommon/request.go`

- **Purpose:** Core request/header translation for HTTP/2 and HTTP/3 client encode flow and server-side pseudo-header reconstruction, without importing `net/http` (avoids dependency cycle).
- **Important symbols/configuration:**
  - Data models: `Request`, `EncodeHeadersParam`, `EncodeHeadersResult`, `ServerRequestParam`, `ServerRequestResult`.
  - Main client path: `EncodeHeaders(...)`:
    - validates connection-level headers (`checkConnHeaders`)
    - validates host/path/header/trailer values
    - builds pseudo-headers (`:authority`, `:method`, `:path`, `:scheme`, optional `:protocol`)
    - splits `Cookie` fields for compression efficiency
    - enforces `PeerMaxHeaderListSize` via HPACK size accounting before encoding
    - lowercases names (`LowerHeader`) and emits via callback
  - Gzip decision logic: `IsRequestGzip(...)`.
  - Server reconstruction: `NewServerRequest(...)` (parses `:path`, merges cookies, extracts `Trailer`, validates `:authority` userinfo rule).
- **Dependencies:**
  - `golang.org/x/net/http/httpguts` for header/host validation and token checks.
  - `golang.org/x/net/http2/hpack` for header list sizing.
  - `net/http/httptrace` for `WroteHeaderField` hooks.
  - `net/textproto`, `net/url`, `sort`, `strconv`, `strings`.
  - Internal helpers from sibling files (`asciiEqualFold`, `LowerHeader`, `CanonicalHeader`).
- **Integration role:** This is the package’s central protocol-compatibility layer bridging generic request state to HTTP/2+/HTTP/3-compliant header framing and server-side request interpretation.
- **Risks / edge cases:**
  - Invalid header names on emission are silently skipped if `LowerHeader` reports non-ASCII.
  - `checkConnHeaders` allows some connection headers but strips later; behavior depends on exact values.
  - `:protocol` handling is strict (must pair with `CONNECT`); wrong combinations hard-fail.
  - Content-length behavior for zero-length bodies is method-dependent (`POST/PUT/PATCH` send `0`).
  - Path normalization for opaque URLs has fallback trimming logic; malformed forms return explicit errors.
- **Study notes:**
  - Two-pass encode (size pass then emit pass) protects HPACK state reuse.
  - Explicit RFC-aligned logic appears throughout (`:authority` userinfo ban, trailer restrictions, pseudo-header rules).
  - Server-side returns `InvalidReason` strings instead of errors to support higher-layer error accounting.

