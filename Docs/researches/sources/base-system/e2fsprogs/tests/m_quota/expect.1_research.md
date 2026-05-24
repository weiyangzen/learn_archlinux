# Research: sources/base-system/e2fsprogs/tests/m_quota/expect.1

Source group: `group-001887-964abd599f36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/m_quota/expect.1`

**Purpose**
- Golden expected output for the `m_quota` test case validating that a filesystem created by `mke2fs` includes quota-related features and metadata.

**Important symbols / configuration captured**
- Confirms filesystem features include `quota` and `project` (also `ext_attr`, `resize_inode`, `dir_index`, `filetype`, `sparse_super`).
- Verifies specific quota inode assignments:
  - `User quota inode: 3`
  - `Group quota inode: 4`
  - `Project quota inode: 12`
- Encodes expected FS geometry for this test setup:
  - `131072` 1k blocks, `32768` inodes, block size `1024`, inode size `256`.
- Includes successful `e2fsck` pass sequence and `Exit status is 0`.
- Includes full `dumpe2fs`-style group/block layout details.

**Dependencies**
- Depends on deterministic output format from `mke2fs`, `e2fsck`, and `dumpe2fs` in this test harness.
- Indirectly tied to environment knob `DUMPE2FS_IGNORE_80COL` (set in companion script) to stabilize line wrapping.

**Integration role**
- Acts as the reference artifact compared against real command output from the test script/harness (`run_mke2fs`).
- Ensures mkfs quota feature enablement is not only set as a flag but reflected in on-disk metadata and reported structures.

**Risks**
- High brittleness: exact numeric/layout output can shift with upstream defaults, feature ordering, formatting, or tool version changes.
- Feature list/order and block group reporting are especially sensitive to tooling or platform changes.

**Study notes**
- This file is effectively a regression contract for both feature flags and low-level ext filesystem layout side effects.
- Quota validation here is metadata-oriented (feature bits + special inodes), not runtime mount/quota enforcement behavior.

---

## `sources/base-system/e2fsprogs/tests/m_quota/script`

**Purpose**
- Defines and runs the `m_quota` mkfs test: create a filesystem with quota/project features and compare against expected output.

**Important symbols / configuration**
- `DESCRIPTION="enable quota feature on mkfs"`: human-readable test intent.
- `FS_SIZE=131072`: matches expected filesystem size in `expect.1`.
- `MKE2FS_OPTS="-O quota,project -I 256"`:
  - Enables quota + project features.
  - Forces inode size `256`.
- `if [ "$QUOTA" != "y" ]; then ... skipped`: gate to skip test when quota support is unavailable/disabled.
- `DUMPE2FS_IGNORE_80COL=1` (exported temporarily): normalizes `dumpe2fs` formatting for stable comparisons.
- `. $cmd_dir/run_mke2fs`: sources shared test runner logic that executes mkfs/check/report flow.

**Dependencies**
- Shell test framework variables and helpers: `QUOTA`, `test_name`, `cmd_dir`, `run_mke2fs`.
- External e2fsprogs tools invoked by shared runner (`mke2fs`, likely `e2fsck`, `dumpe2fs`).

**Integration role**
- Parameterization layer for a shared test harness: this script sets knobs, then delegates execution to `run_mke2fs`.
- Pairs with `expect.1` as input/output contract for regression testing.

**Risks**
- Behavior depends on externally set `QUOTA`; misconfigured environment causes silent skip instead of coverage.
- `run_mke2fs` sourcing means hidden coupling: changes there can alter this test without edits in this file.
- Output stability relies on formatting controls (`DUMPE2FS_IGNORE_80COL`) and tool-version consistency.

**Study notes**
- Minimal script by design: most logic is centralized in shared harness; this file’s primary value is test-specific config and skip policy.
- Good entry point for understanding how quota-related mkfs tests are parameterized across e2fsprogs test suite.

