# Research: sources/base-system/e2fsprogs/tests/f_detect_junk/expect.nodebugfs

Source group: `group-001649-ee16bef52697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_detect_junk/expect`
- **Purpose**: Golden output for the `f_detect_junk` test when `debugfs` is available/executable.
- **Important symbols/config**:
  - Section markers: `*** e2fsck`, `*** debugfs`, `*** tune2fs`, `*** mke2fs`.
  - Key expected failure signature: `Bad magic number in super-block` and e2fsck fallback messaging about alternate superblocks (`8193`, `32768`).
- **Dependencies**:
  - Matches runtime output from `e2fsck`, `debugfs`, `tune2fs`, `mke2fs` after `filter.sed` normalization.
- **Integration role**:
  - Used by `script` as `$EXP` for `cmp -s`; exact text contract determines pass/fail.
- **Risks**:
  - Fragile against wording/format changes across tool versions/locales.
  - Any stderr/stdout ordering drift can fail comparison.
- **Study notes**:
  - Encodes expected “junk/non-filesystem” detection path plus `mke2fs -n` probe behavior.

### `sources/base-system/e2fsprogs/tests/f_detect_junk/expect.nodebugfs`
- **Purpose**: Alternate golden output when `debugfs` is not executable.
- **Important symbols/config**:
  - Keeps `*** debugfs` marker but no debugfs error body.
  - Other sections mirror `expect`.
- **Dependencies**:
  - Selected in `script` via `if [ -x $DEBUGFS_EXE ]`.
- **Integration role**:
  - Prevents false failures on builds lacking runnable `debugfs`.
- **Risks**:
  - If environment partially provides debugfs behavior, wrong expectation file could be chosen.
- **Study notes**:
  - Demonstrates test portability strategy via dual expectations.

### `sources/base-system/e2fsprogs/tests/f_detect_junk/image.bz2`
- **Purpose**: Compressed fixture image used as input seed for junk/non-fs detection.
- **Important symbols/config**:
  - Binary bzip2 payload; content not human-readable in manifest view.
- **Dependencies**:
  - Decompressed by `bzip2 -d` in `script` into `$TMPFILE`.
- **Integration role**:
  - Baseline bytes combined with appended zero blocks to construct test target.
- **Risks**:
  - Fixture corruption or recompression differences would invalidate deterministic output.
- **Study notes**:
  - Treat as canonical test artifact; inspect via decompression/hexdump only when debugging.

### `sources/base-system/e2fsprogs/tests/f_detect_junk/name`
- **Purpose**: Human-readable test description string.
- **Important symbols/config**:
  - Text: `detect non-fs file data`.
- **Dependencies**:
  - Typically consumed by test harness metadata (`$test_description` output line in script context).
- **Integration role**:
  - Labels pass/fail log line for this case.
- **Risks**:
  - Low technical risk; mostly reporting clarity.
- **Study notes**:
  - Confirms intent: verify tools reject non-ext filesystem data cleanly.

### `sources/base-system/e2fsprogs/tests/f_detect_junk/script`
- **Purpose**: End-to-end regression script validating that e2fsprogs utilities detect junk/non-fs data and emit expected diagnostics.
- **Important symbols/config**:
  - Feature gate: checks `../lib/config.h` for `HAVE_MAGIC_H`; skips otherwise.
  - Runtime vars: `FSCK_OPT=-fn`, `IMAGE=$test_dir/image.bz2`, `EXP`, `OUT`.
  - Fixture prep:
    - `bzip2 -d < $IMAGE > $TMPFILE`
    - append 16 MiB zeros via `$DD ... >>$TMPFILE`.
  - Tool invocations:
    - `$FSCK $FSCK_OPT`
    - optional `$DEBUGFS -R 'quit'`
    - `$TUNE2FS -i 0`
    - `$MKE2FS -n`
  - Output normalization: `sed -f $cmd_dir/filter.sed`.
  - Verdict: `cmp -s $EXP $OUT`, else `diff -u` into `.failed`.
- **Dependencies**:
  - External binaries/vars from harness: `bzip2`, `$DD`, `$FSCK`, `$DEBUGFS(_EXE)`, `$TUNE2FS`, `$MKE2FS`, `filter.sed`, and test harness vars (`$test_name`, `$test_dir`, `$TMPFILE`, `$cmd_dir`, `$test_description`).
- **Integration role**:
  - Acts as executable assertion layer for this test case in e2fsprogs test suite.
- **Risks**:
  - High sensitivity to message text changes even after filtering.
  - Assumes shell env vars are correctly set by harness.
  - Appending zeros (not overwriting) means behavior depends on fixture base layout.
- **Study notes**:
  - `-n` for `mke2fs` avoids destructive creation; used to report would-be superblock backup placement.
  - Optional debugfs branch is the key divergence handled by dual expected files.

