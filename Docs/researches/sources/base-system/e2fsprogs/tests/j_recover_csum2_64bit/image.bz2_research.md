# Research: sources/base-system/e2fsprogs/tests/j_recover_csum2_64bit/image.bz2

Source group: `group-001852-3d4b25cf4a60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_64bit/expect.1`
- **Purpose:** Golden output for the first `fsck` pass on a crafted ext filesystem image with a 64-bit journal checksum v2 scenario.
- **Important symbols/config:** Encodes expected recovery flow: journal replay, full Pass 1–5, bitmap/inode fixes accepted (`Fix? yes`), filesystem modified, and final usage summary.
- **Dependencies:** Coupled to `script` output shaping (`head/tail`, stderr+stdout capture, appended exit status line) and to exact `e2fsck` messaging format.
- **Integration role:** Regression oracle proving first run performs repairs and exits `0`.
- **Risks:** Highly brittle to wording/order changes in `e2fsck`, localization, or output formatting updates.
- **Study notes:** Key behavioral invariant is “first run modifies filesystem and repairs metadata,” not just pass completion.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_64bit/expect.2`
- **Purpose:** Golden output for the second `fsck` pass after repairs.
- **Important symbols/config:** Pass 1–5 only, no “recovering journal” or fix prompts, same final file/block counts, exit `0`.
- **Dependencies:** Same capture pipeline as first run; assumes deterministic post-repair clean state.
- **Integration role:** Verifies idempotence/cleanliness: second run should be non-modifying.
- **Risks:** Can fail if first run behavior changes, or if counters/messages vary across builds/platforms.
- **Study notes:** This file is the “stability check” complement to `expect.1`’s “repair check.”

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_64bit/image.bz2`
- **Purpose:** Compressed test filesystem image used as input corpus.
- **Important symbols/config:** Stored as bzip2; decompressed into `$TMPFILE` before both `fsck` invocations.
- **Dependencies:** Requires `bzip2 -d` and test harness-provided paths/vars.
- **Integration role:** Provides reproducible on-disk state that triggers the specific journal checksum recovery path.
- **Risks:** Opaque binary fixture; hard to review semantically, vulnerable to accidental corruption, and large-diff churn is low-visibility.
- **Study notes:** Treat as canonical fixture artifact; any replacement requires regenerating/validating both expect files.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_64bit/name`
- **Purpose:** Human-readable test description string.
- **Important symbols/config:** `recover 64-bit journal checksum v2`.
- **Dependencies:** Consumed by surrounding test harness/reporting conventions.
- **Integration role:** Labels this case in aggregate test output and artifacts.
- **Risks:** Minimal; misleading wording could confuse triage.
- **Study notes:** Confirms test intent maps to ext4 journal checksum v2 + 64-bit feature interaction.

## `sources/base-system/e2fsprogs/tests/j_recover_csum2_64bit/script`
- **Purpose:** Test driver that decompresses fixture, runs `fsck` twice, and compares logs to expected outputs.
- **Important symbols/config:**
  - `FSCK_OPT=-fy` forces checks/auto-fix.
  - `IMAGE=$test_dir/image.bz2`, `TMPFILE` from harness.
  - `$FSCK ... -N test_filesys $TMPFILE` with `2>&1 | head -n 1000 | tail -n +2` normalizes captured output.
  - Appends `Exit status is $?` to each log.
  - Uses `cmp -s` for pass/fail, `diff -u` for diagnostics.
- **Dependencies:** External tools `bzip2`, `head`, `tail`, `cmp`, `diff`; harness vars (`test_dir`, `test_name`, `test_description`, `TMPFILE`, `FSCK`).
- **Integration role:** Encodes two-phase regression contract: first run repairs, second run clean; emits `.ok`/`.failed` markers for harness consumption.
- **Risks:** Output truncation (`head -n 1000`) may hide long-output regressions; line-stripping (`tail -n +2`) assumes a stable first line to drop; strict text matching is fragile across version/output changes.
- **Study notes:** Most semantics are in output comparison rather than exit code alone; this is behavior-locking, not just success/failure smoke testing.

