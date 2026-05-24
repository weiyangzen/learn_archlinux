# Research: sources/base-system/e2fsprogs/tests/f_itable_collision/expect.1

Source group: `group-001735-a0771702fceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_itable_collision/expect.1`

- **Purpose**: Golden output for the **first `e2fsck -fy` run** on a deliberately corrupted filesystem image.
- **Important symbols/configuration**:
  - Captures multi-pass fsck behavior: Pass 1 → 1B/1C/1D → Pass 2..5.
  - Includes deterministic timestamp artifact: file mod time shown as `Fri Jun 27 18:34:44 2014` and invalid block values like `2147483646`/`4294967295`.
  - Expects interactive repairs auto-answered via `-y` (`Fix? yes`, `Clear? yes`, clone multiply-claimed block, etc.).
- **Dependencies**:
  - Exact stderr/stdout wording from the tested `e2fsck` build.
  - Stable preprocessing in `script` (`tail -n +2`, exit-status append).
- **Integration role**:
  - Primary regression oracle proving fsck can recover from inode-table/extent collisions and reach a consistent post-repair state.
- **Risks**:
  - Very brittle to message text/order changes across e2fsprogs versions/locales.
  - Any variation in time handling or pass restart behavior breaks comparison.
- **Study notes**:
  - The log demonstrates a two-phase recovery: structural cleanup first, then extent invalidation cleanup after restart.
  - Final bitmap/free-count corrections confirm metadata reconciliation completed.

---

### `sources/base-system/e2fsprogs/tests/f_itable_collision/expect.2`

- **Purpose**: Golden output for the **second `e2fsck -fy` run** after repairs.
- **Important symbols/configuration**:
  - Clean 5-pass scan with no fixes, then filesystem summary and `Exit status is 0`.
- **Dependencies**:
  - Depends on first run having fully repaired the image.
- **Integration role**:
  - Idempotence check: verifies no residual corruption after initial repair.
- **Risks**:
  - Also fragile to output formatting changes.
- **Study notes**:
  - This file is the “stability proof” companion to `expect.1`: first run repairs, second run is clean.

---

### `sources/base-system/e2fsprogs/tests/f_itable_collision/image.gz`

- **Purpose**: Compressed seed filesystem containing crafted corruption for this test.
- **Important symbols/configuration**:
  - Binary gzip payload; not human-readable in provided chunk.
- **Dependencies**:
  - `gzip -d` in `script`; consumed by `e2fsck`.
- **Integration role**:
  - Reproducible fixture that triggers targeted collision/pathology.
- **Risks**:
  - Opaque binary fixture makes intent hard to audit without regeneration tooling.
  - Fixture drift/replacement would silently alter test semantics.
- **Study notes**:
  - Must be treated as canonical input artifact paired with `expect.*`; changes require re-baselining outputs.

---

### `sources/base-system/e2fsprogs/tests/f_itable_collision/name`

- **Purpose**: Short human-readable test description.
- **Important symbols/configuration**:
  - Text: `collision between IND/extent tree blocks and inode table`.
- **Dependencies**:
  - Consumed by surrounding test harness variables (`$test_description`) for status lines.
- **Integration role**:
  - Documents corruption class under test and appears in pass/fail reporting.
- **Risks**:
  - Abbreviated wording (`IND`) may be unclear to newcomers.
- **Study notes**:
  - Confirms scope: conflict between indirect/extent metadata blocks and inode table ownership.

---

### `sources/base-system/e2fsprogs/tests/f_itable_collision/script`

- **Purpose**: Executes the test workflow: decompress image, run fsck twice, compare logs to expected outputs.
- **Important symbols/configuration**:
  - `FSCK_OPT=-fy`: force check + auto-confirm fixes.
  - `E2FSCK_TIME=2147483646`: pins “current time” near 32-bit boundary to stabilize dtime-related output.
  - `tail -n +2`: strips first fsck output line before diffing.
  - `cmp -s` for exact-match validation; `diff -u` appended on failure.
- **Dependencies**:
  - External tools: `bash`, `gzip`, `tail`, `cmp`, `diff`.
  - Harness-provided vars/binaries: `$FSCK`, `$TMPFILE`, `$test_dir`, `$test_name`, `$test_description`.
  - Expected files: `expect.1`, `expect.2`, `image.gz`.
- **Integration role**:
  - Test driver and verdict producer (`.ok` or `.failed`) inside e2fsprogs test suite.
- **Risks**:
  - Exact-output matching is sensitive to upstream messaging changes.
  - Lack of shell quoting around variables could be fragile with unusual paths.
  - Relies on deterministic environment/time override; missing export would destabilize results.
- **Study notes**:
  - The script intentionally validates both **repair correctness** and **post-repair cleanliness** in one test.
  - Timestamp pinning is central to reproducibility for this specific corruption scenario.

