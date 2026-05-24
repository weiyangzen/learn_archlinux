# Research: sources/base-system/e2fsprogs/tests/r_fixup_lastbg_big/expect

Source group: `group-001916-8a55563bab1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/r_fixup_lastbg_big/expect`

**Purpose**
- Golden output for regression test `r_fixup_lastbg_big`.
- Captures expected `mke2fs`/`dumpe2fs`/`resize2fs`/`e2fsck` behavior when expanding a 1k-block ext4 filesystem from 20000 to 40000 blocks, specifically around the former last block group metadata.

**Important symbols / configuration reflected**
- Initial FS geometry: `20000` 1k blocks, `1248` inodes.
- Focused block group: `Group 2` before and after manual metadata edits + resize.
- Post-resize transition:
  - Group 2 range changes from `16385-19999` to `16385-24576`.
  - New `Group 3` appears with backup superblock/GDT/reserved GDT blocks.
- Flags and counters are asserted textually (`INODE_UNINIT`, `ITABLE_ZEROED`, `BLOCK_UNINIT`, free blocks/inodes).
- Final consistency check expected clean: `e2fsck` passes all 5 passes; file/block usage line present.

**Dependencies**
- Implicitly depends on stable output format from ext4 utilities (`mke2fs`, `dumpe2fs`, `resize2fs`, `e2fsck`) after filtering.
- Paired directly with test `script` output comparison (`cmp`/`diff`).

**Integration role**
- Acts as authoritative oracle for pass/fail in this test directory.
- Any behavioral or output-format change in tools may require updating this file.

**Risks**
- Brittle to output wording/format drift (progress bars, group print formatting, counters).
- Subtle metadata expectations (group flags/checksums and free-space accounting) can fail across implementation changes even if filesystem is mostly healthy.

**Study notes**
- The key assertion is not just resize success; it is **correct block-group fixup at old last BG boundary** plus clean fsck afterward.
- Compare pre/post `Group 2` stanzas and appearance of `Group 3` to understand regression target.

---

### FILE: `sources/base-system/e2fsprogs/tests/r_fixup_lastbg_big/script`

**Purpose**
- Reproduces and validates a specific resize edge case: fixing up the last block group when filesystem growth crosses that boundary.

**Important symbols / configuration**
- `test_description`: `"fix up last bg when expanding beyond the last bg"`.
- Tool gates:
  - Requires executable `$RESIZE2FS_EXE` and `$DEBUGFS_EXE`; otherwise skips.
- Key vars:
  - `EXP` expected file, `OUT` log file, `E2FSCK=../e2fsck/e2fsck`.
- Filesystem creation:
  - `$MKE2FS -T ext4 -o Linux -b 1024 -F -U <fixed-uuid> $TMPFILE 20000`.
- Manual BG corruption/adjustment via `debugfs`:
  - `set_bg 2 itable_unused 0`
  - `set_bg 2 flags 0`
  - `set_bg 2 checksum 0xd318`
- Expansion trigger:
  - `dd ... seek=$((1024 * 40000)) conv=notrunc` enlarges backing image.
- Resize mode:
  - `RESIZE2FS_FORCE_ITABLE_INIT=1`
  - `unset RESIZE2FS_FORCE_LAZY_ITABLE_INIT`
  - `$RESIZE2FS_EXE -f -p $TMPFILE`
- Verification pipeline:
  - `dumpe2fs | grep -A10 '^Group 2:'` snapshots before/after.
  - `$E2FSCK -fy` for integrity.
  - `sed -f $cmd_dir/filter.sed` normalizes output.
  - `cmp -s $OUT $EXP` decides pass/fail and writes `.ok` or `.failed`.

**Dependencies**
- e2fsprogs binaries and test harness environment vars (`$MKE2FS`, `$DUMPE2FS`, `$DEBUGFS`, `$RESIZE2FS_EXE`, `$TMPFILE`, `$cmd_dir`, etc.).
- POSIX shell tools: `grep`, `dd`, `sed`, `cmp`, `diff`, `mv`, `touch`.
- Local expected file `expect` and shared filter script `filter.sed`.

**Integration role**
- Regression test node inside e2fsprogs test suite.
- Ensures future resize logic changes preserve correct metadata fixup semantics at block-group boundaries.

**Risks**
- Hardcoded checksum value (`0xd318`) and textual greps can be version-sensitive.
- Reliance on exact formatted output (even after filtering) makes it vulnerable to benign CLI output changes.
- Environment-variable-driven resize behavior means harness/env misconfiguration could hide or alter tested behavior.

**Study notes**
- Test intentionally mutates BG descriptor state before resize to force repair/fixup path.
- The meaningful verification is a combination of:
  - structural dump deltas (`dumpe2fs` group info),
  - successful forced resize with itable init,
  - final `e2fsck -fy` cleanliness,
  - exact oracle match after normalization.

