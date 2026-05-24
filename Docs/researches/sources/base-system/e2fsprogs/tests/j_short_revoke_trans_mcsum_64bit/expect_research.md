# Research: sources/base-system/e2fsprogs/tests/j_short_revoke_trans_mcsum_64bit/expect

Source group: `group-001856-de5809c03835`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/j_short_revoke_trans_mcsum_64bit/expect`

**Purpose**
- Golden output for a regression test validating journal recovery when a short transaction contains revoke records on an ext4 filesystem with `64bit` + `metadata_csum`.

**Important signals**
- Filesystem is created with `-b 4096` and journal size `4096 blocks`.
- First fsck pass succeeds (`Exit status is 0`), then journal is mutated via debugfs, then fsck still succeeds.
- Journal feature transition is explicit:
  - Before manipulation: `Journal features: (none)`
  - After manipulation: `journal_incompat_revoke journal_64bit journal_checksum_v3`
- `debugfs logdump -c` expects sequence:
  - tx 1 descriptor + commit
  - tx 2 revoke table + commit
  - journal end at next block (“No magic number…”)

**Integration role**
- Acts as strict oracle for `cmp` in test harness; validates both textual sequencing and final recoverability.

**Risks / fragility**
- Highly output-format sensitive (tool wording/order changes can break test despite semantic correctness).
- Depends on deterministic block/transaction ordering.

**Study notes**
- This file documents expected behavioral evidence of revoke-table handling under modern journal incompat flags, not just fsck exit code.

---

## FILE: `sources/base-system/e2fsprogs/tests/j_short_revoke_trans_mcsum_64bit/name`

**Purpose**
- Human-readable test description: “revoke trans nuking bmap 64bit,meta_csum”.

**Integration role**
- Used by harness for reporting (`$test_description`) in pass/fail lines.

**Study notes**
- Encodes the core intent: revoke transaction targeting bitmap blocks under `64bit` + metadata checksum configuration.

---

## FILE: `sources/base-system/e2fsprogs/tests/j_short_revoke_trans_mcsum_64bit/script`

**Purpose**
- End-to-end test driver:
  1. Create ext4 image with `64bit,has_journal,metadata_csum`.
  2. Run fsck baseline.
  3. Discover bitmap block numbers via `dumpe2fs`.
  4. Use `debugfs` journal ops (`jo/jw/jc`) to write and then revoke bitmap writes.
  5. Dump journal (`logdump -c`) and run fsck recovery check.
  6. Filter/normalize output and compare to `expect`.

**Important symbols/configuration**
- Binaries/env: `$MKE2FS`, `$FSCK`, `$DUMPE2FS`, `$DEBUGFS_EXE`/`$DEBUGFS`.
- FS config: `-b 4096 -O 64bit,has_journal,metadata_csum -T ext4`.
- fsck mode: `FSCK_OPT=-fy` and explicit `-N test_filesys`.
- Output normalization: `sed -f $cmd_dir/filter.sed -e "s;$TMPFILE;test.img;"`.
- Journal command script generated in `$TMPFILE.cmd`:
  - `jo -c`, `jw -b ... /dev/zero`, `jc`, `jo`, `jw -r ...`, `jc`.

**Dependencies**
- Requires executable `debugfs`; skips cleanly otherwise.
- Relies on shell tools: `grep`, `sed`, `tr`, `cmp`, `diff`, `gunzip` (if compressed expect exists).

**Integration role**
- Standard e2fsprogs test harness pattern: produce `$OUT`, compare to expected transcript, emit `.ok` or `.failed`.

**Risks / issues**
- Potential variable bug: in compressed-expect path, writes to `$EXP1` but sets `EXP=$test_name.tmp`; likely intended to gunzip to `$EXP` (or define `EXP1`).
- Parsing bitmap blocks from `dumpe2fs` text is brittle to output format changes.
- Comma-joined `bitmaps` includes trailing comma; behavior depends on debugfs tolerance.

**Study notes**
- Test focuses on correctness of journal revoke semantics under checksum/64bit journal feature set, verified through both log structure and successful post-recovery fsck.

