# Research: sources/base-system/e2fsprogs/tests/f_ea_value_crash/expect.2

Source group: `group-001677-c9883fee51a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_value_crash/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run against this corrupted fixture.
- **Important symbols/configuration:** `Pass 1..5`; `INLINE_DATA_FL`; `extended attribute ... corrupt (allocation collision)`; interactive repair decisions (`Truncate? yes`, `Clear? yes`); `FILE SYSTEM WAS MODIFIED`; `Exit status is 1`.
- **Dependencies:** Consumed by `tests/run_e2fsck` (via default `f_script`) and compared with `cmp`/`diff`; generated output is normalized through `tests/filter.sed`; locale pinned to `LC_ALL=C` in `test_config`.
- **Integration role:** Asserts that first-pass fsck both detects and repairs EA-related corruption in this image, and returns “errors corrected” status.
- **Risks:** Fragile to `e2fsck` message text/order changes; any behavioral change in repair prompts/options (`-yf` defaults) can fail the test even if functionally acceptable.
- **Study notes:** Core defect pattern here is inode inline-data/xattr inconsistency and EA allocation collisions (inodes 12 and 13).

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_value_crash/expect.2`
- **Purpose:** Golden output for the second `e2fsck` run after repairs.
- **Important symbols/configuration:** Only pass banners and final summary remain; no repair prompts; `Exit status is 0`.
- **Dependencies:** Same harness path as `expect.1` (`run_e2fsck` second invocation with `SECOND_FSCK_OPT=-yf` by default).
- **Integration role:** Verifies post-repair idempotence/cleanliness: second run should find no remaining inconsistencies.
- **Risks:** Sensitive to output formatting and summary-line changes; does not inspect internal metadata directly, only CLI-visible consistency.
- **Study notes:** Together with `expect.1`, it encodes the canonical two-pass contract described in `tests/README` (first run fixes, second run clean).

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_value_crash/image.gz`
- **Purpose:** Compressed filesystem fixture that reproduces the EA-value conflict crash/corruption scenario.
- **Important symbols/configuration:** Gzip payload expands to `2097152` bytes; `file` identifies uncompressed data as Linux ext2-family filesystem with `extents`, `64bit`, `large files`, `huge files`.
- **Dependencies:** Default input `IMAGE=$test_dir/image.gz` in `run_e2fsck`; decompressed via `gunzip` into test temp file before fsck.
- **Integration role:** Primary repro artifact driving both expected-output checks (`expect.1`, `expect.2`).
- **Risks:** Binary fixture is opaque in review/diff workflows; small fsck implementation changes can alter diagnostics against same image; corruption intent is implicit unless paired with `name`/expects.
- **Study notes:** This file is the only source of on-disk state; no local per-test `script` exists, so default fsck flow is used unchanged.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_value_crash/name`
- **Purpose:** Human-readable one-line description shown by test runner.
- **Important symbols/configuration:** Text: `extended attribute value conflicts with key`.
- **Dependencies:** Read by `tests/test_one.in` (`test_description=\`cat $test_dir/name\``).
- **Integration role:** Labels test reports (`ok`/`failed`) and documents intent of the binary fixture.
- **Risks:** If description drifts from actual fixture behavior, triage clarity degrades.
- **Study notes:** Confirms this test’s thematic focus is xattr value/key conflict handling rather than generic corruption.

