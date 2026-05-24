# Research: sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/header/header.go

Source group: `group-033401-5b46669c486c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/header/header.go`

### Purpose
Utility parsing helpers for HTTP headers (RFC2616-style syntax), including:
- safe-ish header copying (`Copy`)
- HTTP date parsing (`ParseTime`)
- comma-list parsing with quoted-string handling (`ParseList`)
- `value; param=value` parsing (`ParseValueAndParams`)
- `Accept*` header parsing with `q` quality factors (`ParseAccept`)

### Important symbols / configuration
- `octetTypes [256]octetType`: precomputed ASCII classification table.
  - flags: `isToken`, `isSpace`
  - initialized in `init()` using RFC separator/control rules.
- `timeLayouts`: accepted date formats:
  - `"Mon, 02 Jan 2006 15:04:05 GMT"` (IMF-fixdate/RFC1123 form)
  - `time.RFC850`
  - `time.ANSIC`
- `AcceptSpec { Value string; Q float64 }`: parsed Accept entry.
- Internal parser primitives:
  - `skipSpace`, `expectToken`, `expectTokenSlash`, `expectQuality`, `expectTokenOrQuoted`

### Dependencies
- Standard library only: `net/http`, `strings`, `time`.
- Operates on `http.Header` and canonicalization via `http.CanonicalHeaderKey`.

### Integration role
- Shared low-level parser module vendored into Moby tree from `golang/gddo`.
- Likely consumed by higher-level HTTP handling code needing tolerant parsing of Content-* and Accept* semantics.
- Encapsulates tokenization logic so callers avoid duplicating fragile header parsing.

### Risks / edge cases
- `Copy` is shallow: header value slices are shared; mutating slice contents can affect both maps.
- Parsing is permissive but partial-fail behavior can drop data:
  - `ParseAccept` uses `continue loop` on malformed segments, potentially discarding remainder of that header line.
  - `ParseValueAndParams` returns early on malformed params; caller gets partial/empty parse.
- `expectQuality` accepts arbitrary decimal precision (not limited to 3 fractional digits as commonly expected).
- `ParseList` keeps quoted values quoted (documented), which may surprise callers expecting unquoted/unescaped outputs.
- Uses RFC2616-era rules; may not fully reflect newer RFC7230+ strictness nuances.

### Study notes
- Good file to study table-driven lexical classification (`octetTypes`) for performance/simple parsing.
- The parser style is small composable scanners returning `(value, rest)`; easy to reuse but sensitive to early-return semantics.
- If auditing behavior, focus tests on malformed quoting/escaping, mixed whitespace, and multi-value Accept headers with invalid `q` segments.

