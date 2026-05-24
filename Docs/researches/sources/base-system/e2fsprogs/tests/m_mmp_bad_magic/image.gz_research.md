# Research: sources/base-system/e2fsprogs/tests/m_mmp_bad_magic/image.gz

Source group: `group-001884-754bd01d49ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/m_mmp_bad_magic/.log`
- **Purpose:** Captured runtime output from the test execution, mainly the `fsck` repair path for an ext filesystem with invalid MMP magic.
- **Important symbols/config:** Shows `Superblock has invalid MMP magic. Fix? yes`, five standard `e2fsck` passes, final filesystem summary, and `Exit status is 0` after repair.
- **Dependencies:** Output depends on `FSCK` (`e2fsck`) behavior and the prepared test image.
- **Integration role:** Acts as the observed result file compared against `expect` in the harness flow.
- **Risks:** This `.log` is partial relative to full expected flow (missing the initial/ending `e2mmpstatus` lines), so reading it alone can mislead about full test assertions.
- **Study notes:** Confirms repair succeeds and filesystem becomes consistent enough for clean `fsck` exit.

### `sources/base-system/e2fsprogs/tests/m_mmp_bad_magic/expect`
- **Purpose:** Golden expected output for the test case; defines pass/fail criteria.
- **Important symbols/config:**  
  - `dumpe2fs: MMP: invalid magic number...` with `Exit status is 2` before repair.  
  - Post-`fsck`: clean MMP status (`safe to mount ... MMP is clean`, `Exit status is 0`).  
  - `-i` dump expectations for `MMP_block` fields (`mmp_magic`, `mmp_sequence`, `mmp_update_*`, node/device names, block number).
- **Dependencies:** Depends on `E2MMPSTATUS`/`dumpe2fs` output format, `fsck` repair semantics, and `filter.sed` normalizing volatile fields (date/time).
- **Integration role:** Canonical comparator target for `cmp -s` in `script`; central oracle for regression detection.
- **Risks:** Tight coupling to exact message text/order can break across tool output wording changes; mitigated partly by output filtering.
- **Study notes:** Encodes a full lifecycle assertion: detect bad magic, repair via `fsck -fy`, verify clean state, inspect normalized MMP internals.

### `sources/base-system/e2fsprogs/tests/m_mmp_bad_magic/image.gz`
- **Purpose:** Compressed fixture image (`test.img`) containing a filesystem crafted with bad MMP magic under `metadata_csum`.
- **Important symbols/config:** Binary artifact only; direct symbols not readable in provided chunk.
- **Dependencies:** Requires `gzip -dc` in script to materialize test input.
- **Integration role:** Deterministic repro seed for the test scenario; provides on-disk metadata state that triggers the expected errors.
- **Risks:** Opaque binary fixture is hard to review/audit; if silently replaced, test intent can drift without obvious textual diff meaning.
- **Study notes:** To deepen understanding, inspect decompressed superblock/MMP structures with `dumpe2fs`/`debugfs` in a separate analysis step.

### `sources/base-system/e2fsprogs/tests/m_mmp_bad_magic/name`
- **Purpose:** Human-readable test description string.
- **Important symbols/config:** `mmp with bad magic (metadata_csum)` indicates scenario and feature context.
- **Dependencies:** Consumed by test harness variables (`$test_description`) for reporting.
- **Integration role:** Improves test report clarity; helps map failures to feature area quickly.
- **Risks:** Minimal technical risk; stale naming could misrepresent fixture behavior if fixture evolves.
- **Study notes:** Confirms this case specifically targets MMP magic validation with metadata checksums enabled.

### `sources/base-system/e2fsprogs/tests/m_mmp_bad_magic/script`
- **Purpose:** Test driver script orchestrating setup, execution, normalization, and pass/fail comparison.
- **Important symbols/config:**  
  - Inputs/paths: `$test_dir/image.gz`, `$TMPFILE`, `$test_name.log`, `$test_dir/expect`.  
  - Commands: `$E2MMPSTATUS`, `$FSCK -fy`, `$E2MMPSTATUS -i`, `sed -f $cmd_dir/filter.sed`, `cmp -s`.  
  - Status capture: appends `Exit status is $?` after each key command.
- **Dependencies:** Shell environment variables from harness (`E2MMPSTATUS`, `FSCK`, `DIFF_OPTS`, etc.), gzip, sed, cmp, diff.
- **Integration role:** Implements end-to-end assertion pipeline for this test directory; emits `.ok` or `.failed` markers for harness consumption.
- **Risks:**  
  - Relies on exact stdout/stderr and exit codes from external tools.  
  - Filtering must stay aligned with expected volatile fields; mismatch can cause flaky diffs.  
  - Uses destructive temp-file lifecycle (`rm -f $TMPFILE`) requiring correct `$TMPFILE` provisioning by harness.
- **Study notes:** Good example of e2fsprogs test style: fixture replay + toolchain transitions + normalized textual oracle comparison.

