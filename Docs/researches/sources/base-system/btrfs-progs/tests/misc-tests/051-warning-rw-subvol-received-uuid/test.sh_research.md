# Research: sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid/test.sh

## Purpose
Regression test for warning policy in `btrfs subvolume show` regarding `received_uuid`.
It verifies:
- warning is shown for a crafted read-write received subvolume (`subvol1` from image),
- warning is not shown for expected non-problematic cases (snapshot and normally created/received subvolumes).

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness functions/environment.
- `setup_root_helper`, `prepare_test_dev`: test environment and privileged command setup.
- `ORIG_TEST_DEV`, `TEST_DEV`: swap between default test device and extracted fixture image.
- `extract_image "subvol-rw-recv.img"`: loads crafted image for phase 1.
- `run_check_*` helpers: standardized command execution/assertion with failure handling.
- `grep -q "WARNING.*received_uuid"`: exact warning detection criterion.
- `send.stream`: temporary btrfs send stream used to validate receive path behavior.

## Dependencies
- Btrfs test framework (`common` helpers and variables).
- Built btrfs binary at `$TOP/btrfs`.
- Privilege wrapper `$SUDO_HELPER`.
- Working mountpoint/device variables (`$TEST_MNT`, `$TEST_DEV`).
- External tools: `grep`, `rm`, `mkdir`.

## Integration Role
- Located under misc-tests as targeted behavioral coverage.
- Uses a two-phase structure:
1. Fixture-based phase checks legacy/crafted corner-case warning behavior.
2. Fresh filesystem phase confirms warning is absent for standard create/snapshot/send/receive flows.
- Guards user-facing warning quality by preventing over-warning on normal states while still catching the intended problematic state.

## Risks
- Pattern match (`WARNING.*received_uuid`) depends on output wording; message text changes can cause false failures.
- Requires stable helper semantics (`run_check_stdout`, `extract_image`); framework changes can alter behavior.
- Environmental variance (kernel/btrfs feature changes) may affect metadata interpretation and expected output.

## Study Notes
- The key negative checks are as important as the positive one: they constrain warning scope.
- `-m "$TEST_MNT"` during receive is part of reproducing expected path layout (`$TEST_MNT/recv/snap1`) for final assertion.
- Cleanup is explicit (`run_check_umount_test_dev`, `rm -- send.stream`) to avoid cross-test contamination.
