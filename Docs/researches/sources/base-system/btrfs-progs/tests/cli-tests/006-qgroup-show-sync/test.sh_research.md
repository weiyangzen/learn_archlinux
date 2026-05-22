# Research: sources/base-system/btrfs-progs/tests/cli-tests/006-qgroup-show-sync/test.sh

## Purpose
This CLI test validates that `btrfs qgroup show -re` works correctly across three option forms (`''`, `'--'`, and `'--sync'`) after quota-limited writes to a subvolume. The focus is the `--sync` parsing/behavior path and compatibility with other invocation styles.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports test harness helpers and environment variables.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard preconditions on required binaries.
- `setup_root_helper`: configures privileged command execution (`$SUDO_HELPER`).
- `prepare_test_dev 1g`: allocates a 1 GiB test block device/file.
- `run_check_*` helpers: enforce fail-fast assertions for each setup/test/teardown step.
- `"$TOP/btrfs"`: uses the project-built `btrfs` binary under test, not necessarily system binary.
- Loop variable `opt in '' '--' '--sync'`: drives three qgroup-show invocation variants.

## Dependencies
- Harness from `tests/cli-tests/common` (via `$TEST_TOP/common`).
- Runtime tools: `mkfs.btrfs`, `btrfs`, `dd`, `rm`.
- Linux environment with mount/umount capability and quota support.
- Writable test mountpoint provided by harness (`$TEST_MNT`).

## Integration Role
- Belongs to `btrfs-progs` CLI regression tests.
- Exercises interaction between:
  - subvolume creation,
  - quota enable/limit,
  - data write workload,
  - `qgroup show` report generation with/without sync-like option shape.
- Verifies command-path robustness before cleanup (`limit none`, file removal, `filesystem sync`, umount).

## Risks And Edge Cases
- The test currently checks exit success only; it does not validate output content from `qgroup show`.
- `dd ... count=200 bs=1M` assumes enough free/test-device space and may be timing-sensitive on slow environments.
- Option case `--` may primarily test argument parsing resilience; intent can be non-obvious without historical context.
- Relies on proper teardown; failures mid-loop could leave mounted state if harness trap behavior changes.

## Study Notes
- Sequence is intentionally repeatable per option: set limit -> write data -> show qgroup -> clear limit -> remove data -> sync.
- `quota enable` is issued on `"$TEST_MNT/Sub"`; quota status semantics depend on btrfs-progs behavior for subvolume path targeting.
- Useful companion analysis targets: harness implementations of `run_check`, `run_check_mount_test_dev`, and root-helper setup for clearer failure interpretation.
