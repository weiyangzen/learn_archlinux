# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/traditionalchinese/big5.go

Source group: `group-035887-6b263a8b13ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/traditionalchinese/big5.go`

### Purpose
Implements Big5 (Code Page 950) charset support for `golang.org/x/text/encoding`:
- `big5Decoder`: Big5 bytes -> UTF-8 runes/strings.
- `big5Encoder`: UTF-8 runes -> Big5 bytes.
- Exposes package-level registry entries (`All`, `Big5`) for discovery/use by callers.

### Important Symbols / Configuration
- `var All = []encoding.Encoding{Big5}`: package encoding list.
- `var Big5 encoding.Encoding = &big5`: exported encoding handle.
- `var big5 = internal.Encoding{... Name: "Big5", MIB: identifier.Big5}`: metadata + encoder/decoder wiring.
- `big5Decoder.Transform(...)`:
  - Accepts ASCII directly.
  - Parses valid Big5 double-byte ranges (`0x81..0xFE` lead + constrained trail).
  - Uses `decode` table index `int(c0-0x81)*157 + int(c1)`.
  - Handles WHATWG two-rune exceptions (`Ê/ê` with macron/caron) via `writeStr`.
  - Emits replacement rune on invalid/unmapped sequences.
- `big5Encoder.Transform(...)`:
  - Passes ASCII through unchanged.
  - Decodes UTF-8 input rune-by-rune.
  - Maps runes via segmented tables `encode0..encode7` with low/high bounds.
  - On unmappable non-ASCII rune: returns `internal.ErrASCIIReplacement`.
- `init()` guard:
  - `numEncodeTables` must be `8`; panics otherwise (table/switch consistency check).

### Dependencies
- Stdlib: `unicode/utf8`.
- x/text packages:
  - `encoding`, `transform` interfaces/contracts.
  - `encoding/internal` for wrapper types and `ErrASCIIReplacement`.
  - `encoding/internal/identifier` for MIB ID.
- Generated/static data expected from companion file(s): `decode`, `encode0..7`, bounds, `numEncodeTables`.

### Integration Role
- Vendored inside Podman’s dependency tree; likely consumed indirectly anywhere text transcoding is needed.
- Conforms to `transform.Transformer`, so it plugs into stream-based pipelines and buffered transforms used by `x/text`.

### Risks / Edge Cases
- Invalid trail byte handling differs by condition (sometimes consume 1 byte, sometimes 2), which affects error recovery behavior.
- Decoder emits U+FFFD for unmapped/invalid input; potential silent data loss if caller ignores errors.
- Encoder hard-fails on unmappable runes (`ErrASCIIReplacement`) instead of best-fit substitution.
- `init()` panic is intentional but fatal if table constants drift from switch coverage.
- Special-case two-rune outputs can surprise consumers expecting 1 input codepoint -> 1 output rune.

### Study Notes
- The 157-stride index math is key to Big5 table layout understanding.
- Compare decoder invalid-byte branches carefully to understand byte consumption strategy.
- Review companion table source to see exact rune coverage and why split encode tables are used (memory/perf tradeoff).
- The WHATWG exceptions are standards-compatibility behavior, not generic Unicode normalization logic.

