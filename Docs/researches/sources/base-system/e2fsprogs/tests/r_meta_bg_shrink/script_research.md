# Research: sources/base-system/e2fsprogs/tests/r_meta_bg_shrink/script

Source group: `group-001918-2055a6442fd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/r_meta_bg_shrink/script`

### Purpose
Regression/integration test driver for **ext4 `meta_bg` shrink** behavior. It configures a filesystem with specific ext4 features, runs a shared resize test flow, and maps result codes to pass/skip/fail artifacts.

### Important Symbols / Configuration
- `test_description="meta_bg shrink"`: human-readable test label.
- Precheck:
  - Requires executable `$RESIZE2FS_EXE` and `$DEBUGFS_EXE`.
  - If missing, prints skipped message and `return 0`.
- Test config variables before sourcing harness:
  - `FEATURES="-t ext4 -O 64bit,meta_bg,^resize_inode -b 1024"`
  - `SIZE_1=1G` (initial size), `SIZE_2=48M` (target shrink size)
  - `LOG=$test_name.log`
  - `E2FSCK=../e2fsck/e2fsck`
  - `RESIZE2FS_OPTS=-f`
- `MKE2FS_FIRST_META_BG=2` exported only around test run to force first meta block group placement behavior.
- `. $cmd_dir/scripts/resize_test`: imports shared test logic.
- `RC=$?` handling:
  - `0` => success (`touch $test_name.ok`)
  - `111` => environment skip (`no large sparse files`, still touches `.ok`)
  - otherwise => failure (`ln $LOG $test_name.failed`)

### Dependencies
- External binaries: `resize2fs`, `debugfs`, and referenced `e2fsck`.
- Shared test harness script: `$cmd_dir/scripts/resize_test`.
- Shell environment variables from higher-level test framework (`$test_name`, `$cmd_dir`, `*_EXE` paths).

### Integration Role
Acts as a thin scenario wrapper over the common resize harness:
- Supplies ext4 feature matrix and shrink sizes for this specific case.
- Adds environment tweak (`MKE2FS_FIRST_META_BG`) to exercise metadata-group layout-sensitive behavior.
- Normalizes results into framework-expected marker files (`.ok`, `.failed`).

### Risks / Fragility
- Relies on implicit globals (`$test_name`, `$cmd_dir`) and harness contract; hard to run standalone.
- Skip-on-`RC=111` is encoded by convention; meaning depends on `resize_test` implementation.
- Uses hardlinked failure artifact (`ln $LOG ...`); may fail if log missing or filesystem/link semantics differ.
- Low block size (`1024`) + aggressive shrink (`1G` -> `48M`) can be environment-sensitive.

### Study Notes
- To fully understand behavior, inspect `$cmd_dir/scripts/resize_test` for:
  - exact resize/e2fsck sequence,
  - return code semantics (especially `111`),
  - how `FEATURES` and `MKE2FS_FIRST_META_BG` are consumed.
- This script is intentionally minimal: almost all logic is delegated; key value is scenario parameterization.

