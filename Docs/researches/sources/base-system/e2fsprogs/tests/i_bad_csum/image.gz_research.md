# Research: sources/base-system/e2fsprogs/tests/i_bad_csum/image.gz

Source group: `group-001826-6aca5fa16bae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/i_bad_csum/expect`
- **Purpose**: Golden output for this test case. It captures expected `fsck -fn` behavior after running `e2image -r` on a corrupted filesystem image.
- **Important symbols/configuration**:
  - Shows `Pass 1..5` fsck phases.
  - Critical line: inode 12 checksum mismatch is detected and **not fixed** (`Fix? no`) because fsck is run non-interactively/read-only.
  - Final warning indicates filesystem still has errors, which is expected.
- **Dependencies**: Compared against filtered runtime log via `cmp` in `script`.
- **Integration role**: Defines pass/fail oracle; any output drift (tool behavior/version/filter changes) fails test.
- **Risks**:
  - Fragile to wording/format changes in fsck output.
  - Locale/output formatting differences can cause false failures.
- **Study notes**:
  - Confirms test intent is detection/reporting, not repair.
  - The fixed inode/file/block counts are part of stability expectations.

### `sources/base-system/e2fsprogs/tests/i_bad_csum/image.gz`
- **Purpose**: Compressed fixture filesystem used as test input.
- **Important symbols/configuration**:
  - Binary gzip payload; not human-readable in this view.
  - Used as source image expanded into `$TMPFILE`.
- **Dependencies**: `gzip -d`, `e2image`, and downstream `fsck`.
- **Integration role**: Provides deterministic corrupted metadata state (bad inode checksum) for reproducible regression testing.
- **Risks**:
  - Binary fixture can silently drift if regenerated.
  - Corruption pattern is opaque without decompression/inspection tooling.
- **Study notes**:
  - Treat as canonical artifact; changes should be deliberate and accompanied by expected-output updates.

### `sources/base-system/e2fsprogs/tests/i_bad_csum/name`
- **Purpose**: Human-readable test label/summary.
- **Important symbols/configuration**:
  - `"run e2image on a file system with bad checksums"`.
- **Dependencies**: Consumed by test harness metadata/reporting.
- **Integration role**: Documents scenario focus for suite navigation and logs.
- **Risks**:
  - Minimal; only risk is becoming inconsistent with script behavior.
- **Study notes**:
  - Aligns with expected output emphasis on checksum error detection.

### `sources/base-system/e2fsprogs/tests/i_bad_csum/script`
- **Purpose**: End-to-end test driver for corrupted-fs `e2image` regression.
- **Important symbols/configuration**:
  - `test_description="e2image corrupt fs"`.
  - `IMAGE`, `OUT`, `EXP` paths.
  - Pipeline:
    1. `gzip -d < $IMAGE > $TMPFILE`
    2. `$E2IMAGE -r $TMPFILE $TMPFILE.bin`
    3. `$FSCK -fn $TMPFILE.bin`
  - Output normalization:
    - `sed -f $cmd_dir/filter.sed`
    - path rewrite `s;$TMPFILE;test_filesys;`
  - Assertion via `cmp -s $OUT $EXP`; on failure writes diff to `$test_name.failed`.
- **Dependencies**:
  - Harness env vars/tools: `$E2IMAGE`, `$FSCK`, `$cmd_dir/filter.sed`, `$DIFF_OPTS`, `$test_name`, `$test_dir`, `$TMPFILE`.
  - External binaries: `gzip`, `sed`, `cmp`, `diff`, `mv`, `rm`.
- **Integration role**:
  - Encodes reproducible regression check for handling bad inode checksums through `e2image` + `fsck` verification.
  - Produces `.ok` marker used by suite automation.
- **Risks**:
  - Strict byte-for-byte compare is brittle across tool/version output changes.
  - Reliance on harness-provided env vars; missing vars can cause non-obvious failures.
  - Cleanup is mostly robust but leaves failure artifacts intentionally.
- **Study notes**:
  - `-fn` on fsck is key: no writes, no prompts handled interactively.
  - Filtering step is essential to stabilize temp-path variance before comparison.

