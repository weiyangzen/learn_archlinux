# Research: sources/base-system/e2fsprogs/tests/u_revert_all_onefile/script

Source group: `group-001986-58c474a11d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_revert_all_onefile/script`

### Purpose
Validates that multiple ext4 metadata-changing operations can be recorded into a **single undo file** and fully reverted with `e2undo`.  
Flow: raw zeroed file → `mke2fs` (without `64bit`/`metadata_csum`) → `resize2fs -b` (enables 64bit) → `tune2fs -O metadata_csum` → `e2fsck -D` → one-shot rollback via `e2undo`.

### Important symbols and configuration
- `test_description`: scenario label.
- Guard: runs only if `$RESIZE2FS_EXE` and `$E2UNDO_EXE` are executable.
- `TDB_FILE`: undo path base (`${TMPDIR:-/tmp}/resize2fs-$(basename $TMPFILE).e2undo`), primarily uses `$TDB_FILE.0`.
- `OUT=$test_name.log`: consolidated test log.
- `CONF=$TMPFILE.conf`: custom `mke2fs` config defining `ext4h` fs type with hugefile settings.
- CRC checkpoints: `crc0..crc4`, then `crc0_2` after rollback.
- Feature checks via:
  - `dumpe2fs -h ... | grep 'Filesystem features:'`
  - assertions on presence/absence of `64bit` and `metadata_csum`.
- Consistency checks via `$FSCK -f -n` (non-destructive) and one `$FSCK -f -y -D -z ...` step that also appends to undo history.

### Dependencies
External tools/env vars:
- `$MKE2FS`, `$RESIZE2FS`, `$TUNE2FS`, `$FSCK`, `$E2UNDO`, `$DUMPE2FS`, `$CRCSUM`
- test harness vars: `$TMPFILE`, `$test_name`, `$RESIZE2FS_EXE`, `$E2UNDO_EXE`
- system utilities: `dd`, `grep`, `cat`, `rm`, `ln`, `touch`

### Integration role
Part of e2fsprogs undo/regression testing: stresses **cross-tool undo interoperability** (`mke2fs`, `resize2fs`, `tune2fs`, `e2fsck`) when all mutations are stored in one undo stream. It verifies both feature-state transitions and final byte-level restoration (`crc0 == crc0_2`).

### Risks / oddities
- Logging typo: after rollback it prints `$crc1_2` but variable set is `crc0_2`; this can mislead diagnostics.
- Strong assumption on post-rollback state: expects no recognizable filesystem features and expects `fsck -n` to fail, because rollback target is the pre-format zero-filled file.
- Uses plain `grep` on localized/format-sensitive `dumpe2fs` output; fragile if output format changes.
- Only `.0` undo file is actively used though cleanup removes `.0` and `.1`.

### Study notes
- Good example of undo chaining semantics: multiple writers append into one undo log.
- Demonstrates feature progression checks:
  1. after `mke2fs`: neither `64bit` nor `metadata_csum`
  2. after `resize2fs -b`: `64bit` yes, `metadata_csum` no
  3. after `tune2fs`: both yes
  4. after `e2undo`: back to raw image state
- The final pass criterion combines semantic success (`fail==0`) plus byte-level restoration (`crc` equality).

