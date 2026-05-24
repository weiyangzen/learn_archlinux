# Research: sources/base-system/e2fsprogs/tests/f_dup_resize/expect.2

Source group: `group-001662-0363cd86ea52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_dup_resize/expect.1`

**Purpose**
- Golden output for the *first* `e2fsck` run where corruption is present and repairs are accepted.
- Verifies detection and remediation of blocks doubly claimed by the resize inode metadata and a regular file inode.

**Important symbols/configuration**
- Interactive repair prompts expected as `yes`:
  - `Resize inode not valid. Recreate?`
  - `Clone multiply-claimed blocks?`
  - block bitmap/free-block count fixes.
- Key diagnostics:
  - Multiply-claimed blocks `4--7` in inode `7` and inode `12`.
  - File identified as `/debugfs` (inode `#12`) sharing blocks with `<The group descriptor inode>` (`#7`).
- Expected terminal state:
  - `FILE SYSTEM WAS MODIFIED`
  - `Exit status is 1` (changes made).

**Dependencies**
- Depends on deterministic `e2fsck` messaging/order and fixed timestamps embedded in test setup.

**Integration role**
- Acts as phase-1 oracle in a two-pass test: first pass repairs; second pass should be clean (`expect.2`).

**Risks**
- Fragile against wording/order changes in `e2fsck` output.
- Locale/time-format sensitivity if test harness does not force stable environment.

**Study notes**
- This file encodes both semantic checks (specific corruption class found) and behavioral checks (repair path + nonzero status on modification).

---

## `sources/base-system/e2fsprogs/tests/f_dup_resize/expect.2`

**Purpose**
- Golden output for the *second* `e2fsck` run after repairs, confirming filesystem consistency.

**Important symbols/configuration**
- Only normal passes 1–5 appear; no repair prompts.
- Ends with:
  - filesystem usage summary (`12/2560 files`, `805/10240 blocks`)
  - `Exit status is 0` (clean).

**Dependencies**
- Relies on successful first-pass fixes from `expect.1` scenario.

**Integration role**
- Confirms idempotence/closure: once fixed, rerun should not modify or complain.

**Risks**
- Same output-fragility risk as `expect.1` for exact text matching.

**Study notes**
- Pairing `expect.1` + `expect.2` is effectively “repair then verify clean-state” regression coverage.

---

## `sources/base-system/e2fsprogs/tests/f_dup_resize/name`

**Purpose**
- Human-readable test description: `blocks claimed by the resize inode and another inode`.

**Important symbols/configuration**
- None beyond concise scenario labeling.

**Dependencies**
- Used by test framework metadata/reporting (test identification).

**Integration role**
- Documents intent of this test case in listings/logs.

**Risks**
- Low technical risk; drift risk if scenario changes but name string is not updated.

**Study notes**
- Name directly maps to the corruption mechanism exercised in `script` and validated by `expect.*`.

---

## `sources/base-system/e2fsprogs/tests/f_dup_resize/script`

**Purpose**
- Constructs a crafted ext filesystem image that forces duplicate block claims between resize-related metadata and a file, then runs `e2fsck` test flow.

**Important symbols/configuration**
- Guard/skip:
  - `if ! test -x $DEBUGFS_EXE ... skipped (no debugfs)`.
- Test data setup:
  - `SKIP_GUNZIP="true"`, `TEST_DATA="$test_name.tmp"`.
  - `dd if=$TEST_BITS ... bs=63k count=1 conv=sync` creates payload.
- Filesystem creation:
  - `$MKE2FS ... -O resize_inode ... 10240` enables resize inode feature.
- Corruption crafting via `debugfs -w`:
  - `freeb 4 4` and `freeb 8195 4` free specific ranges.
  - `write $TEST_DATA debugfs` creates `/debugfs` file likely reusing freed blocks.
  - `set_current_time` and `set_inode_field ... mtime` pin timestamps.
- Deterministic checker time:
  - `E2FSCK_TIME=1113200000` exported before `. $cmd_dir/run_e2fsck`.
- Cleanup:
  - remove temp data, unset env vars.

**Dependencies**
- External tools/vars from harness: `debugfs`, `mke2fs`, `run_e2fsck`, `$TEST_BITS`, `$TMPFILE`, `$cmd_dir`, etc.
- Assumes shell environment and e2fsprogs test framework conventions.

**Integration role**
- Producer of the exact conditions whose outputs are asserted in `expect.1` and `expect.2`.

**Risks**
- Block-number assumptions (`4..7`, `8195..`) are layout-sensitive and could break if mkfs defaults/feature behavior shifts.
- Heavy dependence on deterministic tool output and scripted timestamps.
- Silent redirection to `/dev/null` can hide setup failures unless harness catches exit codes.

**Study notes**
- Key mechanism: intentionally free critical blocks, then allocate them to `/debugfs`, creating controlled multiply-claimed blocks for `e2fsck` repair-path regression testing.

