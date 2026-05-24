# Research: sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk7.raw.xz

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk7.raw.xz`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk7.raw.xz/chunk-f2bf6221dde6-00001-of-00002_research.md` |
| 2 | 262144-314456 | `Docs/researches/chunks/sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk7.raw.xz/chunk-f2bf6221dde6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f2bf6221dde6-00001-of-00002`

# Chunk Research: `disk7.raw.xz` (`chunk-f2bf6221dde6-00001-of-00002`)

## Scope
- Source file: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk7.raw.xz`
- Analyzed byte range: `0-262144` (length `262,144` bytes)
- Constraint honored: analysis limited to this chunk range only; no whole-file merged report generation.

## What is visible in this chunk
- This chunk is binary compressed data, not source code.
- It starts with a valid XZ stream header signature:
  - Bytes `0..5`: `FD 37 7A 58 5A 00` (`.7zXZ.`)
- Observed stream-flags bytes in header:
  - Bytes `6..7`: `00 04`
- Header CRC bytes are present immediately after flags:
  - Bytes `8..11`: `E6 D6 B4 46` (little-endian value `0x46B4D6E6`)
- No XZ footer marker (`59 5A` / `YZ`) appears in this chunk.
- No Btrfs on-disk plaintext magic (`_BHRfS_M`) appears in this compressed chunk.
- The extracted UTF-8-with-replacement output is mostly non-printable/compressed noise with repeated short motifs (not stable human-readable metadata).

## Data/config signatures and concrete metrics
- Size of analyzed slice: `262144` bytes.
- First 16 bytes:
  - `fd 37 7a 58 5a 00 00 04 e6 d6 b4 46 02 00 21 01`
- Last 16 bytes of this chunk:
  - `76 ac 59 e4 e5 5b 05 08 f9 c7 da ad fc fb 52 2b`
- XZ header signature count in this range: `1` (offset `0`).
- XZ footer signature (`YZ`) count in this range: `0`.
- Entropy estimate (Shannon): `~6.8589` bits/byte (consistent with compressed/high-structure binary).
- Printable-byte ratio in raw chunk: `~0.3582`.
- Frequent repeated 4-byte motif observed: `3E 4B 66 42` (`">KfB"`)
  - Occurrences: `1699`
  - Dominant spacing deltas between occurrences: `123` and `182` bytes (strong periodic structure in compressed blocks).
- 16-byte sliding windows are highly repetitive in this chunk (`259216` repeated windows), indicating repeated/compressible test-image structure and/or repeating coding patterns inside the compressed stream.

## Control flow / execution semantics (inferred from artifact role)
- The chunk itself contains no executable logic.
- Expected runtime flow in tests:
  1. Test harness opens `disk7.raw.xz`.
  2. XZ decoder consumes stream bytes; this chunk includes stream start and early/mid compressed blocks.
  3. Decompressed bytes feed downstream tooling that validates Btrfs metadata UUID behavior for test `034-metadata-uuid`.
- Partial decompression of this chunk alone fails with end-of-stream error (`Compressed data ended before the end-of-stream marker was reached`), which is expected because the footer/end marker is outside this chunk.

## Visible APIs / interfaces
- No language-level APIs are defined in this chunk (binary payload).
- Effective interface is file-format-level:
  - Input contract: XZ stream bytes beginning at offset 0.
  - Consumer dependency: an XZ decoder (e.g., liblzma/lzma tools used by test framework).

## Dependencies
- Primary dependency: XZ decompression support in the local test pipeline.
- Secondary dependency: downstream Btrfs tooling that consumes decompressed raw disk image bytes.
- This chunk depends on subsequent chunk(s) to complete stream decoding and integrity checks.

## Risks and integrity notes
- Any modification in this chunk can invalidate stream decoding or alter decompressed disk image semantics.
- Header bytes (`0..11`) are critical:
  - Corruption here can cause immediate decoder rejection.
- Because this is fixture/test image data, silent byte-level drift can produce false positives/negatives in metadata UUID tests.
- Repeating internal patterns increase risk of accidental partial-edit mistakes (editing a local sequence may appear harmless but alter many logical structures after decompression).

## Unresolved cross-chunk references
- XZ stream termination/footer is not present in this chunk; must be resolved in later chunk (`chunk-f2bf6221dde6-00002-of-00002`).
- Mapping compressed bytes here to exact decompressed Btrfs structures (superblocks/tree blocks/UUID-bearing metadata) requires full-stream decode across chunk boundaries.
- Integrity/check fields that validate full stream (index/footer/checksum outcome) cannot be confirmed from this chunk alone.

## API/config/data inventory (chunk-local)
- APIs: none directly defined.
- Config keys: none directly visible in plaintext.
- Data markers:
  - XZ stream magic at offset `0`.
  - Stream flags bytes `00 04` at offsets `6..7`.
  - Header CRC bytes `E6 D6 B4 46` at offsets `8..11`.
  - High-frequency repeated compressed motifs (e.g., `">KfB"`) across range.

### Chunk 2: `chunk-f2bf6221dde6-00002-of-00002`

# Chunk Research: `disk7.raw.xz` (`chunk-f2bf6221dde6-00002-of-00002`)

## Scope
- Source file: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk7.raw.xz`
- Analyzed byte range: `262144-314456` (length `52,312` bytes)
- Research constraint: only this chunk, no full-file merge report.

## What is visible in this chunk
- Data is binary and appears to be compressed container payload/terminator bytes rather than source code.
- The chunk shows strong repeated byte patterns across most of the range.
- Near the end, there is a tail sequence consistent with an XZ stream end marker:
  - Last 2 bytes are `0x59 0x5A` (`"YZ"`) at chunk-relative offsets `52310-52311` (global offsets `314454-314455`).
- No XZ header (`FD 37 7A 58 5A 00`) appears in this chunk, implying stream start is in an earlier chunk.

## Data/config signatures and constants
- First 32 bytes of chunk:
  - `74 cd 1e 5b 20 42 f9 dd 53 3d f8 29 64 09 3b 80 cb 2a 6c df b5 3b f0 c4 bd 2e 5f aa 0f 3e 4b 66`
- Last 32 bytes of chunk:
  - `7e 02 30 10 00 01 b0 98 13 80 80 80 80 08 00 00 43 ed de 73 14 17 3b 30 03 00 00 00 00 04 59 5a`
- Byte-distribution snapshot for this range:
  - Unique byte values: `139`
  - Estimated Shannon entropy: `~6.8136` bits/byte
- Printable-string extraction (`len >= 4`) yields mostly noise/repetition (e.g., repeated `">KfB"`), no stable human-readable config/API tokens.

## Control flow / execution semantics (inferred)
- There is no executable control flow in this artifact chunk itself.
- Operationally, this chunk participates in test-data flow:
  1. Test harness reads the `.xz` file.
  2. Decompressor consumes stream bytes across chunks.
  3. This chunk likely contributes late-stream compressed blocks and stream footer/check bytes.
- Because an XZ footer signature (`YZ`) is present at the chunk end but header is absent here, this range is likely at/near stream termination.

## Dependencies
- Immediate dependency: an XZ-capable decompressor used by the btrfs-progs test pipeline.
- Indirect dependency: consumers expecting the decompressed raw image format (`disk7.raw`) for `034-metadata-uuid` misc test behavior.
- This chunk alone is not self-describing; interpretation depends on surrounding bytes and external test scripts.

## Risks and integrity notes
- High repetition across binary bytes suggests structured compressed blocks; any single-byte corruption can break decompression or alter decompressed test image semantics.
- Footer-adjacent bytes are especially sensitive; modification near final `YZ` can cause end-of-stream/check validation failures.
- The chunk does not expose plain metadata UUID strings directly; validation of UUID-related expectations requires decompression and higher-layer filesystem parsing outside this chunk contract.

## Cross-chunk references unresolved in this chunk
- XZ stream header location is unresolved here and must be in earlier chunk(s), likely `chunk-f2bf6221dde6-00001-of-00002`.
- Any container index/check fields that pair with this footer may begin before offset `262144`.
- Mapping from these compressed bytes to specific Btrfs structures (superblocks/trees/metadata UUID fields) cannot be completed from this chunk alone.

## API/config/data inventory for this chunk
- APIs: none directly visible (binary payload only).
- Config keys/flags: none directly visible in plaintext.
- Data markers:
  - End signature: `YZ` at global offsets `314454-314455`.
  - Repeated binary patterning throughout most of the chunk.
