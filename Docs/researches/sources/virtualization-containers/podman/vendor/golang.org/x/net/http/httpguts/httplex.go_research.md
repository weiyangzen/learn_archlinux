# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/http/httpguts/httplex.go

Source group: `group-035826-b6465779f268`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/http/httpguts/guts.go`

**Purpose**
Implements trailer-header validation logic for HTTP, enforcing RFC 7230 trailer restrictions on which header names may legally appear in chunked trailers.

**Important symbols / configuration**
- `ValidTrailerHeader(name string) bool`
  - Canonicalizes via `textproto.CanonicalMIMEHeaderKey`.
  - Rejects any header starting with `If-`.
  - Rejects names listed in `badTrailer`.
- `badTrailer map[string]bool`
  - Hardcoded denylist of forbidden trailer fields (e.g. `Content-Length`, `Host`, `Transfer-Encoding`, auth/proxy headers).

**Dependencies**
- `net/textproto` for canonical MIME header casing.
- `strings` for prefix checks.

**Integration role**
Acts as a low-level policy gate used by higher HTTP layers (stdlib/http2 consumers of `httpguts`) before accepting or emitting trailer fields.

**Risks / caveats**
- Policy is static denylist-based; correctness depends on list staying aligned with spec/security expectations.
- Canonicalization means callers should not rely on original casing.
- Explicitly no API stability promise (vendored internal utility style).

**Study notes**
- The `If-*` blanket rejection and denylist together model “forbidden in trailers” semantics.
- Useful when auditing request-smuggling/trailer confusion protections.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/http/httpguts/httplex.go`

**Purpose**
Provides reusable HTTP syntax/validation primitives: token rules, header name/value validation, host byte validation, comma-token matching, and IDNA punycode host normalization.

**Important symbols / configuration**
- Token and header parsing:
  - `isTokenTable [256]bool`, `IsTokenRune`, `ValidHeaderFieldName`.
- Header value token matching:
  - `HeaderValuesContainsToken`, `headerValueContainsToken`, `trimOWS`, `tokenEqual`, `lowerASCII`.
- Field value safety:
  - `ValidHeaderFieldValue` rejects CTLs except SP/HTAB LWS.
- Host checks:
  - `ValidHostHeader` using permissive `validHostByte [256]bool`.
- Internationalized host handling:
  - `PunycodeHostPort`:
    - fast-path ASCII,
    - split optional port,
    - `idna.ToASCII(host)`,
    - rejoin with port when present.
- Helpers: `isOWS`, `isLWS`, `isCTL`, `isASCII`.

**Dependencies**
- Stdlib: `net`, `strings`, `unicode/utf8`.
- External vendored dependency: `golang.org/x/net/idna`.

**Integration role**
Core lexical/validation layer shared by HTTP/1.x and HTTP/2-related code paths; upstream callers use these checks before parsing, forwarding, or serializing headers/hosts.

**Risks / caveats**
- `ValidHostHeader` is intentionally lenient (“much more lenient for now”); may accept inputs stricter parsers would reject.
- `ValidHeaderFieldValue` notes incomplete strictness (does not reject leading/trailing SP/HTAB per newer expectations).
- Token comparison is ASCII-only by design; non-ASCII token bytes fail.
- Behavior follows mixed historical RFC references (2616 + 7230 notes), so edge-case interpretation depends on caller context.

**Study notes**
- Distinguish OWS/LWS handling: this file keeps fast ASCII byte-level logic for performance.
- `PunycodeHostPort` treats `SplitHostPort` failure as “host-only” fallback, which is intentional and important for caller expectations.
- Good file to review when tracing header canonicalization/security checks across HTTP versions.

