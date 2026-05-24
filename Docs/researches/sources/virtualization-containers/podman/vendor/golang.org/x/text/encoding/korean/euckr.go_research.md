# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/korean/euckr.go

Source group: `group-035885-6a598c154e87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/korean/euckr.go`

### Purpose
Implements EUC-KR (Code Page 949) codec for `golang.org/x/text/encoding/korean`:  
- `eucKRDecoder` converts EUC-KR bytes to UTF-8 runes.  
- `eucKREncoder` converts UTF-8 runes to EUC-KR bytes.  
- Exposes `EUCKR` and package-level `All` list for registration/discovery.

### Important Symbols / Configuration
- `var All = []encoding.Encoding{EUCKR}`: package-visible list of supported encodings.
- `var EUCKR encoding.Encoding = &eucKR`: exported encoding handle.
- `var eucKR = internal.Encoding{... Name: "EUC-KR", MIB: identifier.EUCKR}`: metadata + simple encoder/decoder binding.
- `eucKRDecoder.Transform(...)`:
  - ASCII passthrough for `< utf8.RuneSelf`.
  - Two-byte handling for lead bytes `0x81..0xFE`, with branch logic:
    - `0x81..0xC6`: CP949 extension-style index mapping (`178`-stride plus segmented trail ranges).
    - `0xC7..0xFE` with trail `0xA1..0xFE`: KS X 1001-style block mapping.
  - Uses `decode` lookup table; unmapped/invalid => `utf8.RuneError`.
  - Returns `transform.ErrShortSrc` / `transform.ErrShortDst` for streaming safety.
- `eucKREncoder.Transform(...)`:
  - ASCII passthrough for single-byte UTF-8.
  - Multi-byte UTF-8 decode, with partial-sequence check via `utf8.FullRune`.
  - Rune-to-code lookup across 7 encode tables (`encode0..encode6` with `[Low,High)` bounds).
  - Unmappable rune => `internal.ErrASCIIReplacement`.
  - Writes 2-byte EUC-KR code units.
- `init()` guard: `numEncodeTables` must be `7` or panic; protects switch/table consistency.

### Dependencies
- Standard: `unicode/utf8`.
- x/text packages:
  - `encoding`, `transform` interfaces.
  - `internal`, `internal/identifier` for wrapper type, MIB ID, and replacement error.
- Relies on generated/static mapping tables from same package (`decode`, `encode*`, bounds, `numEncodeTables`).

### Integration Role
Vendor copy inside Podman tree provides legacy Korean charset support in any transcode paths using `x/text` encodings (e.g., text decoding/encoding in streams, file content, or protocol adapters). The `transform` interface makes it composable in Go streaming pipelines.

### Risks / Edge Cases
- Invalid EUC-KR sequences emit `RuneError`; if trail byte is ASCII, decoder consumes only 1 byte (`size=1`), which affects error recovery behavior.
- Encoder stops on first unmappable rune (`internal.ErrASCIIReplacement`) rather than silently substituting output bytes.
- Correctness depends entirely on external mapping tables; table drift would break round-trips.
- `init` panic is intentional fail-fast but can crash process at startup if tables are inconsistent.

### Study Notes
- This implementation is stream-oriented and careful about partial input (`atEOF`, short src/dst errors), so behavior in chunked I/O is a key review point.
- CP949-specific extension handling is encoded in arithmetic index math before table lookup; understanding those ranges is central to debugging decode mismatches.
- Encoder table-switch is manually unrolled for performance; `init` check is the safety net ensuring coverage.

