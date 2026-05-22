# Research: `sources/base-system/btrfs-progs/tests/convert-tests/003-ext4-basic/test.sh`

## Purpose
This shell test validates `btrfs-convert` behavior when converting basic ext4 filesystems to Btrfs across several Btrfs node sizes. It is part of the `btrfs-progs` convert test suite and focuses on default conversion flow plus one explicit feature toggle.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: loads shared test harness utilities and environment setup.
- `source "$TEST_TOP/common.convert"`: loads conversion-specific helpers such as `convert_test`.
- `check_prereq btrfs-convert`: ensures `btrfs-convert` is available before running.
- `check_global_prereq mke2fs`: ensures ext4 image creation tool is available.
- `setup_root_helper`: prepares privilege escalation plumbing required for block-device-level tests.
- `prepare_test_dev`: provisions/reset test device target used by conversion runs.
- `check_kernel_support_acl`: gates execution on ACL-capable kernel support expected by ext4 setup/conversion path.
- Loop features:
  - `''` (default feature set)
  - `'block-group-tree'` (explicit Btrfs feature mode under test)
- `convert_test` invocations:
  - Source FS: `ext4`
  - Labels: `"ext4 4k nodesize"`, `"ext4 16k nodesize"`, `"ext4 64k nodesize"`
  - Target Btrfs node sizes: `4096`, `16384`, `65536`
  - Source mkfs command each time: `mke2fs -t ext4 -b 4096`

## Dependencies
- Runtime tools: `btrfs-convert`, `mke2fs`.
- Test framework internals from `common` and `common.convert`.
- Kernel capability: ACL support check must pass.
- Privileged/device-test environment from harness (`setup_root_helper`, `prepare_test_dev`).

## Integration Role
- Lives in `tests/convert-tests/003-ext4-basic`, indicating an early/basic scenario in the conversion matrix.
- Complements other convert tests by isolating ext4 baseline behavior and node-size permutations without hardware-specific or multi-device conditions.
- Acts as a regression guard for feature-flag compatibility (`block-group-tree`) against standard ext4 input.

## Risks And Edge Cases
- Environment fragility: failures may reflect missing privileges/tools/device setup rather than conversion defects.
- Coverage gap: ext4 source block size is fixed at `4k`; non-4k ext4 source formats are not exercised here.
- Feature breadth is narrow (`''` and `block-group-tree` only), so newer Btrfs feature interactions may be untested by this case.
- Large node size (`64k`) may reveal platform-specific behavior depending on kernel/build constraints.

## Study Notes
- File type: ASCII Bash script, executable.
- File size observed: `589` bytes.
- The script intentionally keeps matrix size small while probing key conversion dimensions: input ext4 baseline + Btrfs node-size variability + single feature toggle.
