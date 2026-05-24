# Research: sources/base-system/e2fsprogs/tests/f_large_dir/is_slow_test

Source group: `group-001741-a672b681ddca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_large_dir/expect`
- **Purpose**: Golden output for the `f_large_dir` regression test. It encodes the expected `mke2fs`/`e2fsck` behavior when handling very large, indexed directories and link-count edge cases.
- **Important expectations/symbols**:
  - 1 KiB block FS creation with 128-byte inode warning (Y2038 limitation).
  - First `e2fsck -D` pass exits `0` after directory optimization.
  - Second `e2fsck -D` pass detects missing `DIR_NLINK` feature and repairs:
    - “Directory exceeds max links, but no DIR_NLINK feature in superblock. Fix? yes”
    - Inode 12 refcount correction (`65012 -> 1`)
  - Final exit status expected: `1` (fs modifications were needed).
- **Dependencies**: Coupled to exact tool output formatting from `mke2fs`/`e2fsck` and the test harness filter (`filter.sed`) that normalizes paths/noise.
- **Integration role**: Pass/fail oracle used via `cmp` against produced log.
- **Risks**:
  - Fragile against upstream message text/order changes.
  - Numeric values are tied to current geometry math in `script`; script tweaks can invalidate this file.
- **Study notes**: This test asserts both optimization behavior and corrective behavior around high link counts without `DIR_NLINK`.

---

### `sources/base-system/e2fsprogs/tests/f_large_dir/is_slow_test`
- **Purpose**: Marker file typically used by the test framework to classify slow tests.
- **Content status**: Empty file.
- **Dependencies/role**: Presence (not content) likely signals scheduling/selection logic (e.g., slow-test gating).
- **Risks**: If harness semantics change from presence-based to content-based, empty marker may stop working.
- **Study notes**: Confirm in top-level test runner how `is_slow_test` is consumed.

---

### `sources/base-system/e2fsprogs/tests/f_large_dir/name`
- **Purpose**: Human-readable test description string.
- **Value**: `optimize 3 level htree directories`.
- **Integration role**: Used in test reporting (`$test_description`) for status lines.
- **Risks**: Low; mostly metadata, but misleading text can confuse triage if behavior evolves.
- **Study notes**: Description emphasizes HTree depth optimization, matching `e2fsck -D` focus.

---

### `sources/base-system/e2fsprogs/tests/f_large_dir/script`
- **Purpose**: End-to-end construction and verification of a large ext4 directory scenario to exercise `e2fsck` directory optimization and high-link-count repair paths.
- **Important symbols/configuration**:
  - Tool vars: `MKE2FS`, `DEBUGFS`, `E2FSCK=../e2fsck/e2fsck`.
  - Geometry constants: `NAMELEN=255`, `BLOCKSZ=1024`, `INODESZ=128`, `DIRENT_SZ=8`.
  - Capacity math:
    - `DIRENT_PER_LEAF`, `INDEX_L1`, `INDEX_L2`, `DIRBLK`, `ENTRIES`.
    - Guard vs `EXT4_LINK_MAX=65000` to ensure threshold crossing.
  - FS sizing: `FSIZE` includes directory blocks + inode overhead + 25% slack.
  - FS features: `-O large_dir,uninit_bg`, inode count `-N`, inode size `-I 128`.
- **Execution flow**:
  - Create filesystem.
  - Seed `/foo` and enough subdirs to force indexed directory behavior.
  - Run first `e2fsck -yfD` (optimize).
  - Bulk-create entries via `debugfs`:
    - Below `EXT4_LINK_MAX + 10`: `mkdir` (directory links growth).
    - After threshold: hard links to `foofile` (`ln`) to continue scale without directory-link semantics.
  - Run second `e2fsck -yfD`, filter output, compare with `expect`.
- **Dependencies**:
  - e2fsprogs binaries (`mke2fs`, `debugfs`, `e2fsck`).
  - Harness env vars (`test_name`, `test_dir`, `cmd_dir`, `TMPFILE`).
  - `filter.sed` for deterministic output normalization.
- **Integration role**: Regression test guarding large-dir/htree optimization and `DIR_NLINK`-related consistency repair logic.
- **Risks**:
  - Performance-sensitive loop (potentially very long runtime), hence slow-test marker.
  - Assumes 1 KiB block and 128-byte inode behavior; future defaults/deprecations may shift output.
  - Tight coupling to interactive fix prompts (`Fix? yes`) and exact fsck diagnostics.
- **Study notes**:
  - The two-pass `e2fsck` pattern is intentional: first optimize, then validate deeper metadata/link-count consistency after massive mutation.
  - Threshold logic ensures reproduction of boundary conditions around ext4 link limits and large directory feature interactions.

