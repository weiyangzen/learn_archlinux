# Research: sources/base-system/e2fsprogs/tests/j_recover_csum2_32bit/image.bz2

Source group: `group-001851-06adb89cd05c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_32bit/expect.1`

- **Purpose:** Golden output for the **first** `fsck` pass on a corrupted journal-checksum-v2 32-bit test image; verifies recovery + repair behavior.
- **Important symbols/config:** Contains expected `e2fsck` phase lines (`Pass 1..5`), explicit fix prompts accepted (`Fix? yes`), bitmap/inode/padding repairs, “FILE SYSTEM WAS MODIFIED”, final usage stats, and `Exit status is 0`.
- **Dependencies:** Compared by `cmp` in `script`; tightly coupled to exact `fsck` output formatting and block/inode accounting.
- **Integration role:** Acts as regression oracle that confirms first run performs modifications.
- **Risks:** Brittle against harmless output wording/order/stat-count changes across `e2fsprogs` versions or locale differences.
- **Study notes:** Key semantic checkpoints are “recovering journal”, repair deltas, and modified-filesystem marker.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_32bit/expect.2`

- **Purpose:** Golden output for the **second** `fsck` pass, validating post-repair cleanliness/idempotence.
- **Important symbols/config:** Same `Pass 1..5` flow, no repair prompts, no modified-filesystem banner, final stats unchanged, `Exit status is 0`.
- **Dependencies:** Also exact-compared by `cmp`; depends on stable clean-run output.
- **Integration role:** Confirms first-pass fixes were sufficient and persistent.
- **Risks:** Same brittleness to formatting/version drift; even minor output changes fail test.
- **Study notes:** The contrast vs `expect.1` is intentional: first run repairs, second run only checks.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_32bit/image.bz2`

- **Purpose:** Compressed filesystem fixture used as test input.
- **Important symbols/config:** `bzip2` stream; decompressed to `$TMPFILE` before `fsck`.
- **Dependencies:** Requires `bzip2`; consumed by the test `script`.
- **Integration role:** Encodes the specific corruption scenario (“recover 32-bit journal checksum v2”) that drives expected outputs.
- **Risks:** Opaque binary artifact is hard to review/diff; corruption or regen mismatch can silently invalidate expectations.
- **Study notes:** Treat as canonical test vector; understanding behavior comes from `expect.*` + `script`, not byte inspection.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_32bit/name`

- **Purpose:** Human-readable test description string.
- **Important symbols/config:** Value: `recover 32-bit journal checksum v2`.
- **Dependencies:** Typically read by surrounding test harness to populate `$test_description`.
- **Integration role:** Labels pass/fail output for this case.
- **Risks:** Minimal functional risk; incorrect naming mainly hurts diagnosability.
- **Study notes:** Confirms scenario focus: journal checksum v2 on 32-bit path.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_32bit/script`

- **Purpose:** End-to-end test driver: decompress fixture, run `fsck` twice, compare against expected logs, mark pass/fail.
- **Important symbols/config:**  
  - `FSCK_OPT=-fy` (force checks + auto-yes fixes).  
  - `IMAGE=$test_dir/image.bz2`, output to `$TMPFILE`.  
  - First run logs to `$test_name.1.log`; second to `$test_name.2.log`.  
  - Output normalization: `head -n 1000 | tail -n +2` (drops first line, caps length).  
  - Appends `Exit status is $?` to each log.  
  - Success path: `cmp -s` against both expect files, then `touch $test_name.ok`; else write unified diffs to `$test_name.failed`.
- **Dependencies:** Shell tools `bzip2`, `head`, `tail`, `cmp`, `diff`; harness-provided vars (`$FSCK`, `$test_dir`, `$TMPFILE`, `$test_name`, `$test_description`).
- **Integration role:** Regression test for journal recovery correctness and idempotence in `e2fsck`.
- **Risks:**  
  - Exact text matching is fragile across tool/version/output changes.  
  - `head|tail` truncation/line-skipping can mask unexpected preamble differences.  
  - Unquoted variables may break on paths with spaces.
- **Study notes:** The two-pass structure is the core assertion: “repair then clean recheck.”

