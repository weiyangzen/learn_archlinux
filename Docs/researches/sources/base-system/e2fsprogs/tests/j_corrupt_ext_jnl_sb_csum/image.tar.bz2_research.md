# Research: sources/base-system/e2fsprogs/tests/j_corrupt_ext_jnl_sb_csum/image.tar.bz2

Source group: `group-001835-0ed5b320b225`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/j_corrupt_ext_jnl_sb_csum/expect`

- **Purpose**: Golden output for the test. It captures a full `fsck` interaction where an **external journal superblock checksum mismatch** is detected, repaired, then rechecked cleanly.
- **Important signals**:
  - Initial prompt: external journal superblock checksum mismatch, user answer `yes`.
  - First run exits with status `1` and reports `FILE SYSTEM WAS MODIFIED`.
  - Second run exits with status `0`, indicating post-repair consistency.
  - Includes deterministic bitmap/inode repair messages and pass sequencing (Pass 1..5).
- **Dependencies**: Compared by `cmp`/`diff` in the test script after output filtering.
- **Integration role**: Regression oracle ensuring `e2fsck` handles this corruption mode and reaches idempotent clean state on second run.
- **Risks**:
  - Fragile against wording/format changes in `e2fsck` output.
  - Locale/version-specific output drift can cause false failures.
- **Study notes**: The two-run pattern is key: “repair then clean” behavior is what this test validates, not just one-time detection.

---

### FILE: `sources/base-system/e2fsprogs/tests/j_corrupt_ext_jnl_sb_csum/image.tar.bz2`

- **Purpose**: Binary fixture archive for the corruption scenario.
- **Important contents (inferred from script usage)**:
  - Likely includes `$test_name.img` and `$test_name.img.jnl` (filesystem image + external journal).
- **Dependencies**: Requires `bzip2` and `tar` to extract before running `fsck`.
- **Integration role**: Supplies reproducible on-disk state needed to trigger checksum mismatch and recovery path.
- **Risks**:
  - Opaque binary artifact: hard to review in code review and difficult to regenerate/debug without provenance.
  - Fixture drift/regeneration mismatch can silently invalidate expected output.
- **Study notes**: Treat as canonical test corpus input; deeper analysis requires extracting and inspecting image metadata externally.

---

### FILE: `sources/base-system/e2fsprogs/tests/j_corrupt_ext_jnl_sb_csum/name`

- **Purpose**: Human-readable test description string.
- **Important symbols/configuration**:
  - Text: `corrupt external journal superblock metadata_csum`.
- **Dependencies**: Used by harness for reporting (`$test_description`).
- **Integration role**: Names the targeted feature path (`metadata_csum` on external journal superblock).
- **Risks**: Minimal; only reporting clarity.
- **Study notes**: Confirms the exact corruption class under test.

---

### FILE: `sources/base-system/e2fsprogs/tests/j_corrupt_ext_jnl_sb_csum/script`

- **Purpose**: Test driver that unpacks fixtures, runs `fsck` twice with auto-fix mode, normalizes logs, and compares with expected output.
- **Important symbols/configuration**:
  - `FSCK_OPT=-fy` (force check + auto-yes fixes).
  - Output files: `$OUT.new` then filtered `$OUT`.
  - Fixture extraction: `bzip2 -dc ... | tar xf -`.
  - External journal invocation: `$FSCK ... -j $test_name.img.jnl $test_name.img`.
  - Status captured after each run and appended as `Exit status is ...`.
  - Normalization via `filter.sed` and `$TMPFILE` replacement before `cmp`.
- **Dependencies**:
  - Tools: `gunzip`, `bzip2`, `tar`, `sed`, `cmp`, `diff`, `cp`, `rm`.
  - Harness vars: `$test_name`, `$test_dir`, `$cmd_dir`, `$FSCK`, `$DIFF_OPTS`, `$JOURNAL_DUMP_DIR`, `$TMPFILE`.
- **Integration role**: Implements regression contract: first pass must repair and return non-zero (modified), second must be clean and return zero.
- **Risks**:
  - `gunzip < $test_dir/expect.gz > $EXP1` uses `$EXP1` while `EXP` is set; if `$EXP1` is unset in harness, this is a bug/typo risk.
  - Strong dependence on exact stdout text order/content.
  - Cleanup removes local images/log temp; failures rely on `.failed` diff artifact for diagnosis.
- **Study notes**: The core invariant is behavioral idempotence across two consecutive checks on the same repaired image.

