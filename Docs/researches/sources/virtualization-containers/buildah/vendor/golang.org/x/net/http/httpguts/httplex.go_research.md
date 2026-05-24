# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/http/httpguts/httplex.go

Source group: `group-028091-daf72b22b858`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http/httpguts/guts.go`

**Purpose**
- Provides trailer-header validation logic shared by HTTP handling code.
- Enforces RFC 7230 trailer restrictions via `ValidTrailerHeader`.

**Important symbols / configuration**
- `ValidTrailerHeader(name string) bool`
  - Canonicalizes with `textproto.CanonicalMIMEHeaderKey`.
  - Rejects headers starting with `If-`.
  - Rejects any header in `badTrailer`.
- `badTrailer map[string]bool`
  - Hardcoded denylist of hop-by-hop/sensitive/semantic headers (e.g. `Content-Length`, `Transfer-Encoding`, `Host`, auth-related fields).

**Dependencies**
- Standard lib only: `net/textproto`, `strings`.

**Integration role**
- Used as a guard before accepting or emitting trailer fields in HTTP stacks.
- Likely called by request/response parsing/writing paths (including vendored `x/net/http2` and stdlib consumers).

**Risks / caveats**
- Policy is denylist-based and static; spec changes or ecosystem-specific headers may require updates.
- Canonicalization behavior matters: callers relying on non-canonical forms could misread outcomes.
- `If-` prefix blanket rejection is conservative; may reject uncommon but technically possible extensions.

**Study notes**
- Compare `badTrailer` entries with current RFC 7230/9110 trailer constraints for drift.
- Track call sites to see whether this is enforced on ingress, egress, or both.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http/httpguts/httplex.go`

**Purpose**
- Central utility layer for HTTP lexical/ABNF-ish checks and token/header parsing helpers.
- Validates header names/values, host header byte set, token matching, and IDNA host conversion.

**Important symbols / configuration**
- Token handling:
  - `isTokenTable [256]bool`, `IsTokenRune`, `tokenEqual`, `HeaderValuesContainsToken`, `headerValueContainsToken`, `trimOWS`.
- Header validation:
  - `ValidHeaderFieldName(v string) bool`: strict token-char check.
  - `ValidHeaderFieldValue(v string) bool`: rejects CTLs except SP/HT (`LWS`), allows obs-text.
- Host validation:
  - `ValidHostHeader(h string) bool` using permissive `validHostByte` table.
- IDN normalization:
  - `PunycodeHostPort(v string) (string, error)`:
    - Fast-path for ASCII.
    - Splits optional `host:port`.
    - Converts host via `idna.ToASCII`.
    - Reassembles with `net.JoinHostPort`.

**Dependencies**
- Stdlib: `net`, `strings`, `unicode/utf8`.
- External: `golang.org/x/net/idna`.

**Integration role**
- Shared foundational checks used by HTTP/1.x and HTTP/2-related code paths.
- Supports parser safety (header/token validation) and interoperability (IDNA punycode conversion).

**Risks / caveats**
- `ValidHostHeader` is intentionally lenient; may accept hosts stricter validators would reject.
- `ValidHeaderFieldValue` notes incomplete handling of leading/trailing SP/HT; potential spec compliance gap.
- ASCII-centric token logic intentionally rejects non-ASCII tokens; correct per spec but easy for callers to misuse if they expect Unicode.
- `PunycodeHostPort` fallback behavior treats `SplitHostPort` errors as “host-only”; malformed `host:port` forms may still flow to IDNA conversion before later failure elsewhere.

**Study notes**
- Review upstream Go/x-net changes for RFC 9110 alignment and stricter value/host checks.
- Map usage sites to identify whether additional contextual validation (e.g., HTTP/2 lowercase header-name requirement) is layered above these helpers.
- `headerValueContainsToken` assumes comma-separated `0#element`; verify callers only use it for appropriate headers.

