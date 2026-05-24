# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/header/header.go

Source group: `group-033335-99ac04300acb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/header/header.go`

### Purpose
HTTP header parsing helpers used by vendored `go-openapi/runtime` middleware. It centralizes tolerant parsing for:
- header copying
- HTTP date parsing
- comma-separated list parsing
- `value; param=value` parsing (e.g., `Content-Type`, `Content-Disposition`)
- `Accept*` parsing with quality (`q`) handling

### Important symbols and behavior
- `octetTypes`, `octetType`, `isToken`, `isSpace`: RFC2616-style byte classification table built in `init()` for fast token/space checks.
- `Copy(header http.Header)`: shallow map copy via `maps.Copy` (values are still shared slices).
- `ParseTime(...)`: tries 3 date layouts (`RFC1123 GMT`, `RFC850`, `ANSIC`), returns UTC or zero `time.Time` on failure/missing.
- `ParseList(...)`: splits comma-separated values while respecting quoted segments and escapes; trims leading whitespace between items.
- `ParseValueAndParams(...)` / `parseValueAndParams(...)`: parses `token[/token][;k=v]*`, lowercases main value and param keys.
- `AcceptSpec{Value,Q}`: parsed media token + quality.
- `ParseAccept2(...)`: newer path built on `ParseList` + param parsing.
- `ParseAccept(...)`: legacy parser, manually scans entries and optional `q=`.
- Low-level scanners: `skipSpace`, `expectToken`, `expectTokenSlash`, `expectQuality`, `expectTokenOrQuoted`.

### Dependencies
Only Go stdlib:
- `maps` (map copy helper)
- `net/http` (header type + canonical key helper)
- `strings` (prefix/token checks)
- `time` (date parsing)

### Integration role
This is a foundational utility in middleware/request handling for normalization and content negotiation (`Accept`, media types, time validators). It influences downstream behavior where header quality/order and parse success determine selected representations or validation logic.

### Risks and edge cases
- `Copy` is shallow: copied `[]string` values may alias original backing arrays.
- Silent-failure style is pervasive (returns zero/empty on malformed input), which can mask upstream header issues.
- `ParseAccept` reads `header[key]` directly (no canonicalization), unlike `ParseList`; mixed key casing by caller can cause misses.
- `expectQuality` does not enforce HTTP’s max `1.0`; values like `1.5` can parse as valid.
- Parsing logic is RFC2616-leaning and permissive; modern RFC723x nuances may not be fully enforced.
- Uses integer `range` forms (`for c := range 256`, `for i := range len(s)`), requiring modern Go toolchain compatibility.

### Study notes
- Compare `ParseAccept` vs `ParseAccept2` usage sites; prefer one parser consistently to avoid behavior drift.
- If strict RFC compliance matters, add explicit `q` bounds checks and clearer error signaling.
- Audit call sites relying on `Copy` for mutation isolation; deep-copy `[]string` when needed.
- Verify callers pass canonical header keys when using `ParseAccept` directly.

