# Research: sources/base-system/e2fsprogs/tests/i_zero_super/expect.1

Source group: `group-001829-4fa48a28db5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/i_zero_super/expect.1`

- **Purpose**: Golden output for the first (and only) `e2fsck` pass in this test case.
- **Important symbols/config**:
  - Verifies full fsck phase progression (`Pass 1`..`Pass 5`).
  - Expects multiple summary-count mismatches (`Free blocks count wrong`, `Free inodes count wrong`) and `Fix? no`.
  - Expects terminal warning and `Exit status is 4`.
- **Dependencies**:
  - Compared by `tests/run_e2fsck` against generated `OUT1` after `filter.sed` normalization.
  - Coupled to `script` options (`-n`, `-b 8193`, `-f`) and prepared image state.
- **Integration role**:
  - Encodes the contract: fsck must detect errors but not modify (`-n`), and return non-zero error status consistent with detected corruption.
- **Risks**:
  - Fragile to output wording/format changes in `e2fsck` or filter behavior.
  - Exit-code semantics changes would break test even if corruption detection remains correct.
- **Study notes**:
  - Count deltas are consistently `5` for both blocks and inodes (group and global), suggesting a targeted metadata inconsistency scenario rather than random damage.

---

### `sources/base-system/e2fsprogs/tests/i_zero_super/image.gz`

- **Purpose**: Compressed test filesystem image fixture used as fsck input.
- **Important symbols/config**:
  - Gzip metadata: compressed size `13262`, uncompressed size `12288000` bytes.
  - `file` on decompressed stream reports generic `data`; first bytes are all zero (sparse/zero-heavy layout).
- **Dependencies**:
  - Decompressed by `run_e2fsck` into `$TMPFILE` unless `SKIP_GUNZIP=true`.
  - Further transformed by `script` via `e2image -r -b 8193 -B 1024 ...`.
- **Integration role**:
  - Base artifact for reproducing a corrupted/alternate-superblock scenario used by this regression test.
- **Risks**:
  - Binary fixture is opaque in review; intent is not self-documenting without script/expect pairing.
  - Tool/version differences in handling raw/sparse images could alter reproducibility.
- **Study notes**:
  - Given the test name (`i_zero_super`) plus forced backup superblock (`8193`), this image likely represents a primary-superblock-damaged case; treat this as inference from surrounding test logic.

---

### `sources/base-system/e2fsprogs/tests/i_zero_super/script`

- **Purpose**: Test driver that prepares the image and runs the shared `run_e2fsck` harness.
- **Important symbols/config**:
  - Guard: `if test -x $E2IMAGE_EXE; then ... else skipped`.
  - `ONE_PASS_ONLY=true`: only first fsck run is executed/validated.
  - `FSCK_OPT="-n -b 8193 -f"`:
    - `-n`: no writes/auto-fixes.
    - `-b 8193`: use alternate superblock.
    - `-f`: force check.
  - `PREP_CMD`: `e2image -r -b 8193 -B 1024 $TMPFILE $TMPFILE.raw` then replace original temp image.
- **Dependencies**:
  - Requires `E2IMAGE_EXE` (from test config), `run_e2fsck`, and harness variables (`$TMPFILE`, `$cmd_dir`, `$test_name`).
- **Integration role**:
  - Injects case-specific setup/options into generic harness flow, then delegates output comparison to `expect.1`.
- **Risks**:
  - Hard-coded superblock/block-size assumptions (`8193`, `1024`) tightly bind fixture + expected output.
  - If `e2image` unavailable, test silently skips, reducing coverage.
- **Study notes**:
  - This is a classic fixture-plus-harness pattern in e2fsprogs tests: minimal per-test script that sets env knobs and sources `run_e2fsck`.

