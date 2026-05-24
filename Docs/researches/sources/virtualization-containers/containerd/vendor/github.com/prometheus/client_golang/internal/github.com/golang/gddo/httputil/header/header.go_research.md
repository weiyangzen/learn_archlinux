# Research: sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/header/header.go

Source group: `group-028957-4d87bd94c70d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/header/header.go`

### Purpose
Utility parser for `Accept*`-style HTTP headers. It extracts media-range-like values plus optional `q` quality weights into structured `AcceptSpec` entries.

### Important symbols / configuration
- `octetTypes [256]octetType`: byte classification table initialized once in `init()`.
- `octetType` flags:
  - `isToken`: byte is valid token char (RFC 2616-style).
  - `isSpace`: byte is HTTP whitespace (`SP`, `HT`, `CR`, `LF`).
- `AcceptSpec`:
  - `Value string` (token/slash sequence, e.g. `text/html`).
  - `Q float64` (defaults to `1.0` when omitted).
- `ParseAccept(header http.Header, key string) []AcceptSpec`:
  - Iterates all header values at `header[key]`.
  - Parses comma-separated entries with optional `;q=...`.
  - Drops an entire header value on malformed segments (`continue loop` behavior).
- Helpers:
  - `skipSpace`
  - `expectTokenSlash`
  - `expectQuality`

### Dependencies
- Standard library only: `net/http`, `strings`.
- No external runtime/config dependencies.

### Integration role
- Vendored internal parsing utility under Prometheus client vendored tree in containerd.
- Supports content negotiation decisions by turning raw `Accept`-family header text into sortable/filterable specs (`Value`, `Q`).

### Risks / edge cases
- RFC basis is older (`RFC 2616` terminology); may differ from newer HTTP specs.
- `expectTokenSlash` allows any mix of token chars and `/` (not strict `type/subtype` shape).
- `expectQuality` allows unlimited decimal digits and can parse `1.x` (>1), which is outside typical `q` range.
- Any malformed piece causes parser to skip the remainder of that raw header line, potentially discarding otherwise valid later items.
- Uses direct map indexing `header[key]`; caller must pass exact key form they want (no normalization in this function).

### Study notes
- Good example of fast parser design via precomputed byte classes.
- Control flow uses labeled loop for fail-fast behavior; important to understand for debugging missing parsed entries.
- If reused for strict protocol validation, this implementation is permissive in token shape but harsh in error recovery granularity.

