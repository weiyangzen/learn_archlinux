# Research: sources/base-system/btrfs-progs/tests/cli-tests/008-subvolume-get-set-default/test.sh

## Purpose
This CLI test validates `btrfs subvolume get-default` and `btrfs subvolume set-default` behavior on a test filesystem. It checks both supported `set-default` forms (by subvolume ID and by subvolume path), and verifies expected failures for invalid targets.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports shared test harness functions, env, and failure helpers.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: gates execution on required tools.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged command wrapper and disposable test block device.
- `check_default_id()`: local assertion helper that runs `btrfs subvolume get-default .` and checks output contains `ID <expected>`.
- `run_check_*` helpers:
  - `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev` control FS lifecycle.
  - `run_check` enforces successful command execution.
  - `run_check_stdout` captures command output for ID extraction.
  - `run_mustfail` asserts failure paths.
- Command targets:
  - initial default root ID expectation: `5`
  - invalid test ID: `100`
  - invalid path case: non-subvolume directory `./sub2/dir`

## Dependencies
- Runtime tools: `bash`, `mkfs.btrfs`, `btrfs`, `grep`, `mkdir`.
- Test harness contract from `tests/common` (variables like `TEST_MNT`, `TOP`, `SUDO_HELPER`, and helper functions).
- Requires mountable test device and root-capable execution via helper.

## Integration Role
- Located in `tests/cli-tests/008-subvolume-get-set-default`, this script is a focused regression/behavior test in btrfs-progs CLI validation.
- Confirms user-visible semantics of default subvolume selection and error handling; protects against regressions in command parsing and target validation.

## Risks And Edge Cases
- Output-coupling risk: `check_default_id` parses human-readable `get-default` output using `grep "ID <n>"`; format changes can cause false failures.
- Hardcoded invalid ID (`100`) assumes that ID is absent in this minimal test FS; unusual fixture state could weaken this negative test.
- Reliance on harness cleanup: if earlier setup fails unexpectedly, mounted state/device cleanup depends on external harness behavior.

## Study Notes
- Test flow is intentionally linear: setup -> assert initial default (`ID 5`) -> set by ID -> negative invalid ID -> set by path -> negative normal directory -> unmount.
- `inspect-internal rootid <subvol>` is the key bridge between created subvolume names and numeric IDs used by `set-default`.
- Both argument forms of `subvolume set-default` are explicitly covered, increasing CLI compatibility confidence.
