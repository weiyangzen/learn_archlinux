# Research: sources/base-system/btrfs-progs/tests/misc-tests/004-shrink-fs/test.sh

## Purpose
This shell test validates Btrfs minimum-device-size reporting and shrink behavior. It computes the filesystem minimum shrink size using `btrfs inspect-internal min-dev-size`, then repeatedly resizes to that exact value to ensure shrink succeeds under fragmented allocation conditions and after profile conversion.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness functions/variables.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: gate execution on required binaries.
- `setup_root_helper`: prepares privileged command wrapper (`$SUDO_HELPER`).
- `_get_min_dev_size([devid])`: runs `btrfs inspect-internal min-dev-size` (optionally with `--id`) and parses numeric bytes from output.
- `shrink_test([devid])`: fetches min size, asserts parse success, and runs `btrfs filesystem resize` to that size.
- Test data setup:
  - `truncate -s 20G "$IMAGE"`
  - `mkfs.btrfs -f "$IMAGE"`
  - mount with `-o nodiscard` to avoid async discard side effects during cleanup timing.
- Workload:
  - create seven 1G files (`fallocate`) to allocate multiple block groups.
  - remove three files to create unused groups and potential holes.
  - sync/sleep/sync to let cleaner kthread delete unused block groups and commit transaction.
- Validation loops:
  - run `shrink_test` 3 times before profile conversion.
  - run `balance start -mconvert=single -sconvert=single -f` then `shrink_test 1` 3 times.

## Dependencies
- External tools: `bash`, `truncate`, `fallocate`, `grep`, `cut`, `sleep`, `rm`, `mount`, `umount`.
- Btrfs binaries from build tree: `$TOP/mkfs.btrfs`, `$TOP/btrfs`.
- Harness contracts from `common`: `run_check`, `run_check_stdout`, `_log`, `_fail`, environment (`$TEST_MNT`, `$IMAGE`, `$TOP`, `$TEST_TOP`, `$SUDO_HELPER`).
- Requires privilege escalation for mount, resize, balance, and unmount paths.

## Integration Role
This is a regression-style functional test in `misc-tests/004-shrink-fs` focused on correctness of allocator accounting vs. minimum resize limit. It specifically exercises behavior after cleaner-thread reclaimed gaps and after metadata/system profile conversion to `single`, helping detect off-by-one/extent-accounting bugs in min-size estimation and shrink prechecks.

## Risks and Fragility
- Output parsing is format-sensitive: `grep "^[[:digit:]]\+.*)$" | cut -d ' ' -f 1` assumes current CLI text shape.
- Timing dependency: fixed `sleep 3` assumes cleaner kthread completes in time; slower systems may increase flakiness.
- Environment dependency: requires functional loop image mount flow and root helper setup from harness.
- Limited assertion scope: success criterion is command success; no post-resize structural verification beyond tool exit status.

## Study Notes
- `nodiscard` mount option is intentionally used to suppress asynchronous discard behavior that can interfere with deterministic cleanup timing.
- Repeating shrink operations (3x) appears designed to catch transient/race-related state handling rather than one-shot correctness only.
- Explicit `--id 1` path after profile conversion ensures min-size logic for a specific device id remains valid.
