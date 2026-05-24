# Research: sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/header/header.go

Source group: `group-033893-522ec8015704`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/header/header.go`

### Purpose
Parses `Accept*`-style HTTP headers into structured `{Value, Q}` entries, with lightweight RFC 2616-oriented token/whitespace/quality parsing helpers.

### Important symbols and configuration
- `octetTypes [256]octetType`: precomputed byte classification table.
- `octetType` flags:
  - `isToken`: valid token char (non-CTL, non-separator ASCII).
  - `isSpace`: whitespace (`SP`, `HT`, `CR`, `LF`).
- `init()`: fills `octetTypes` using RFC 2616 character class logic.
- `AcceptSpec`:
  - `Value string`: media/type token (allows `/` via parser).
  - `Q float64`: quality factor, defaults to `1.0`.
- `ParseAccept(header http.Header, key string) []AcceptSpec`:
  - Iterates all header lines under `key`.
  - Parses comma-separated specs with optional `;q=...`.
  - Drops malformed segments/lines by `continue loop`.
- Helpers:
  - `skipSpace`: consumes RFC-style linear whitespace bytes.
  - `expectTokenSlash`: reads token chars plus `/`.
  - `expectQuality`: parses `0`/`1` with optional decimal tail; returns `-1` on invalid input.

### Dependencies
- Standard library only: `net/http`, `strings`.
- No external runtime dependencies despite vendored path depth.

### Integration role
- Utility parser in vendored internal tree likely used by higher-level HTTP content negotiation logic (e.g., choosing best representation from `Accept`, `Accept-Encoding`, etc.).
- Provides tolerant parsing with simple failure handling and no allocation-heavy machinery.

### Risks and edge cases
- RFC vintage: logic is RFC 2616-era; modern RFC 723x nuances may differ.
- `expectQuality` does not cap decimal precision or enforce `<=3` fractional digits; accepts any length numeric tail.
- No sorting or preference resolution by `Q`; caller must interpret ordering/priority.
- Malformed entries can cause entire current header string parse path to be skipped (`continue loop`), potentially discarding later valid tokens in that same line.
- Uses `float64` for quality, introducing potential precision artifacts in downstream comparisons.

### Study notes
- `ParseAccept` uses a labeled loop (`loop:`) for coarse error recovery; understanding these jumps is key to behavior under malformed input.
- Character classification table (`octetTypes`) is performance-oriented and avoids repeated rune/category checks during parse.
- `expectTokenSlash` is intentionally generic for `type/subtype`-like values but does not validate semantic media type structure beyond allowed chars.

