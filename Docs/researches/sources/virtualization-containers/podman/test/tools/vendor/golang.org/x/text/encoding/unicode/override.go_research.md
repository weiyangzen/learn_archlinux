# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/encoding/unicode/override.go

Source group: `group-035058-51ad45a9d6c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/encoding/unicode/override.go`

**Purpose**
Implements `BOMOverride(fallback transform.Transformer)`, a wrapper decoder that inspects the initial bytes for BOM and dynamically switches decoding to UTF-16LE, UTF-16BE, or UTF-8 behavior; otherwise it uses the provided fallback transformer.

**Important symbols / configuration**
- `BOMOverride(...)`: constructor returning `*bomOverride`.
- `type bomOverride`: holds `fallback` and one-time-selected `current` transformer.
- `Transform(...)`: lazy-selects decoder on first chunk, requires at least 3 bytes unless `atEOF`.
- `utf16le`, `utf16be`: preconfigured UTF-16 encodings with `IgnoreBOM`, then `NewDecoder()` per use.
- `utf8BOM = "\ufeff"`: used as raw 3-byte prefix check.
- UTF-8 BOM case sets `current = transform.Nop` (strip BOM, then pass bytes unchanged).

**Dependencies**
- `golang.org/x/text/transform`
- Same package’s `UTF16`, `LittleEndian`, `BigEndian`, `IgnoreBOM` from `unicode.go`.

**Integration role**
Acts as a compatibility adapter in decode pipelines where upstream encoding is unknown but BOM may be authoritative, while preserving a caller-supplied non-Unicode fallback.

**Risks / caveats**
- First-call buffering requirement (`ErrShortSrc` for `<3` bytes) can surprise stream callers.
- Only supports UTF-8 and UTF-16 BOM detection; UTF-32 intentionally unsupported.
- Decoder choice is sticky after first detection; incorrect early bytes lock behavior.

**Study notes**
- Read together with `UTF16(...).NewDecoder()` behavior to understand BOM stripping and endian selection interactions.
- Good example of stateful `transform.Transformer` wrapper design.

---

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/encoding/unicode/unicode.go`

**Purpose**
Defines Unicode encodings for `golang.org/x/text/encoding/unicode`, mainly UTF-8/UTF-8-BOM and configurable UTF-16 (endianness + BOM policy), with streaming-safe transformers.

**Important symbols / configuration**
- Public encodings:
- `UTF8`: plain UTF-8 encoding.
- `UTF8BOM`: UTF-8 variant that strips leading BOM on decode and prepends BOM on encode.
- `UTF16(e Endianness, b BOMPolicy)`: factory for UTF-16 encoding variants.
- `All`: IANA-oriented list of common Unicode encodings.
- Policies/types:
- `type BOMPolicy` with `IgnoreBOM`, `UseBOM`, `ExpectBOM`.
- `type Endianness` with `BigEndian`, `LittleEndian`.
- `ErrMissingBOM`: returned for `ExpectBOM` decode without initial BOM.
- Core transformers:
- `utf8Decoder`: validates UTF-8 and replaces ill-formed subsequences using W3C-style maximal-subpart handling.
- `utf8bomDecoder` / `utf8bomEncoder`: one-time BOM strip/write state.
- `utf16Decoder`: handles initial BOM override, endian decode, surrogate handling, short src/dst signaling.
- `utf16Encoder`: UTF-8→UTF-16 conversion, optional initial BOM write, final byte-swap for LE.

**Dependencies**
- Stdlib: `bytes`, `errors`, `unicode/utf16`, `unicode/utf8`.
- x/text: `encoding`, `encoding/internal`, `encoding/internal/identifier`, `internal/utf8internal`, `runes`, `transform`.

**Integration role**
This is the core Unicode codec implementation used by `x/text` transform/encoding pipelines; vendored here under Podman test tooling, so behavior impacts any tests/tools relying on these transformers.

**Risks / caveats**
- Stateful transformers require `Reset()` discipline when reused across streams.
- `ExpectBOM` is strict and can fail early (`ErrMissingBOM`) on partial/empty inputs at EOF.
- Surrogate helper naming is confusing: `isHighSurrogate` checks `0xDC00..0xDFFF` (low-surrogate range), and accompanying comment text is inconsistent; easy maintenance trap even if behavior is upstream-established.
- TODO notes indicate known semantic gaps vs stricter error modes (e.g., unmatched surrogates handling policy).

**Study notes**
- Key pattern: transform contract correctness (`ErrShortSrc` / `ErrShortDst`) under streaming boundaries.
- For behavior audits, trace first-call logic in BOM-aware decoders and policy transitions (`current.bomPolicy = IgnoreBOM` after initial BOM decision).

