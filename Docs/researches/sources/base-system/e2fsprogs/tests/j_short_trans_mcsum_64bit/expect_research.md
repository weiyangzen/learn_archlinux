# Research: sources/base-system/e2fsprogs/tests/j_short_trans_mcsum_64bit/expect

Source group: `group-001859-8580cbd341de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/j_short_trans_mcsum_64bit/expect`
**Purpose**
- Golden output for a regression test that validates journal replay/fsck behavior after intentionally corrupting bitmap blocks on an ext4 image with `64bit` + `metadata_csum`.

**Important content / symbols**
- Confirms mkfs + initial fsck clean run (`Exit status is 0`).
- Captures journal feature transition:
  - before debugfs journal write: `Journal features: (none)`
  - after: `journal_64bit journal_checksum_v3`
- Verifies `debugfs logdump -c` sees a short transaction (`descriptor` then `commit`, then end).
- Confirms recovery fsck detects bitmap/inode bitmap/padding issues, auto-fixes with `-fy`, and exits `1` with “FILE SYSTEM WAS MODIFIED”.

**Dependencies**
- Output shape depends on `mke2fs`, `dumpe2fs`, `debugfs`, `e2fsck` versions and formatting.
- Filtering (from test harness) must normalize volatile lines enough for stable compare.

**Integration role**
- Acts as strict oracle for `script` via `cmp`; pass/fail is literal output match after `filter.sed`.

**Risks**
- Highly brittle to wording/order changes in e2fsprogs tools.
- Journal/logdump output differences across versions can cause false negatives.

**Study notes**
- Exit-code semantics are central: clean check `0`, modified-on-fix `1`.
- The expected “bitmap differences + fixes” is the core corruption/recovery assertion.

---

### FILE: `sources/base-system/e2fsprogs/tests/j_short_trans_mcsum_64bit/name`
**Purpose**
- Human-readable test description string for harness reporting.

**Important content / symbols**
- `trans nuking bitmaps 64bit,meta_csum` summarizes intent: transaction-based bitmap destruction under `64bit` + metadata checksums.

**Dependencies**
- Consumed by surrounding test framework (`$test_description`).

**Integration role**
- Appears in `ok/failed/skipped` status lines; helps classify failures quickly.

**Risks**
- Minimal technical risk; only clarity/diagnostics impact.

**Study notes**
- Name aligns with script behavior (`jw -b <bitmap blocks> /dev/zero`).

---

### FILE: `sources/base-system/e2fsprogs/tests/j_short_trans_mcsum_64bit/script`
**Purpose**
- End-to-end test driver:
  1. Build ext4 image with `64bit,has_journal,metadata_csum`.
  2. Run baseline fsck.
  3. Discover bitmap block numbers.
  4. Use debugfs journal ops to overwrite bitmap blocks via journal transaction.
  5. Dump journal and run fsck recovery pass.
  6. Normalize output and compare with expected log.

**Important symbols / configuration**
- Tool vars: `$MKE2FS`, `$FSCK`, `$DUMPE2FS`, `$DEBUGFS_EXE`/`$DEBUGFS`.
- FS geometry/options: `-b 4096`, `-O 64bit,has_journal,metadata_csum`, `131072` blocks.
- Fsck mode: `-fy -N test_filesys` (force fixes, naming label).
- Bitmap discovery pipeline:
  - `dumpe2fs | grep 'bitmap at' | sed ... | tr '\n' ','`
- Debugfs command file:
  - `jo -c` (open journal transaction)
  - `jw -b $bitmaps /dev/zero` (write zeroes to bitmap blocks)
  - `jc` (commit)
- Comparison flow: filtered output -> `cmp -s` against expect; on mismatch produce `.failed` diff.

**Dependencies**
- Requires executable `debugfs`; otherwise test is skipped.
- Requires harness vars/paths (`$test_name`, `$test_dir`, `$cmd_dir/filter.sed`, `$TMPFILE`, etc.).
- Uses POSIX shell utilities (`grep`, `sed`, `tr`, `gunzip`, `cmp`, `diff`).

**Integration role**
- Regression test in e2fsprogs suite for journal+checksum interactions when bitmap metadata is journal-corrupted.
- Produces `.ok` / `.failed` artifacts for harness aggregation.

**Risks / potential issues**
- `gunzip < ... > $EXP1` looks suspicious: `EXP1` is not set in this snippet; likely intended `$EXP`. Could break `.gz` expectation path.
- `FSCK_OPT=-fy` is set but not directly used later (may be vestigial or harness-driven).
- Parsing `dumpe2fs` text with `grep/sed` is format-sensitive.
- Trailing comma in `$bitmaps` may rely on permissive debugfs parsing.

**Study notes**
- The test intentionally causes a “filesystem modified” fsck outcome; failure is not corruption itself, but mismatch from expected recovery behavior/log shape.
- Good candidate to inspect alongside other `j_short_trans_*` tests for pattern and shared fragility.

