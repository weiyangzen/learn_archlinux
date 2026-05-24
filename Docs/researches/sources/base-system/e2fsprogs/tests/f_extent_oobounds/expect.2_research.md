# Research: sources/base-system/e2fsprogs/tests/f_extent_oobounds/expect.2

Source group: `group-001696-5ed93b1d944b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_extent_oobounds/expect.1`

**Purpose**
- Golden output for the **first `e2fsck` run** on a deliberately corrupted ext4 image.
- Verifies that out-of-bounds extent damage is detected and repaired, and that resulting metadata/accounting fixes are reported.

**Important symbols / configuration in output**
- `Inode 12, end of extent exceeds allowed value` with extent tuple `(logical 15, physical 200, len 30)`.
- Repair prompts and answers are expected as `yes`:
  - clear bad extent
  - optimize narrower extent tree
  - fix `i_blocks` mismatch (`154 -> 94`)
  - fix block bitmap and free-block counters
- Expected final state:
  - `***** FILE SYSTEM WAS MODIFIED *****`
  - `Exit status is 1` (fsck found/fixed issues).

**Dependencies**
- Depends on deterministic prompt/answer flow from `run_e2fsck` harness and stable fsck message text.
- Coupled to ext4 extent-checking and pass sequencing in `e2fsck`.

**Integration role**
- Acts as regression oracle that first pass must be corrective, not clean.
- Paired with `expect.2` to validate two-phase behavior: fix first, clean second.

**Risks**
- Highly text-fragile: minor wording/punctuation changes in `e2fsck` can fail test.
- Potential sensitivity to locale or formatting differences.

**Study notes**
- Key assertion is not just error detection; it also checks downstream consistency repairs (bitmap/group/super free counts).


## `sources/base-system/e2fsprogs/tests/f_extent_oobounds/expect.2`

**Purpose**
- Golden output for the **second `e2fsck` run** after repairs from run 1.
- Confirms filesystem is now clean and no further fixes are needed.

**Important symbols / configuration in output**
- Only pass headers and final usage line.
- No modification banner.
- `Exit status is 0`.

**Dependencies**
- Depends on first-run fixes being fully applied.
- Uses same fsck reporting format expectations as `expect.1`.

**Integration role**
- Validates idempotence/post-repair stability: rerun should be clean.

**Risks**
- Same output brittleness risk as `expect.1` (message-format drift).

**Study notes**
- The pair `expect.1` + `expect.2` encodes a strong before/after invariant for this corruption class.


## `sources/base-system/e2fsprogs/tests/f_extent_oobounds/script`

**Purpose**
- Constructs a synthetic ext4 image, injects extent corruption via `debugfs`, then runs `e2fsck` test harness against it.

**Important symbols / configuration**
- Gate: skip if `DEBUGFS_EXE` is not executable.
- Test image setup:
  - `dd ... count=256` (256 KiB file)
  - `mke2fs -t ext4`
- Corruption crafting via `debugfs`:
  - block allocation edits: `setb 100/130/200`
  - manual extent tree edits (`extent_open`, `insert_node`, `split`, `replace_node 15 30 200`)
  - inode/accounting tampering:
    - `i_size 61400`
    - `i_blocks 154`
    - bg/super free block counts forced to `156`
- Harness call: `. $cmd_dir/run_e2fsck`
- Cleanup/unset: removes temp data and unsets `E2FSCK_TIME`, `TEST_DATA`.

**Dependencies**
- External tools/env: `dd`, `mke2fs`, `debugfs`, and the local `run_e2fsck` helper.
- Relies on shell variables (`TMPFILE`, `MKE2FS`, `DEBUGFS`, `cmd_dir`, etc.) being pre-provided by the test framework.

**Integration role**
- Source of truth for reproducing this exact out-of-bounds extent scenario.
- Drives generation of outputs matched by `expect.1` and `expect.2`.

**Risks**
- Deeply coupled to `debugfs` command semantics and extent internals; implementation changes may require script updates.
- Silent redirection to `/dev/null` reduces observability when failures occur.
- Small-image/block-count assumptions may be architecture/config sensitive if defaults shift.

**Study notes**
- This is a targeted integrity test: it intentionally desynchronizes extent mapping and free-space metadata, then checks whether `e2fsck` repairs both logical extent structure and allocator accounting.

