# Research: sources/base-system/e2fsprogs/tests/u_compound_rollback/script

Source group: `group-001964-603f5e437586`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/u_compound_rollback/script`

**Purpose**
- End-to-end regression test for `e2undo` rollback behavior across a **compound sequence** of filesystem mutations: `mke2fs` → `tune2fs` → `resize2fs` → `e2fsck`.
- Verifies that per-step undo logs (`-z`) can be applied in reverse order to restore exact prior disk-image states (validated by checksums).

**Important symbols / configuration**
- `test_description`: declares scenario: `e2undo with mke2fs/tune2fs/resize2fs/e2fsck -z`.
- Gating condition: runs only if `$RESIZE2FS_EXE` and `$E2UNDO_EXE` are executable.
- `TDB_FILE=${TMPDIR:-/tmp}/resize2fs-$(basename $TMPFILE).e2undo`: base path for undo logs (`.0`..`.3`).
- `OUT=$test_name.log`: consolidated test log.
- Filesystem image setup:
  - `dd ... count=512` creates 512 KiB zeroed image.
  - `mke2fs` options include `-O ^metadata_csum,64bit`, `-E lazy_itable_init=1`, block size `1024`, and undo log output `-z`.
- State tracking: `crc0..crc4` and rollback checks `crc3_2..crc0_2` via `$CRCSUM`.
- Pass condition compares pre/post rollback pairs:
  - `crc0 == crc0_2`, `crc1 == crc1_2`, `crc2 == crc2_2`, `crc3 == crc3_2`.

**Dependencies**
- External tools/vars expected from harness: `$MKE2FS`, `$TUNE2FS`, `$RESIZE2FS`, `$FSCK`, `$E2UNDO`, `$CRCSUM`, `$TMPFILE`, `$test_name`.
- Uses shell utilities: `dd`, `rm`, `ln`, `touch`, `basename`.
- Assumes undo-capable builds of e2fsprogs utilities (`-z` support).

**Integration role**
- Acts as a higher-value integration test (not unit test): validates interoperability of multiple ext4-manipulating tools with `e2undo` logs across sequential operations.
- Produces standard harness artifacts: `.ok` on success, `.failed` symlink on failure, detailed `.log`.

**Risks / edge cases**
- Relies on checksum equality of whole image; detects byte-level drift but not semantic FS correctness beyond that.
- If environment variables are misconfigured, failures may be opaque (tool paths and helper vars are implicit).
- `lazy_itable_init=1` can introduce timing/initialization behavior; script still treats image as deterministic by checksum.
- Skips entirely when executables are missing, potentially hiding coverage gaps in minimal builds.

**Study notes**
- Good reference for how e2fsprogs chains undo logs per command (`$TDB_FILE.N`) and replays them in strict reverse order.
- Demonstrates expected rollback contract: each undo file restores exactly the image state immediately before its generating command.
- Useful when debugging regressions in `-z` handling or cross-tool metadata transitions (`metadata_csum` toggling, resize, fsck directory optimization `-D`).

