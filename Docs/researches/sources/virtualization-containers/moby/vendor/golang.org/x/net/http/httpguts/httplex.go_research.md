# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/http/httpguts/httplex.go

Source group: `group-034266-c48842500668`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/http/httpguts/guts.go`

- **Purpose**
  - Provides trailer-header validation logic for HTTP implementations.
  - Enforces RFC 7230 trailer restrictions by blocking forbidden header names in trailers.

- **Important symbols / configuration**
  - `ValidTrailerHeader(name string) bool`
    - Canonicalizes input via `textproto.CanonicalMIMEHeaderKey`.
    - Rejects names with `If-` prefix.
    - Rejects names listed in `badTrailer`.
  - `badTrailer map[string]bool`
    - Static denylist of headers disallowed in trailers (e.g., `Content-Length`, `Host`, `Transfer-Encoding`, auth/proxy-related headers).

- **Dependencies**
  - Stdlib only: `net/textproto`, `strings`.

- **Integration role**
  - Utility layer used by higher HTTP stacks (notably vendored/shared support code) to guard trailer correctness and prevent invalid or dangerous trailer fields.

- **Risks / edge cases**
  - Policy is denylist-based and spec-tied; RFC evolution could require updates.
  - Canonicalization affects matching behavior; callers relying on raw casing should not assume preserved input semantics.
  - Explicit `If-` blanket block may be stricter than some custom ecosystems expect.

- **Study notes**
  - Small but security-relevant gate: trailer validation prevents semantic confusion between end-to-end metadata and message framing/control headers.
  - Worth tracing call sites where trailers are accepted/forwarded to understand enforcement coverage.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/http/httpguts/httplex.go`

- **Purpose**
  - Central HTTP lexical/validation helpers: tokens, header names/values, host header permissiveness, ASCII checks, and IDNA punycode host conversion.

- **Important symbols / configuration**
  - Token handling:
    - `isTokenTable [256]bool`, `IsTokenRune`, `tokenEqual`, `HeaderValuesContainsToken`, `headerValueContainsToken`, `trimOWS`, `isOWS`.
  - Header validation:
    - `ValidHeaderFieldName(v string) bool` (token-char check).
    - `ValidHeaderFieldValue(v string) bool` (rejects CTLs except SP/HTAB).
    - Helpers: `isLWS`, `isCTL`.
  - Host validation:
    - `ValidHostHeader(h string) bool` using permissive `validHostByte` table.
  - International host support:
    - `PunycodeHostPort(v string) (string, error)` with `idna.ToASCII`, handles both `host` and `host:port`.
    - `isASCII` fast path.

- **Dependencies**
  - Stdlib: `net`, `strings`, `unicode/utf8`.
  - External vendored dependency: `golang.org/x/net/idna`.

- **Integration role**
  - Shared low-level parser/validator primitives likely consumed by request/response parsing and header normalization paths.
  - Bridges protocol correctness and compatibility: strict token checks + intentionally lenient host-byte acceptance.

- **Risks / edge cases**
  - `ValidHeaderFieldValue` comment notes incomplete handling of leading/trailing SP/HTAB; potential mismatch with stricter interpretations.
  - `ValidHostHeader` is intentionally lenient versus modern URI-host grammar; may admit uncommon but legal-ish or questionable forms.
  - `headerValueContainsToken` assumes comma-separated `0#element` style semantics; misuse on non-list headers can give misleading results.
  - Non-ASCII token comparison fails fast (correct for tokens), but callers must ensure they apply it only to token contexts.
  - `PunycodeHostPort` falls back from `SplitHostPort` errors by treating input as bare host; behavior is compatibility-oriented but can blur malformed host:port inputs.

- **Study notes**
  - Performance-oriented style: byte tables and ASCII-only loops avoid heavier Unicode/string utilities.
  - Many comments cite RFC 2616/7230 and HTTP/2 constraints; this file is a compatibility seam between evolving specs and pragmatic parser behavior.
  - Good follow-up is to map which higher-level packages call each validator and whether stricter checks are layered above for HTTP/2/3 paths.

