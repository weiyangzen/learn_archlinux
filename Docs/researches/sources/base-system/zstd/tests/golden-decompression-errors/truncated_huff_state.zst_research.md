# Research: sources/base-system/zstd/tests/golden-decompression-errors/truncated_huff_state.zst

Source group: `group-009629-955fa697644f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/tests/golden-decompression-errors/.gitignore`
- **Purpose**: Ensures `.zst` golden error fixtures can be committed in this directory.
- **Important symbols/configuration**: `!*.zst` is a negation rule that un-ignores `.zst` files (useful when a parent rule ignores binary/compressed artifacts).
- **Dependencies**: Depends on upstream `.gitignore` behavior; by itself it only matters if `.zst` is ignored elsewhere.
- **Integration role**: Supports the decompression error test corpus under `tests/golden-decompression-errors/`.
- **Risks**: Non-`.zst` auxiliary files may still remain ignored; future contributors might assume all files here are tracked.
- **Study notes**: Verify parent ignore rules to confirm why negation is needed; keep fixture naming consistent with test scripts.

### FILE: `sources/base-system/zstd/tests/golden-decompression-errors/off0.bin.zst`
- **Purpose**: Binary golden fixture intended to trigger a decompression/validation failure path.
- **Important symbols/configuration**: Starts with Zstandard frame magic bytes (`28 b5 2f fd`); very small payload (~17 bytes), indicating crafted minimal/error-inducing content.
- **Dependencies**: Consumed by CLI error-detection test loop (`tests/cli-tests/decompression/detectErrors.sh`) via `zstd -t`.
- **Integration role**: Part of the “all files in this directory must fail decompression test” contract.
- **Risks**: If decoder error behavior changes (or permissiveness increases), this may stop failing and break CI expectations.
- **Study notes**: Use `xxd` + `zstd -t` to track exact failure mode across versions.

### FILE: `sources/base-system/zstd/tests/golden-decompression-errors/truncated_huff_state.zst`
- **Purpose**: Crafted malformed frame likely targeting truncated Huffman-state handling during decode.
- **Important symbols/configuration**: Zstd magic header present; tiny binary sample (~19 bytes) consistent with deliberate truncation/corruption fixture.
- **Dependencies**: Exercised by the same `detectErrors.sh` loop (`for file in "$GOLDEN_DIR"/*; zstd -t $file && die ...`).
- **Integration role**: Regression guard for decoder robustness on malformed entropy-coded input.
- **Risks**: Name-to-behavior coupling: filename documents intent, but actual failure type can shift with decoder internals.
- **Study notes**: Capture current stderr/error code in future research to map fixture -> exact decoder check.

### FILE: `sources/base-system/zstd/tests/golden-decompression-errors/zeroSeq_extraneous.zst`
- **Purpose**: Malformed fixture for invalid Sequences section handling.
- **Important symbols/configuration**: Contains readable payload fragment (`Hello World!\n`) plus trailing bytes; explicitly referenced as “invalid Sequences section” in tests.
- **Dependencies**: 
  - `tests/playTests.sh` directly asserts this file must fail: `zstd -t .../zeroSeq_extraneous.zst && die "invalid Sequences section should have been detected"`.
  - Also covered by `cli-tests/decompression/detectErrors.sh`.
- **Integration role**: Dual coverage (targeted + corpus loop) makes it a key regression sentinel.
- **Risks**: Duplicate coverage can create maintenance noise if one harness changes path/env assumptions.
- **Study notes**: This is the best entry point for studying zstd sequence-validation error paths because test intent is explicitly documented in `playTests.sh`.

