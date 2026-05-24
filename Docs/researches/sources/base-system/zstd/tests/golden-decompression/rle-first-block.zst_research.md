# Research: sources/base-system/zstd/tests/golden-decompression/rle-first-block.zst

Source group: `group-009628-8c559fea3528`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/zstd/tests/golden-decompression/block-128k.zst](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/golden-decompression/block-128k.zst)
- Purpose: Golden decompression fixture for the “compressed block size exactly 128 KiB” edge case documented in `decompressor_errata.md` (last affected: v1.5.2).
- Important symbols/config:
  - Zstd frame magic: `28 b5 2f fd`.
  - No dictionary (`DictID: 0`), no checksum (`Check: None`), window size `128 KiB`.
  - File size `131081` bytes; decompresses successfully (local `zstd v1.5.5`) to `131068` bytes, output starts with zeros.
- Dependencies: zstd decoder behavior; exercised by recursive golden tests (`tests/cli-tests/decompression/golden.sh`, `tests/playTests.sh`).
- Integration role: Regression guard so CLI/library keep accepting this spec-valid corner case.
- Risks: Binary fixture is opaque; any byte drift silently changes coverage target. Tooling/version differences can hide or expose regressions.
- Study notes: Linked directly from errata as canonical reproducer for this bug class.

### [sources/base-system/zstd/tests/golden-decompression/empty-block.zst](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/golden-decompression/empty-block.zst)
- Purpose: Golden fixture for decoding an empty output frame/block path.
- Important symbols/config:
  - Very small frame (`11` bytes), no dictionary, no checksum, window `1 KiB`.
  - Decompresses to empty file (`0` bytes).
- Dependencies: zstd CLI decode path; explicit check in `tests/playTests.sh` compares output to a touched empty file.
- Integration role: Ensures decompressor accepts valid minimal empty-content encoding.
- Risks: Easy to accidentally replace with another tiny but semantically different frame; must preserve exact bytes.
- Study notes: Complements other corner-case frames by verifying “no payload” handling.

### [sources/base-system/zstd/tests/golden-decompression/rle-first-block.zst](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/golden-decompression/rle-first-block.zst)
- Purpose: Golden fixture for the historical “first block is RLE” CLI corner case (older CLI incompatibility).
- Important symbols/config:
  - File size `45` bytes; frame lists `Window Size: 1 MiB`, `Decompressed Size: 1 MiB`, checksum `XXH64 e1163ef1`.
  - Decompresses to `1048576` bytes (all-zero sample at start).
- Dependencies: zstd CLI decompression path; `tests/playTests.sh` decodes and diffs against a 1 MiB zero file from `dd`.
- Integration role: Prevents regressions on RLE-first-block compatibility while compressor avoids generating such frames for backward compatibility.
- Risks: Cross-version CLI behavior differs historically; fixture is intentionally non-typical compressor output.
- Study notes: This is a behavioral compatibility test, not a normal compressor round-trip sample.

### [sources/base-system/zstd/tests/golden-decompression/zeroSeq_2B.zst](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/golden-decompression/zeroSeq_2B.zst)
- Purpose: Golden fixture for “0 sequences encoded with 2-byte format” decompressor bug (errata last affected: v1.5.5).
- Important symbols/config:
  - Small frame (`25` bytes), no dictionary/checksum, window `1 KiB`.
  - Payload visibly includes `Hello World!\n` bytes in-frame.
- Dependencies: zstd decoder sequence-section parser; validated in `tests/playTests.sh` with `zstd -t`.
- Integration role: Regression target to ensure decoders correctly terminate sequence parsing when sequence count is zero in 2-byte encoding.
- Risks: Version skew is critical; local `zstd v1.5.5` fails on this file with `Decoding error (36): Src size is incorrect`, matching the documented pre-fix behavior.
- Study notes: Paired with `golden-decompression-errors/zeroSeq_extraneous.zst` to separate valid-edge acceptance from invalid-edge rejection.

