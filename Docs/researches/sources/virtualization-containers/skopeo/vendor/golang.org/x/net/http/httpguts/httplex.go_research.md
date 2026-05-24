# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http/httpguts/httplex.go

Source group: `group-037611-8c7367635e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http/httpguts/guts.go`

- **Purpose**: Small policy helper for HTTP trailers, enforcing RFC7230 trailer-name restrictions.
- **Important symbols/config**:
  - `ValidTrailerHeader(name string) bool`: canonicalizes header key (`textproto.CanonicalMIMEHeaderKey`) then rejects:
    - Any header starting with `If-`
    - Any header listed in `badTrailer`
  - `badTrailer map[string]bool`: denylist of hop-by-hop/auth/content-routing headers (for example `Content-Length`, `Host`, `Transfer-Encoding`, `Authorization`, `Trailer`).
- **Dependencies**:
  - Standard lib: `net/textproto`, `strings`
  - No local config or external runtime state.
- **Integration role**:
  - Low-level validation utility in vendored `x/net/http/httpguts`; likely called by request/response framing code before emitting trailers.
  - Keeps trailer semantics safe and spec-aligned in shared HTTP/1.x + HTTP/2 stacks.
- **Risks / edge cases**:
  - Denylist-based logic can lag spec changes.
  - Canonicalization means matching is case-insensitive by normalized form, which is correct but easy to overlook when debugging raw headers.
- **Study notes**:
  - Trailer safety is implemented as explicit negative policy, not generic syntax validation.
  - Compare with callers to confirm whether invalid trailer names are dropped, rejected, or surfaced as errors.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http/httpguts/httplex.go`

- **Purpose**: Core HTTP lexical/validation helpers for header tokens, header values, host headers, and IDNA host normalization.
- **Important symbols/config**:
  - Token primitives:
    - `isTokenTable [256]bool`, `IsTokenRune`, `tokenEqual`, `lowerASCII`
    - `ValidHeaderFieldName(v string) bool` (HTTP token grammar)
  - Header token-list parsing:
    - `HeaderValuesContainsToken(values []string, token string) bool`
    - `headerValueContainsToken`, `trimOWS`, `isOWS`
  - Header/host validation:
    - `ValidHostHeader(h string) bool` using permissive `validHostByte` table
    - `ValidHeaderFieldValue(v string) bool` rejects CTLs except SP/HTAB LWS
  - ASCII/IDNA handling:
    - `isASCII`
    - `PunycodeHostPort(v string) (string, error)` using `net.SplitHostPort` + `idna.ToASCII` + `net.JoinHostPort`
- **Dependencies**:
  - Standard lib: `net`, `strings`, `unicode/utf8`
  - External vendored dep: `golang.org/x/net/idna`
- **Integration role**:
  - Shared sanitization/parsing layer for HTTP stacks (not business logic), likely used by request serialization/parsing paths.
  - Helps enforce protocol correctness and avoid malformed header/host propagation.
- **Risks / edge cases**:
  - `ValidHostHeader` is intentionally lenient (comment says “much more lenient”), so acceptance may exceed strict RFC host grammar.
  - `ValidHeaderFieldValue` notes a known gap: does not reject leading/trailing SP or HTAB as strictly as modern RFC guidance might require.
  - `tokenEqual` rejects non-ASCII in tokens; correct per token grammar but can surprise callers passing arbitrary Unicode.
  - `PunycodeHostPort` treats `SplitHostPort` errors as “maybe host without port”; malformed host:port strings may fall through to host-only conversion behavior.
- **Study notes**:
  - This file mixes RFC2616 legacy terminology with RFC7230/http2 constraints; behavior reflects compatibility pragmatism.
  - Useful to map each helper to its callers to understand whether invalid inputs become hard errors or are tolerated/logged.

