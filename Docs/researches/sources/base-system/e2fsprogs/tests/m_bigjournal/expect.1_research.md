# Research: sources/base-system/e2fsprogs/tests/m_bigjournal/expect.1

Source group: `group-001868-f0b5e6e12b21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/m_bigjournal/expect.1`

**Purpose**
- Golden expected output for the `m_bigjournal` test case, capturing successful `e2fsck` pass output and detailed `dumpe2fs` metadata for an ext4 filesystem with a very large journal.

**Important symbols/configuration**
- Confirms ext4 feature set includes journaling/extents/flex_bg/uninit_bg.
- Key invariants:
  - `Exit status is 0`
  - `Total journal size: 5000M`
  - `Total journal blocks: 1280000`
  - `Block size: 4096`
  - `Flex block group size: 512`
  - `Inodes per group: 16` (very sparse inode layout)
- Records full block-group map (0–83), including `INODE_UNINIT`/`BLOCK_UNINIT` flags and sparse backup superblock placements.

**Dependencies**
- Depends on deterministic formatting/content from tools producing this output (`e2fsck`/`dumpe2fs`) and on test setup matching script parameters.
- Likely consumed by harness diff/compare logic against actual command output.

**Integration role**
- Acts as the regression oracle for “journal >4GB works and is reported correctly.”
- Validates both correctness (`e2fsck` clean) and metadata reporting (journal sizing, group summaries, feature flags).

**Risks**
- High brittleness to output-format churn (field order/spacing/new lines).
- Sensitive to mkfs/dumpe2fs behavior changes across versions.
- Huge static fixture is hard to review; subtle meaningful deltas can be lost in noise.

**Study notes**
- The group layout shows large contiguous allocation pressure consistent with a massive internal journal.
- `INODE_UNINIT/BLOCK_UNINIT` coverage demonstrates lazy init behavior being preserved in expected output.
- Sparse superblock backups appear only in selected groups, matching sparse-super behavior.

---

### `sources/base-system/e2fsprogs/tests/m_bigjournal/script`

**Purpose**
- Test driver script that constructs the filesystem under test for the “journal over 4GB in size” scenario.

**Important symbols/configuration**
- `DESCRIPTION="journal over 4GB in size"`
- `FS_SIZE=11000000` (with 4K blocks, this is ~44GB image size)
- `DUMPE2FS_IGNORE_80COL=1` exported to stabilize output wrapping.
- `MKE2FS_OPTS="-t ext4 -G 512 -N 1280 -J size=5000 -q -E lazy_journal_init,lazy_itable_init,nodiscard"`
  - Forces ext4, large flex_bg, low inode count, 5GB journal, lazy init, and no discard.
- OS guard:
  - Skip on `Darwin` or `GNU` with message and `return 0`.
- Sources helper: `. $cmd_dir/run_mke2fs`
- Cleans env afterward: `unset DUMPE2FS_IGNORE_80COL`

**Dependencies**
- Shell environment variables from harness (`test_name`, `cmd_dir`).
- `uname`, `mke2fs` path/tooling via `run_mke2fs`.
- Downstream checks rely on resulting image matching `expect.1`.

**Integration role**
- Canonical setup for generating the exact filesystem topology/metadata validated in `expect.1`.
- Encodes portability and resource constraints via platform skip logic.

**Risks**
- Very resource-heavy test (~44GB filesystem construction) can be slow or impractical in constrained CI.
- Platform check is narrow (`Darwin`/`GNU` only); other environments may still fail due resource limits.
- Determinism depends on tool version behavior despite wrapper env controls.

**Study notes**
- `DUMPE2FS_IGNORE_80COL` is specifically about making textual output stable for golden-file diffing.
- Combination of huge journal + lazy init is the core stress condition this test is targeting.

