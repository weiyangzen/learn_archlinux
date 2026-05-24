# Research: sources/base-system/e2fsprogs/tests/m_extent_journal/expect.1

Source group: `group-001873-7b5ccb81c432`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/m_extent_journal/expect.1`

- **Purpose**: Golden expected output for a test that creates and inspects an ext filesystem with an internal journal and extents enabled.
- **Important symbols/config**:
  - Validates mkfs/fsck/dumpe2fs-visible geometry and metadata for a 64 MiB-ish layout (`65536` blocks at `1k` block size, `16384` inodes).
  - Confirms feature flags include `has_journal` and `extent` together.
  - Confirms journal sizing/location (`Journal inode: 8`, `4096` journal blocks, sequence/start fields).
  - Includes full per-group block/inode map expectations (groups `0..7`, backup superblocks at sparse-super locations).
- **Dependencies**:
  - Output format and semantics of `mke2fs`, `e2fsck`, and `dumpe2fs`.
  - Stable formatting assumptions (line content and ordering matter for expect-style comparisons).
- **Integration role**:
  - Acts as regression oracle for `tests/m_extent_journal/script`.
  - Detects behavioral or formatting changes in extents+journal creation and reporting paths.
- **Risks**:
  - Brittle against benign output drift across e2fsprogs versions/locales/build options.
  - Hard-coded counts/locations mean any allocator or default-policy change can fail test without functional break.
  - Contains terminal backspace artifacts around progress lines, which can vary by environment.
- **Study notes**:
  - Good reference for how ext4-like feature combinations are represented in legacy/ext tool output.
  - Useful for understanding reserved GDT placement and sparse backup superblock distribution in small test filesystems.

### FILE: `sources/base-system/e2fsprogs/tests/m_extent_journal/script`

- **Purpose**: Test driver setup for the “extent-mapped journal” case; configures mkfs options and invokes shared mkfs test harness.
- **Important symbols/config**:
  - `DESCRIPTION="extent-mapped journal"`: test label.
  - `FS_SIZE=65536`: filesystem size passed to harness.
  - `DUMPE2FS_IGNORE_80COL=1` (exported): normalizes dumpe2fs formatting behavior for deterministic comparison.
  - `MKE2FS_OPTS="-O extents -j"`: key feature combination under test (extents + journal).
  - `. $cmd_dir/run_mke2fs`: sources common runner that performs creation/check/output capture.
  - `unset DUMPE2FS_IGNORE_80COL`: cleanup to avoid leaking env to later tests.
- **Dependencies**:
  - Shared test infrastructure variable `cmd_dir` and script `run_mke2fs`.
  - e2fsprogs tooling underneath the harness.
- **Integration role**:
  - Parameter-only test case plugged into common mkfs test framework.
  - Produces output intended to match `expect.1`.
- **Risks**:
  - Relies on shell environment conventions (`cmd_dir` set, POSIX-compatible sourcing).
  - If `run_mke2fs` changes output pipeline, `expect.1` may desync.
  - Feature option spelling (`extents`) must remain accepted by target mke2fs version.
- **Study notes**:
  - Minimal, composable test pattern: set vars + source shared runner.
  - Environment toggles (`DUMPE2FS_IGNORE_80COL`) are critical for snapshot stability.

