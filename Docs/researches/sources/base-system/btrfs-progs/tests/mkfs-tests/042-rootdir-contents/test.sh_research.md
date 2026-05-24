# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/042-rootdir-contents/test.sh

Source group: `group-001135-7e0385b2ca58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/042-rootdir-contents/test.sh`

### Purpose
Validates that `mkfs.btrfs --rootdir` preserves source directory contents exactly when creating a filesystem, including mixed file patterns (large file, sparse file, fsstress-generated tree). It then verifies integrity by comparing pre/post filesystem summaries.

### Important Symbols / Configuration
- `source "$TEST_TOP/common"`: imports test harness helpers/env (required for all `run_check*`, mount/dev helpers).
- Prerequisite gates:
  - `check_prereq mkfs.btrfs`, `btrfs`, `fssum`, `fsstress`
  - Kernel feature file check: `/sys/fs/btrfs/features/supported_sectorsizes`
- Temp/test setup:
  - `prepare_test_dev`, `setup_root_helper`
  - `tmp=$(_mktemp_dir mkfs-rootdir)`, source content under `"$tmp/rootdir"`
- Block size logic:
  - `blocksize=$(stat -f -c %S "$tmp")`
  - Requires this block size to appear in `supported_sectorsizes`; otherwise `_not_run`.
- Workload content creation:
  - Random 32 MiB file: `large`
  - 512 MiB sparse file with one written extent at `seek=128 MiB`: `sparse`
  - `fsstress -w -n 256` adds varied metadata/data operations
  - Baseline manifest/sum: `fssum -n -d -f -w "$tmp/fssum" "$tmp/rootdir"`
- `workload()` function:
  - `run_check_mkfs_test_dev -s $blocksize --rootdir "$tmp/rootdir" ...`
  - `btrfs check` on the new fs
  - Mount + `fssum -r "$tmp/fssum" "$TEST_MNT/"` to compare against baseline
- Runs twice with feature toggles:
  - `-O no-holes`
  - `-O ^no-holes`

### Dependencies
- Internal binaries: `$INTERNAL_BIN/fssum`, `$INTERNAL_BIN/fsstress`
- Test harness variables/helpers from `common`:
  - `run_check`, `run_check_mount_test_dev`, `run_check_umount_test_dev`, `run_check_mkfs_test_dev`, `_not_run`, etc.
- Requires root/sudo helper (`$SUDO_HELPER`) and a prepared block test device (`$TEST_DEV`, `$TEST_MNT`).

### Integration Role
Part of `mkfs-tests` regression coverage in `btrfs-progs`; specifically checks correctness of rootdir population path across filesystem feature variants (`no-holes` enabled/disabled), plus post-create structural validation (`btrfs check`).

### Risks / Edge Cases
- Environment-sensitive block size detection from temp FS may cause skips on kernels lacking matching sectorsize support.
- Heavy/randomized `fsstress` operations can increase runtime variability.
- Relies on sysfs feature exposure and internal test binaries; missing components convert to skip/fail.
- Uses `btrfs check` (potentially expensive) in each variant run.

### Study Notes
- This test is content-equivalence focused, not performance-focused.
- Sparse-file handling is explicitly exercised (important for rootdir copy semantics).
- Dual `no-holes` coverage suggests past/possible feature-dependent rootdir population differences.

