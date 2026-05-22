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
