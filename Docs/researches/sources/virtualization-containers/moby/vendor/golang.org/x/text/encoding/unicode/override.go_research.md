# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/encoding/unicode/override.go

Source group: `group-034338-f703e99cefb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/moby/vendor/golang.org/x/text/encoding/unicode/override.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/golang.org/x/text/encoding/unicode/override.go)

- **Purpose**: Wraps a fallback decoder with first-chunk BOM sniffing so an initial BOM can override decoding to UTF-8/UTF-16BE/UTF-16LE.
- **Key symbols/config**:
  - `BOMOverride(fallback transform.Transformer)` returns `*bomOverride`.
  - `bomOverride.current` is lazily selected on first `Transform`.
  - `utf16le` / `utf16be` are package-level UTF-16 encodings with `IgnoreBOM`.
  - `utf8BOM` is compared byte-wise; UTF-8 BOM selects `transform.Nop`.
- **Behavior details**:
  - Requires up to 3 bytes before decision (`ErrShortSrc` if not EOF).
  - After first decision, delegates all future transforms to `current`.
  - BOM bytes are consumed (`nSrc + bomSize`) and not emitted.
- **Dependencies**: `golang.org/x/text/transform`; package-local `UTF16`, `LittleEndian`, `BigEndian`, `IgnoreBOM`.
- **Integration role**: Entry-point helper for callers that mostly use a legacy/default decoder but must honor BOM precedence (HTML5/W3C-style behavior).
- **Risks/edge cases**:
  - First-call buffering requirement can surprise streaming callers with tiny chunks.
  - Only UTF-8/UTF-16 BOMs are recognized (no UTF-32 support by design).
  - Stateful selection means reuse without `Reset()` can carry wrong decoder across streams.
- **Study notes**:
  - Compare with `ExpectBOM`: this one can switch to UTF-8 and can fallback to arbitrary encodings.
  - TODO comments indicate possible extensibility and decoder allocation optimization.

### FILE: [sources/virtualization-containers/moby/vendor/golang.org/x/text/encoding/unicode/unicode.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/golang.org/x/text/encoding/unicode/unicode.go)

- **Purpose**: Implements Unicode encodings for `x/text/encoding`, especially UTF-8, UTF-8-with-BOM semantics, and configurable UTF-16 encode/decode with BOM policy.
- **Key symbols/config**:
  - Public encodings: `UTF8`, `UTF8BOM`, `UTF16(e, b)`, `All`.
  - BOM policy flags: `IgnoreBOM`, `UseBOM`, `ExpectBOM`; internal bits `writeBOM/acceptBOM/requireBOM`.
  - Endianness enum: `BigEndian`, `LittleEndian`.
  - `ErrMissingBOM` for `ExpectBOM` decode failures.
  - `mibValue` maps `(endianness, policy)` to IANA MIB identifiers.
- **Core implementation pieces**:
  - `utf8Decoder`: validates UTF-8 and replaces ill-formed sequences using W3C “maximal subpart” behavior.
  - `utf8bomDecoder`/`utf8bomEncoder`: strip/add leading UTF-8 BOM exactly once per stream.
  - `utf16Decoder`: optional initial BOM-driven endianness override; surrogate handling; UTF-8 output.
  - `utf16Encoder`: UTF-8 rune decode to UTF-16 units, optional initial BOM, then byte-swap for LE.
- **Dependencies**:
  - Stdlib: `bytes`, `errors`, `unicode/utf8`, `unicode/utf16`.
  - `x/text`: `encoding`, `internal`, `identifier`, `utf8internal`, `runes`, `transform`.
- **Integration role**: Foundational vendor text codec layer used by higher-level parsers/transcoders to normalize incoming/outgoing Unicode text across protocols/files.
- **Risks/edge cases**:
  - UTF-16 decoder currently prefers replacement over hard errors for malformed surrogate scenarios (not full WHATWG fatal-mode behavior; noted in TODO).
  - `isHighSurrogate` name is misleading: range checked is `0xDC00..0xDFFF` (low-surrogate range), though decode logic intent appears to require second code unit validation.
  - `ExpectBOM` is strict and may fail quickly on short/non-BOM-prefixed streams.
- **Study notes**:
  - Pay attention to `Reset()` semantics: all transformers are stateful across calls.
  - BOM handling differs significantly between `UTF8`, `UTF8BOM`, `UTF16(..., UseBOM)`, and `BOMOverride` in companion file.

