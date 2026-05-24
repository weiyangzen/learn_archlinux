# Research: sources/base-system/zstd/tests/golden-compression/large-literal-and-match-lengths

Source group: `group-009627-fcdc8151585b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/zstd/tests/golden-compression/http](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/golden-compression/http)
- **Purpose**: Plain-text golden corpus fixture (VAST XML ad wrapper) for compression determinism/regression tests.
- **Important symbols/configuration**: `VAST version="2.0"`, ad id `43C53990160C658B`, wrapper fields (`AdSystem`, `VASTAdTagURI`, `Impression`), tracking events (`start`, `midpoint`, `firstQuartile`, `thirdQuartile`, `complete`, `skip`), and `ClickTracking`.
- **Dependencies**: No code symbols; depends on test harness reading raw bytes exactly. Content includes many repeated URL prefixes and query params, useful for dictionary/match behavior.
- **Integration role**: Human-readable representative web payload likely used to validate stable compression output across versions/builds.
- **Risks**: Accidental edits/newlines/encoding changes will invalidate golden expectations. Contains real-looking tracking URLs; should remain inert test data.
- **Study notes**: Verify whether harness compresses this as input or compares against pre-compressed output; confirm expected checksum/hash in surrounding test scripts.

## [sources/base-system/zstd/tests/golden-compression/huffman-compressed-larger](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/golden-compression/huffman-compressed-larger)
- **Purpose**: Binary golden fixture targeting Huffman-related compressed-path behavior (per filename).
- **Important symbols/configuration**: Not self-describing text; leading bytes appear frame-like (rendered gibberish suggests compressed binary). No internal named symbols.
- **Dependencies**: Decoder/encoder correctness for Huffman-coded literals and frame parsing; strict byte-for-byte fixture handling by tests.
- **Integration role**: Regression guard for a specific compression mode/edge case that should remain stable.
- **Risks**: Any text-mode handling, charset conversion, or Git EOL normalization can corrupt it silently.
- **Study notes**: Inspect with `xxd`/`file`/`zstd -lv` and map to the exact test assertion using this filename.

## [sources/base-system/zstd/tests/golden-compression/large-literal-and-match-lengths](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/golden-compression/large-literal-and-match-lengths)
- **Purpose**: Large binary stress fixture for long literal lengths and long match lengths (explicit in filename).
- **Important symbols/configuration**: Raw binary blob with very long body; visible large NUL-padded regions and repeated byte patterns near tail indicate intentional structure for boundary exercising.
- **Dependencies**: Sequence decoding paths for literal length/match length handling, block/frame boundaries, and memory-safe processing of large/extreme values.
- **Integration role**: High-value regression/security fixture to catch overflows, off-by-one bugs, and behavior drift in long-sequence handling.
- **Risks**: Large fixture size increases CI/runtime cost; corruption is hard to detect visually; partial truncation may still look “binary” but invalidate test meaning.
- **Study notes**: Validate fixture integrity with checksums and identify which tests assert on this file; if debugging failures, diff at byte level rather than text tools.

