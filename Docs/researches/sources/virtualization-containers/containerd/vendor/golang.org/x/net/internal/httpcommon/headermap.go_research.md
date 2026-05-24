# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/internal/httpcommon/headermap.go

Source group: `group-029126-9adbb4c9d853`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/internal/httpcommon/ascii.go`

**Purpose**
- Provides ASCII-only string utilities for HTTP header/path handling where Unicode-aware behavior could be incorrect or unsafe.

**Important symbols / configuration**
- `asciiEqualFold(s, t string) bool`: case-insensitive compare limited to ASCII bytes.
- `lower(b byte) byte`: ASCII uppercase-to-lowercase conversion.
- `isASCIIPrint(s string) bool`: allows only printable ASCII (`' '` to `'~'`).
- `asciiToLower(s string) (string, bool)`: lowercases only if string is printable ASCII; otherwise returns `ok=false`.

**Dependencies**
- `strings` (`strings.ToLower`), guarded by prior ASCII validation.

**Integration role**
- Used by header canonicalization/validation paths to avoid accidental Unicode semantics in protocol-critical comparisons and transformations.

**Risks**
- `isASCIIPrint` rejects non-printable and non-ASCII bytes; callers must handle `ok=false` correctly or silently dropped behavior may occur upstream.
- Uses `strings.ToLower` after ASCII gate; safe here, but correctness depends on always calling gate first.

**Study notes**
- Clear security posture: enforce RFC-style ASCII constraints before normalization.
- Good to trace where `asciiToLower` failure is consumed (notably header emission path).

---

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/internal/httpcommon/headermap.go`

**Purpose**
- Caches mappings between canonical Go header form and lowercase wire form for common headers, improving speed and consistency in HTTP/2+HTTP/3 paths.

**Important symbols / configuration**
- Global caches:
  - `commonLowerHeader` (`Canonical` -> `lowercase`)
  - `commonCanonHeader` (`lowercase` -> `Canonical`)
- Initialization:
  - `commonBuildOnce sync.Once`
  - `buildCommonHeaderMapsOnce()` / `buildCommonHeaderMaps()`
- APIs:
  - `LowerHeader(v string) (lower string, ascii bool)`
  - `CanonicalHeader(v string) string`
  - `CachedCanonicalHeader(v string) (string, bool)`

**Dependencies**
- `net/textproto` for `CanonicalMIMEHeaderKey`.
- `sync.Once` for thread-safe one-time map construction.
- `asciiToLower` fallback from `ascii.go`.

**Integration role**
- Shared utility layer for request encoding and trailer/header processing to keep casing stable and avoid repeated canonicalization work.

**Risks**
- Fallback path (`asciiToLower`) rejects non-ASCII printable names; callers must honor `ascii=false`.
- Common-header list is static; uncommon headers go through slower fallback canonicalization.

**Study notes**
- Two-way cache design minimizes allocations/normalization cost for frequent headers.
- Lookups depend on exact key form (`Canonical` vs `lowercase`), so call-site expectations matter.

---

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/internal/httpcommon/request.go`

**Purpose**
- Core shared HTTP/2 and HTTP/3 request/header logic:
  - client-side header encoding/validation (`EncodeHeaders`)
  - gzip-header decision (`IsRequestGzip`)
  - server-side request reconstruction from pseudo-headers (`NewServerRequest`)

**Important symbols / configuration**
- Error:
  - `ErrRequestHeaderListSize`
- Data models:
  - `Request`
  - `EncodeHeadersParam` (`AddGzipHeader`, `PeerMaxHeaderListSize`, `DefaultUserAgent`)
  - `EncodeHeadersResult` (`HasBody`, `HasTrailers`)
  - `ServerRequestParam`
  - `ServerRequestResult` (`NeedsContinue`, `InvalidReason`, parsed URL/request URI/trailer)
- Validation/helpers:
  - `checkConnHeaders`, `validateHeaders`
  - `commaSeparatedTrailers`
  - `validPseudoPath`
  - `shouldSendReqContentLength`

**Dependencies**
- `golang.org/x/net/http/httpguts`: host/header validity, token checks.
- `golang.org/x/net/http2/hpack`: header list size accounting.
- `net/http/httptrace`: emits `WroteHeaderField` callbacks.
- `net/textproto`, `net/url`, plus stdlib utilities (`sort`, `strconv`, `strings`, etc.).

**Integration role**
- Acts as protocol-conformance boundary before HPACK/QPACK encoding and transport write.
- Enforces HTTP/2/3 header semantics (pseudo-headers, connection-specific header stripping, trailer constraints).
- Provides server-side normalization (cookie merge, trailer parsing, `Expect` handling, authority/userinfo checks).

**Risks**
- Header map iteration order is random in Go; behavior is semantically valid, but ordering-sensitive debugging/tests can be brittle.
- Invalid non-ASCII header names are silently skipped during final emission (`LowerHeader` `ascii=false`) after earlier validation; interaction with caller-provided pseudo/custom keys deserves careful review.
- Special-casing `:protocol` is narrow; misuse in non-CONNECT path is rejected, but extensions relying on additional pseudo-headers are not represented here.
- `checkConnHeaders` allows some values then strips headers later; this permissive-then-drop model can confuse callers expecting strict rejection.

**Study notes**
- `EncodeHeaders` is intentionally two-pass when `PeerMaxHeaderListSize` is set, to avoid mutating HPACK state on oversize requests.
- Cookie splitting on client side and merging on server side mirrors RFC compression guidance and compatibility behavior.
- `InvalidReason` strings in `NewServerRequest` are designed for metrics/error counting, not rich user-facing errors.

