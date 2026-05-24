# Research: sources/base-system/e2fsprogs/tests/u_revert_64bitmcsum_onefile/script

Source group: `group-001985-c38522177d66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_revert_64bitmcsum_onefile/script`

**Purpose**
- Regression/integration test for ext4 feature transitions and undo behavior.
- Verifies that one undo log (`$TDB_FILE.1`) can capture and revert a chain of mutations (`resize2fs` -> `tune2fs` -> `e2fsck`) and that a separate `mke2fs` undo log can restore the raw pre-filesystem image.

**Important symbols and configuration**
- `test_description`: `"convert fs to 64bit,mcsum and revert undo file"`.
- Guard: runs only if `$RESIZE2FS_EXE` and `$E2UNDO_EXE` are executable.
- Key files:
  - `$TMPFILE`: test disk image.
  - `$TDB_FILE.0`: undo log for `mke2fs`.
  - `$TDB_FILE.1`: shared undo log for later tools.
  - `$OUT`: per-test log.
  - `$CONF`: temporary `mke2fs` config defining custom fs type `ext4h`.
- `ext4h` config intentionally starts without `metadata_csum` and `64bit`; includes many ext4 features, 4K blocks, 256-byte inodes, hugefile generation knobs.
- Uses CRC snapshots (`crc0..crc4`, `crc0_2`, `crc1_2`) via `$CRCSUM` to validate byte-level rollback, not just feature flags.

**Dependencies**
- External tools/env from harness: `dd`, `$CRCSUM`, `$MKE2FS`, `$DUMPE2FS`, `$FSCK` (`e2fsck`), `$RESIZE2FS`, `$TUNE2FS`, `$E2UNDO`.
- Relies on ext filesystem feature reporting from `dumpe2fs -h` and validity checks from `e2fsck -f -n`.

**Integration role**
- Sits in e2fsprogs test suite as an end-to-end undo-path test across multiple mutating utilities.
- Confirms expected feature state transitions:
  - after `mke2fs`: no `64bit`, no `metadata_csum`
  - after `resize2fs -b`: `64bit` enabled, `metadata_csum` still off
  - after `tune2fs -O metadata_csum`: both enabled
  - after `e2fsck -D`: both remain enabled
  - after `e2undo $TDB_FILE.1`: back to post-`mke2fs` state
  - after `e2undo $TDB_FILE.0`: back to non-filesystem zeroed image

**Risks / fragility**
- Feature checks depend on `grep` text matching from `dumpe2fs` output format.
- Test assumes deterministic enough image content for CRC equality across undo cycles.
- `lazy_itable_init=1` and fsck/tune/resize side effects could be sensitive to tool/version behavior.
- Final expectation intentionally requires fsck failure on raw image (`&& fail=1`), which is correct but easy to misread.

**Study notes**
- The script validates two levels of rollback:
  - transactional rollback of multiple operations into one undo file (`.1`)
  - full rollback of initial filesystem creation (`.0`).
- Good reference for how e2fsprogs tools share undo logging across successive mutators.
- `fail` is accumulated; `.ok`/`.failed` sentinel files integrate with broader harness result collection.

