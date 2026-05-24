# Research: sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/protoc-gen-gogo/generator/internal/remap/remap.go

Source group: `group-033388-4fadc5b97d1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/protoc-gen-gogo/generator/internal/remap/remap.go`

### Purpose
Provides token-span remapping between original Go source and rewritten/formatted Go source. It is intended to preserve location tracking across formatter-induced whitespace/layout changes.

### Important Symbols / Configuration
- `type Location struct { Pos, End int }`
  - Byte-offset span (`End` exclusive) in source text.
- `type Map map[Location]Location`
  - Mapping from input token span to output token span.
- `func (m Map) Find(pos, end int) (Location, bool)`
  - Lookup for a span; returns original span if not found.
- `func Compute(input, output []byte) (Map, error)`
  - Core API: tokenizes both inputs, enforces same token count/order/types, then builds span map.
- `func tokenize(src []byte) []tokinfo`
  - Uses Go scanner with `scanner.ScanComments`.
  - Explicitly skips `token.SEMICOLON` (auto-inserted semicolons), reducing formatter-noise mismatch risk.

### Dependencies
- Standard library only:
  - `go/scanner`, `go/token` for lexical scanning and token positions.
  - `fmt` for error reporting.
- No external runtime dependencies despite being in vendored protobuf generator code.

### Integration Role
- Sits in `protoc-gen-gogo` internal generator path.
- Likely used where generated/rewritten Go code needs source position reconciliation (e.g., annotation insertion, diagnostics, or post-format transformations) without relying on raw byte offsets staying stable.

### Risks / Edge Cases
- `Compute` is strict: any token count/type mismatch returns error; robust only when rewrite is token-preserving.
- Position math relies on scanner offsets and literal lengths; unusual token/literal handling changes could affect boundaries.
- Comments are included (`ScanComments`), so comment edits between input/output break mapping even if code tokens match.
- `Map` keyed by exact spans; near-match/fuzzy lookup is unsupported.
- Minor typo in comment (`correspnding`) indicates lightweight maintenance but not functional impact.

### Study Notes
- The design is lexical, not AST-based: fast and simple for formatting rewrites.
- Skipping semicolons is key: Go scanner may synthesize them, and formatter can alter layout without semantic token changes.
- EOF token is included in token stream; mapping includes terminal position too.

