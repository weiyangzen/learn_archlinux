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
