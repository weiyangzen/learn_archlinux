# Research: sources/base-system/btrfs-progs/tests/misc-tests/022-filesystem-du-on-empty-subvol/test.sh

## Purpose
This shell test validates that `btrfs filesystem du` handles empty subvolumes safely, especially when querying a snapshot containing an empty nested subvolume (inode edge case noted in file header: `ino == 2`). It is a regression-style misc test for Btrfs CLI behavior.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: skips/fails early if required tools are unavailable.
- `setup_root_helper`, `prepare_test_dev`: establishes privileged execution and disposable test block device.
- `run_check_*` wrappers: standardized assertion/error handling around commands.
- `TEST_MNT`, `TOP`, `SUDO_HELPER`: harness-provided paths/privilege abstraction.

## Execution Flow
1. Initialize test device and mount it via harness helpers.
2. Create subvolume layout:
   - `test1`
   - `test1/test2` (empty nested subvolume)
3. Create snapshot `test1-snap` from `test1`.
4. Run `btrfs filesystem du -s test1` (sanity run).
5. Run `btrfs filesystem du -s test1-snap` and assert output does **not** match `ERROR:.*ioctl`.
6. Unmount test device.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `grep`, `/bin/bash`.
- Internal harness: `common` library loaded from `$TEST_TOP/common`; helper functions and env vars are mandatory.
- Runtime requirement: privilege escalation path through `$SUDO_HELPER`.

## Integration Role
- Lives under `tests/misc-tests`, indicating targeted behavior coverage beyond core happy-path functionality.
- Protects against regressions in CLI ioctl handling for snapshot/subvolume accounting (`filesystem du`).
- Contributes to CI confidence that empty-subvolume metadata does not trigger fatal/user-visible ioctl errors.

## Risks / Fragility
- Output-coupled assertion (`grep -q "ERROR:.*ioctl"`) is sensitive to message format changes.
- Detects one error signature only; other failure modes may pass undetected.
- Requires functional loop/device test environment; infra issues can appear as test failures unrelated to logic.

## Study Notes
- The test explicitly checks stderr/stdout text behavior rather than numeric DU values.
- Header comment documents the kernel/filesystem edge condition being targeted (empty subvolume inode special case).
- Source metadata observed during inspection: 684 bytes, ASCII Bash script.
