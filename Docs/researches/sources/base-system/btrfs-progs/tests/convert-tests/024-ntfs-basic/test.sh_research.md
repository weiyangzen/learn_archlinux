# Research: sources/base-system/btrfs-progs/tests/convert-tests/024-ntfs-basic/test.sh

## Purpose
This shell test is a minimal conversion smoke test for `ntfs2btrfs` in the btrfs-progs convert test suite. It validates that an NTFS-formatted test device can be converted to Btrfs with baseline settings and one feature variant.

## Important symbols and configuration
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness functions and conversion helpers.
- `check_kernel_support_ntfs`: guard that skips execution when kernel NTFS support is unavailable.
- `_not_run "no NTFS support"`: standardized skip path used by the harness.
- `check_prereq btrfs-convert`: requires btrfs-progs conversion command integration.
- `check_global_prereq mkfs.ntfs` and `check_global_prereq ntfs2btrfs`: requires external/global binaries for formatting and conversion.
- `setup_root_helper` and `prepare_test_dev`: prepares privileged execution and disposable test block device.
- `for feature in '' 'block-group-tree'`: exercises default conversion and one explicit Btrfs feature.
- `convert_test ntfs "$feature" "ntfs 4k nodesize" 4096 mkfs.ntfs -s 4096`: executes conversion case with 4KiB NTFS sector/cluster size and 4KiB Btrfs node size.

## Dependencies
- Internal test framework: `common`, `common.convert`, and all functions exported from them.
- Toolchain binaries: `btrfs-convert`, `mkfs.ntfs`, `ntfs2btrfs`.
- Kernel/runtime capability: NTFS support needed for mounted/filesystem operations in this flow.
- Privilege path: root helper setup indicates privileged block-device operations.

## Integration role
- Located in `convert-tests`, this file acts as a baseline NTFS coverage point in the conversion matrix.
- It complements broader convert tests by focusing on a small, deterministic parameter space (single block size, two feature states).
- Ensures early detection of regressions in NTFS conversion plumbing before more complex scenarios run.

## Risks and edge cases
- Coverage is intentionally narrow: only one block size (4KiB) and one optional feature (`block-group-tree`) are tested.
- Behavior depends on host kernel support for NTFS; environments without support silently skip, reducing effective coverage.
- External dependency drift (`mkfs.ntfs`/`ntfs2btrfs` versions) can alter outcomes outside repo-controlled code.
- Root-helper and test-device setup failures can mask conversion logic issues with infrastructure errors.

## Study notes
- The test’s control flow is linear: capability gate -> prereq checks -> device prep -> two-case loop.
- `convert_test` likely encapsulates create/convert/verify lifecycle; deeper assertions are implemented in shared harness, not in this file.
- This script is best read together with `common.convert` to understand verification depth and pass/fail criteria.
