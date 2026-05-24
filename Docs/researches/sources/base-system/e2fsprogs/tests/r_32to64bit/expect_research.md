# Research: sources/base-system/e2fsprogs/tests/r_32to64bit/expect

Source group: `group-001903-1ee6440f8169`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/r_32to64bit/expect`
- **Purpose:** Golden output for a regression test that converts an ext4 32-bit layout to 64-bit using `resize2fs -b`, then validates metadata and `fsck` cleanliness.
- **Important symbols/config evidence:**
  - Conversion command: `resize2fs test.img -b`.
  - Expected feature flip includes `64bit` being added to `Filesystem features`.
  - Expected structural metadata deltas include:
    - `Group descriptor size: 64` appearing.
    - `Reserved GDT blocks` changing `256 -> 254`.
    - GDT ranges in backup-super groups expanding (e.g. `2-3 -> 2-5`, etc.), consistent with larger descriptors.
  - Both pre/post `fsck` passes must complete with `Exit status is 0`.
- **Dependencies:** Depends on deterministic filtered output from `dumpe2fs`, `fsck`, `resize2fs`, and harness filtering (`filter.sed`) so text matches exactly.
- **Integration role:** Acts as oracle for `cmp` against generated log; any mismatch marks test failed and emits diff artifact.
- **Risks:** Highly brittle to output format drift (tool version wording/order), locale differences, or changed allocator behavior affecting exact counts/placements.
- **Study notes:** This file encodes the behavioral contract of 32->64 conversion, especially descriptor-table growth and feature-bit transition, not just command success.

### FILE: `sources/base-system/e2fsprogs/tests/r_32to64bit/name`
- **Purpose:** Human-readable test description: “convert flex_bg 32bit fs to 64bit fs”.
- **Important symbols/config:** Single-line descriptor used by harness status output (`$test_description`).
- **Dependencies:** Consumed by surrounding test framework conventions (not defined here).
- **Integration role:** Labels pass/fail/skipped messages for this case.
- **Risks:** Minimal; only risk is misleading naming if script behavior changes.
- **Study notes:** Confirms test intent is specifically `flex_bg` + 32->64 conversion path.

### FILE: `sources/base-system/e2fsprogs/tests/r_32to64bit/script`
- **Purpose:** End-to-end test driver that creates a tailored ext4 image, captures metadata before/after `resize2fs -b`, runs `fsck`, and compares output to `expect`.
- **Important symbols/configuration:**
  - Binary guards: requires executable `$RESIZE2FS_EXE` and `$DEBUGFS_EXE`; otherwise skips.
  - `FSCK_OPT=-fn` for non-modifying check.
  - Temporary `mke2fs.conf` defines `ext4h` with features including `flex_bg`, `huge_file`, `uninit_bg`, `resize_inode`, etc., block size `1024`, inode size `256`, hugefile generation enabled.
  - Image creation: `MKE2FS_CONFIG=$CONF $MKE2FS ... $TMPFILE 524288`.
  - Metadata capture: `dumpe2fs -h` and `-g`, filtered via `filter.sed`.
  - Conversion: `$RESIZE2FS -b -f $TMPFILE`.
  - Verification: `diff -u before after | tail -n +3` appended, then final `cmp -s $OUT $EXP`.
- **Dependencies:** `mke2fs`, `dumpe2fs`, `fsck`, `resize2fs`, `sed`, `diff`, `cmp`; harness vars like `$TMPFILE`, `$cmd_dir`, `$test_name`, `$test_dir`.
- **Integration role:** Produces canonical log and decides pass/fail (`.ok` or `.failed` file), making it the executable contract behind this regression case.
- **Risks:**
  - Output-text coupling is strict; benign upstream formatting changes can fail test.
  - Hardcoded expectations (e.g., hugefile count effects) may vary if mkfs heuristics change.
  - Cleanup is manual; interrupted runs could leave temporary artifacts.
- **Study notes:** Good reference for how e2fsprogs tests normalize noisy output before bytewise compare; also demonstrates using `resize2fs -b` to force 64-bit feature enablement on an existing filesystem.

