# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/unicode/override.go

Source group: `group-035888-8df793d7858a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/unicode/override.go`

### Purpose
Implements `BOMOverride(fallback)` transformer logic: detect leading BOM once, then route decoding to UTF-16LE/UTF-16BE/UTF-8 handling, otherwise use provided fallback transformer.

### Important symbols / configuration
- `BOMOverride(fallback transform.Transformer)`: factory for BOM-sensitive decoder wrapper.
- `bomOverride{fallback, current}`:
  - `fallback`: default decoder when no recognized BOM.
  - `current`: latched transformer selected on first transform call.
- `Reset()`: clears `current` and resets `fallback`.
- Prebuilt UTF-16 encodings:
  - `utf16le = UTF16(LittleEndian, IgnoreBOM)`
  - `utf16be = UTF16(BigEndian, IgnoreBOM)`
- `Transform(...)` behavior:
  - Waits for at least 3 bytes unless `atEOF`, so UTF-8 BOM can be decided.
  - Recognizes BOMs:
    - `FF FE` → UTF-16LE decoder
    - `FE FF` → UTF-16BE decoder
    - `EF BB BF` → `transform.Nop` (treat remainder as UTF-8 bytes unchanged)
  - Strips consumed BOM from source before delegating.
  - Returns `nSrc + bomSize` to account for stripped bytes.

### Dependencies
- `golang.org/x/text/transform`
- Local package `unicode.UTF16`, `LittleEndian`, `BigEndian`, `IgnoreBOM`

### Integration role
Acts as a higher-level decoder switch for uncertain input encodings where BOM should override declared/default encoding. In vendored Podman tree, this is shared library behavior used by any component relying on `x/text` decoding pipelines.

### Risks / edge cases
- Requires up to 3 initial bytes to decide; streaming callers may see `ErrShortSrc` early.
- UTF-8 BOM path uses `transform.Nop`, assuming downstream expects UTF-8 bytes already.
- Only checks first call/start-of-stream; mid-stream BOMs are not reinterpreted.
- No UTF-32 BOM support (explicit TODO).

### Study notes
- This wrapper is stateful and one-shot in selection; `Reset()` is required for reuse.
- Design mirrors W3C guidance that BOM outranks fallback encoding hints.


## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/unicode/unicode.go`

### Purpose
Defines Unicode encodings for `x/text`: UTF-8, UTF-8-with-BOM, and configurable UTF-16 (endianness + BOM policy), including streaming `transform.Transformer` implementations for encode/decode paths.

### Important symbols / configuration
- Public encodings:
  - `UTF8`
  - `UTF8BOM` (decoder strips leading UTF-8 BOM; encoder prepends BOM)
  - `UTF16(e Endianness, b BOMPolicy)`
  - `All` list of IANA-relevant variants.
- Core enums/constants:
  - `Endianness`: `BigEndian`, `LittleEndian`
  - `BOMPolicy`: `IgnoreBOM`, `UseBOM`, `ExpectBOM`
  - Internal bit flags: `writeBOM`, `acceptBOM`, `requireBOM`
- Errors:
  - `ErrMissingBOM` for `ExpectBOM` decode when BOM absent.
- IDs / naming:
  - `utf16Encoding.ID()` maps to MIB via `mibValue`.
  - `utf16Encoding.String()` emits descriptive variant label.

### Decoder/encoder behavior highlights
- `utf8Decoder`:
  - Validates UTF-8 and replaces ill-formed subsequences with `U+FFFD`.
  - Uses W3C-style “maximal subpart” skipping for invalid sequences.
  - Handles `ErrShortSrc`/`ErrShortDst` for streaming.
- `utf8bomDecoder` / `utf8bomEncoder`:
  - One-time BOM strip/write, then delegates to UTF-8 transformation.
- `utf16Decoder`:
  - Optionally consumes initial BOM and may override endianness.
  - For `ExpectBOM`, missing initial BOM errors immediately.
  - Decodes surrogate pairs; emits `RuneError` on malformed/trailing odd byte cases.
- `utf16Encoder`:
  - Optionally writes BOM first.
  - Encodes UTF-8 runes to UTF-16 code units, surrogate pairs when needed.
  - Performs post-pass byte swap for little-endian output.

### Dependencies
- Stdlib: `bytes`, `errors`, `unicode/utf16`, `unicode/utf8`
- `golang.org/x/text` internals: `encoding`, `internal`, `identifier`, `utf8internal`, `runes`, `transform`

### Integration role
Provides foundational text encoding transforms used broadly by higher-level parsers/readers in the vendored ecosystem. `override.go` builds on this file’s UTF-16 constructors and BOM policies.

### Risks / edge cases
- Comment notes unresolved design TODOs around stricter surrogate/odd-byte error modes.
- `ExpectBOM` is strict and may break inputs lacking BOM despite valid UTF-16 bytes.
- UTF-16 decoder currently tolerates malformed sequences by emitting replacement runes, which may hide data quality issues in non-fatal pipelines.
- UTF-8 decoder replacement behavior differs from Go standard library’s exact invalid handling; callers should understand W3C-oriented semantics.

### Study notes
- Key mental model: BOM policy is stateful for first bytes only; after initial decision, policy collapses to `IgnoreBOM`.
- `mibValue` emphasizes standards mapping vs practical config combinations; not all policies have canonical MIB IDs.
- `utf8Decoder` is central for understanding this package’s error-recovery philosophy.

