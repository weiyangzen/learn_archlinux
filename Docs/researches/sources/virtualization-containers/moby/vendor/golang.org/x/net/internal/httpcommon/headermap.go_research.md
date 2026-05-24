# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/httpcommon/headermap.go

Source group: `group-034271-6e680fb57e87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/httpcommon/ascii.go`

- Purpose: Defines ASCII-only string helpers for HTTP header/path processing, avoiding unsafe Unicode semantics in protocol-critical comparisons.
- Important symbols/configuration: `asciiEqualFold`, `lower`, `isASCIIPrint`, `asciiToLower`; printable range enforced as `' '` through `'~'` (RFC 20 printable ASCII).
- Dependencies: `strings.ToLower` is used only after ASCII-printable validation.
- Integration role: Used by higher-level header canonicalization and request validation code to keep HTTP/2/3 field-name handling strictly ASCII.
- Risks: Non-ASCII or non-printable input is rejected (`asciiToLower` returns `ok=false`), which is secure but can silently drop malformed names upstream if caller chooses skip behavior.
- Study notes: Key design pattern is “validate bytes first, then call Unicode-aware helper safely.”

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/httpcommon/headermap.go`

- Purpose: Builds and caches common HTTP header name mappings between Go canonical form and lowercase wire form.
- Important symbols/configuration: `commonBuildOnce`, `commonLowerHeader`, `commonCanonHeader`, `LowerHeader`, `CanonicalHeader`, `CachedCanonicalHeader`; hardcoded list of common headers including CORS and proxy-related fields.
- Dependencies: `sync.Once` for one-time init, `net/textproto.CanonicalMIMEHeaderKey` for canonicalization.
- Integration role: Fast path for frequent header normalization in HTTP/2 and HTTP/3 encoding paths; fallback path still handles uncommon headers correctly.
- Risks: Header list can lag new ecosystem headers (performance/cache miss only, not correctness due fallback). Memory is process-lifetime global.
- Study notes: Direction of maps matters: canonical->lower for wire encoding, lower->canonical for parsing/normalization.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/httpcommon/request.go`

- Purpose: Core shared request encode/decode logic for HTTP/2 and HTTP/3, implemented without `net/http` dependency cycles.
- Important symbols/configuration:  
  `Request`, `EncodeHeadersParam`, `EncodeHeadersResult`, `EncodeHeaders`, `ErrRequestHeaderListSize`, `IsRequestGzip`, `checkConnHeaders`, `commaSeparatedTrailers`, `validPseudoPath`, `validateHeaders`, `shouldSendReqContentLength`, `ServerRequestParam`, `ServerRequestResult`, `NewServerRequest`.
- Dependencies: `httptrace` (header write trace hook), `textproto` (canonicalization/trim), `url`, `sort`, `strconv`, `strings`; `httpguts` (host/header validation, punycode), `hpack` (header list size accounting).
- Integration role:  
  Client side: validates request semantics, constructs pseudo-headers and regular headers, enforces peer max header list size before HPACK state mutation, lowercases names for wire.  
  Server side: reconstructs request URL/URI from pseudo-headers, handles `Expect: 100-continue`, trailer declarations, cookie coalescing, and structured invalid-reason reporting.
- Risks:
  - Header map iteration order is random; HPACK dynamic table behavior/perf can vary by map order.
  - `EncodeHeaders` skips non-ASCII names at emission time; safe but may hide malformed caller input if not surfaced earlier.
  - `NewServerRequest` mutates input header map (`delete`/rewrite entries), requiring callers to avoid shared-map reuse.
  - `checkConnHeaders` behavior for `Upgrade` appears very restrictive (only empty/`chunked` accepted), worth verifying against intended RFC handling.
- Study notes:
  - Two-pass encode (size check, then write) is a deliberate protection against polluting compression state on failure.
  - CONNECT handling distinguishes normal CONNECT vs extended CONNECT via `:protocol`.
  - Cookie splitting/merging logic differs by direction: client splits for compression; server merges for HTTP/1-style request semantics.

