# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/japanese/iso2022jp.go

Source group: `group-035884-09f476408fbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/japanese/all.go`

**Purpose**
- Defines package-level registry `All` containing every Japanese encoding exposed here.

**Important symbols / configuration**
- `var All = []encoding.Encoding{EUCJP, ISO2022JP, ShiftJIS}`: canonical enumeration order.

**Dependencies**
- `golang.org/x/text/encoding` for the `Encoding` interface type.

**Integration role**
- Discovery/iteration point for callers that need “all Japanese encodings” without hardcoding names.
- Ties together the concrete encoder/decoder definitions from sibling files.

**Risks**
- Minimal logic risk; primary risk is drift if a new encoding is added but `All` is not updated.

**Study notes**
- Treat this as metadata glue, not conversion logic.


## `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/japanese/eucjp.go`

**Purpose**
- Implements EUC-JP encode/decode transformers (WHATWG-style behavior) and registers metadata (`Name`, `MIB`).

**Important symbols / configuration**
- `EUCJP` exported handle (`encoding.Encoding`).
- `eucJP` uses `internal.SimpleEncoding` with `eucJPDecoder` and `eucJPEncoder`.
- Decoder handles:
  - ASCII single-byte.
  - `0x8e` lead for half-width katakana mapping to U+FF61 block.
  - `0x8f` lead for JIS0212 3-byte sequences.
  - `0xa1..0xfe` 2-byte JIS0208 path.
- Encoder uses `encode0..encode5` tables and emits:
  - ASCII passthrough.
  - `0x8e` prefixed katakana.
  - JIS0208 (2-byte) vs JIS0212 via `0x8f` prefix (3-byte).
- `init()` guard: `numEncodeTables == 6` panic check to keep switch/table sync.

**Dependencies**
- `unicode/utf8` rune decoding/encoding.
- `golang.org/x/text/transform` for streaming transformer contract and `ErrShortSrc/ErrShortDst`.
- Internal tables/constants/errors from `encoding/internal` and package-level JIS tables (`jis0208Decode`, `jis0212Decode`, encode tables).

**Integration role**
- One of three core Japanese encodings exposed by this vendored package; used via `encoding.Encoding` APIs in higher-level text conversion flows.

**Risks**
- Streaming boundary correctness is delicate (`atEOF` + partial lead bytes).
- Invalid sequence handling varies consumed-byte length intentionally; easy area for regressions.
- `internal.ErrASCIIReplacement` means unsupported runes become replacement behavior at caller level (possible data loss expectations mismatch).

**Study notes**
- Decoder/encoder are table-driven with byte-accurate fallbacks; focus review on branch-specific `size` assignment and short-buffer behavior.
- Compare with WHATWG EUC-JP rules when auditing compatibility changes.


## `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/japanese/iso2022jp.go`

**Purpose**
- Implements stateful ISO-2022-JP encode/decode with escape-sequence mode switching (ASCII, Katakana, JIS0208, JIS0212).

**Important symbols / configuration**
- `ISO2022JP` exported encoding; uses `internal.FuncEncoding` to allocate fresh stateful transformers.
- Decoder state machine:
  - States: `asciiState`, `katakanaState`, `jis0208State`, `jis0212State`.
  - `asciiEsc` (`0x1b`) triggers escape parsing (`ESC $ B`, `ESC ( I`, etc.).
  - Newline in JIS modes resets to ASCII on decode path.
- Encoder state machine:
  - Emits escape sequences when switching output mode.
  - Restricts mapped multibyte output to JIS0208 for compatibility; JIS0212 not emitted.
  - Ensures ASCII reset sequence at EOF if non-ASCII state is active.

**Dependencies**
- Same core stack: `utf8`, `transform`, `encoding/internal`, identifier constants, shared encode/decode tables.

**Integration role**
- Handles the most protocol/message-format-sensitive Japanese encoding among the three due to explicit shift states and escape bytes.

**Risks**
- Stateful streaming: incorrect reset/switch handling can corrupt subsequent text.
- TODOs indicate known spec nuance gaps (e.g., U+00A5/U+203E behavior), so exact round-trip semantics may differ from strict expectations.
- Error path explicitly switches back to ASCII before replacement; callers relying on raw state may see surprising but intentional transitions.

**Study notes**
- This file is the key one for protocol interoperability audits; test with chunked input/output and escape-sequence truncation boundaries.


## `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/japanese/shiftjis.go`

**Purpose**
- Implements Shift_JIS (Windows-31J/CP932 labeled in comments) encode/decode transformers.

**Important symbols / configuration**
- `ShiftJIS` exported encoding metadata (`Name: "Shift JIS"`, MIB identifier).
- Decoder:
  - ASCII passthrough.
  - `0xa1..0xdf` half-width katakana to U+FF61 block.
  - Double-byte lead ranges (`0x81..0x9f`, `0xe0..0xfc`) remapped to JIS0208 index space.
  - Special handling for `0x80`.
- Encoder:
  - Uses `encode0..encode5` mapping tables and only accepts JIS0208 table targets for double-byte path.
  - Half-width katakana mapped back to single-byte `0xa1..0xdf`.
  - JIS row/cell converted into Shift_JIS byte pair via arithmetic mapping.
- Unsupported runes return `internal.ErrASCIIReplacement`.

**Dependencies**
- `utf8`, `transform`, `encoding/internal`, identifier package, shared JIS/encode tables.

**Integration role**
- Common legacy Japanese encoding path; likely high practical usage in mixed-system text conversion compared with ISO-2022-JP.

**Risks**
- Byte arithmetic for JIS<->Shift_JIS conversion is compact and easy to break if refactored.
- Invalid trail-byte behavior intentionally varies consume length (important for resynchronization).
- Unsupported rune replacement can silently lose information if callers do not check errors.

**Study notes**
- For maintenance, preserve exact trail-byte class logic (`<0x40`, `==0x7f`, `<0x9f`, `<0xfd`) and verify with boundary test vectors.

