# Research: sources/base-system/e2fsprogs/tests/m_dasd_bs/expect.1

Source group: `group-001869-9aadddef198d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/m_dasd_bs/expect.1`

**Purpose**
- Golden expected output for a test case that creates and validates an ext filesystem on a simulated 2048-byte-sector device.
- Captures both creation-time messages and post-check metadata/layout (`mke2fs` + `e2fsck`/`dumpe2fs`-style reporting).

**Important symbols/configuration captured**
- Filesystem geometry:
  - `32768` blocks, block size `2048`, total size matches a `65536` KiB image.
  - `16384` inodes, `8192` inodes/group, `16384` blocks/group (2 groups total).
- Feature flags:
  - `ext_attr resize_inode dir_index filetype sparse_super`.
- Superblock placement:
  - Primary at block `0`, backup at `16384`.
- Reserved GDT blocks:
  - `31` in each group descriptor area.
- Health/check expectations:
  - Full 5-pass check succeeds, `Exit status is 0`, filesystem state `clean`.

**Dependencies**
- Depends on deterministic output from the test harness tools (`mke2fs`, checker/introspection tools).
- Coupled to formatting and exact numeric outputs, including group layout and free block/inode ranges.

**Integration role**
- Acts as regression oracle for `tests/m_dasd_bs`: verifies that sector-size override produces expected ext layout/statistics.
- Ensures large-sector handling does not silently alter block-group accounting or metadata placement.

**Risks**
- High brittleness to benign output format changes (progress lines, wording, spacing).
- Potential version sensitivity if defaults/features/layout heuristics change in e2fsprogs.
- Locale/environment differences could affect textual matching if harness is not normalized.

**Study notes**
- Cross-check with script values: FS size and sector size align with this exact geometry.
- The presence of 2 groups and backup superblock at group 1 boundary is a key correctness signal for this test.
- Reserved blocks (`1638`) reflect ~5% default reservation, useful sanity marker.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_dasd_bs/script`

**Purpose**
- Defines and runs the test scenario labeled “2048 byte sector devices”.

**Important symbols/configuration**
- `DESCRIPTION="2048 byte sector devices"`: human-readable test label.
- `FS_SIZE=65536`: target filesystem/image size (likely KiB in harness context).
- `MKE2FS_DEVICE_SECTSIZE=2048` + `export`: injects device sector-size override into `mke2fs` path.
- `. $cmd_dir/run_mke2fs`: sources shared runner logic to execute the actual test flow.
- `unset MKE2FS_DEVICE_SECTSIZE`: cleanup to avoid env leakage into subsequent tests.

**Dependencies**
- Requires `run_mke2fs` in `$cmd_dir` and whatever conventions it expects (`FS_SIZE`, `DESCRIPTION`, env vars).
- Relies on `mke2fs` honoring `MKE2FS_DEVICE_SECTSIZE`.

**Integration role**
- Minimal per-case wrapper around shared test infrastructure: supplies parameters, delegates execution, then restores environment.
- Drives generation of outputs that should match `expect.1`.

**Risks**
- Implicit contract with `run_mke2fs` is not visible here; variable semantics are external.
- If cleanup (`unset`) is removed/broken, later tests may inherit wrong sector-size assumptions.
- If sector-size override behavior changes upstream, this test may fail even when other paths pass.

**Study notes**
- This pattern (set vars → source shared runner → unset) indicates table-driven shell test design.
- The test specifically targets non-512-byte-sector behavior, so it is valuable for DASD/large-sector compatibility regression coverage.

