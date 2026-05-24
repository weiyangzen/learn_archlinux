# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/runtime/middleware/header/header.go

Source group: `group-034911-bd31e96c9f59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/runtime/middleware/header/header.go`

**Purpose**
- Provides low-level HTTP header parsing helpers for middleware/runtime code: copying headers, parsing date headers, comma lists, `value; param=...` forms, and `Accept*` quality specs.

**Important symbols and behavior**
- `octetTypes` + `init()`: precomputed per-byte classification (`isToken`, `isSpace`) based on RFC 2616 token/separator rules for fast parsing.
- `Copy(http.Header)`: shallow header map copy via `maps.Copy`.
- `timeLayouts`: accepted date formats (`RFC1123`-like GMT, `RFC850`, `ANSIC`).
- `ParseTime`: returns parsed UTC time or zero `time.Time` on missing/invalid input.
- `ParseList`: splits comma-separated header values while respecting quoted strings and escapes.
- `ParseValueAndParams` / `parseValueAndParams`: parses `token[/token][;k=v]*` style fields (e.g., media type + params), lowercasing main value and param keys.
- `AcceptSpec{Value,Q}`, `ParseAccept2`, `ParseAccept`: parses `Accept*`-style entries and optional `q` weights.
- Token helpers: `skipSpace`, `expectToken`, `expectTokenSlash`, `expectQuality`, `expectTokenOrQuoted`.

**Dependencies**
- Stdlib only: `net/http`, `strings`, `time`, `maps`.
- Uses `maps.Copy` and integer `range` (`for c := range 256`), implying modern Go toolchain expectations.

**Integration role**
- Vendored utility package under go-openapi runtime middleware; likely consumed by request/response negotiation paths (content type and accept handling) in generated/OpenAPI-driven HTTP stacks used in Podman test tooling.

**Risks / edge cases**
- `Copy` is shallow: `http.Header` value slices are shared; later slice mutation may alias.
- `expectQuality` accepts values above `1.0` (e.g., `q=1.5`) instead of rejecting, which is looser than HTTP quality-factor expectations.
- `ParseAccept` indexes `header[key]` directly (no canonicalization), unlike `ParseList`; behavior depends on caller key form.
- Parser is RFC2616-oriented and permissive; may diverge from stricter RFC7230/7231 interpretations.

**Study notes**
- Compare `ParseAccept` vs `ParseAccept2`: similar intent, different parsing strategy and tolerance.
- `expectTokenOrQuoted` unescapes quoted values; malformed quoted strings fail as empty result.
- Zero-value returns (`time.Time{}`, empty value/params) are used as parse-failure signaling rather than explicit errors.

