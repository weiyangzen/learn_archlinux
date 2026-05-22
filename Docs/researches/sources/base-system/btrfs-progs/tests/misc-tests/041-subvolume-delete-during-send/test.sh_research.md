# Research: sources/base-system/btrfs-progs/tests/misc-tests/041-subvolume-delete-during-send/test.sh

## Purpose
This Bash test validates a Btrfs safety rule: deleting a subvolume that is currently being sent (`btrfs send`) must fail while the send operation is active.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the shared btrfs-progs test harness functions and environment.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: gates execution on required binaries.
- `setup_root_helper`, `prepare_test_dev 4G`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: standard test lifecycle setup for a temporary 4G test device.
- `run_check ... subvolume create "$TEST_MNT/subv1"`: creates writable source subvolume.
- Data generation loop:
  - `for i in \`seq 10\`` with `dd bs=50M count="$i"` writes increasing file sizes (`50M..500M`) totaling ~2.75G.
  - Intent: make `btrfs send` slow enough for a race window.
- `subvolume snapshot -r ... snap1`: creates readonly snapshot as send source.
- `stream="stream$RANDOM.out"` + `_mktemp_local "$stream"`: unique local stream target file.
- `btrfs filesystem sync`: flushes FS state before send.
- Background send:
  - `btrfs send -f "$stream" "$TEST_MNT/snap1" &`
  - followed by `sleep 2` and process check `ps faux | grep "btrfs send -f $stream"`.
- Core assertion:
  - `run_mustfail ... btrfs subvolume delete "$TEST_MNT/snap1"`
  - test fails if deletion succeeds during active send.
- Teardown: `wait`, `rm -f -- "$stream"`, `run_check_umount_test_dev`.

## Dependencies
- Runtime tools: `mkfs.btrfs`, `btrfs`, `dd`, `ps`, `grep`, `sleep`, `rm`.
- Test harness API from `common`: `run_check`, `run_mustfail`, `_mktemp_local`, mount/device helpers, `$TOP`, `$TEST_MNT`, `$SUDO_HELPER`.
- Requires privilege escalation path via `$SUDO_HELPER` for filesystem operations.

## Integration Role
- Located under `tests/misc-tests`, this is a regression-style concurrency test in btrfs-progs QA.
- It checks behavior at the CLI/tooling layer (`$TOP/btrfs`) rather than kernel internals directly.
- Protects against regressions where send/delete locking or reference handling is weakened.

## Risks and Edge Cases
- Timing-sensitive: relies on `sleep 2` and heavy data; on very fast storage send may finish early.
- Process detection by `ps|grep` can be brittle if command formatting differs.
- Uses backtick command substitution (`\`seq 10\``), older style but functional.
- If stream path or random naming collides unexpectedly, `_mktemp_local` should mitigate but still depends on harness correctness.

## Study Notes
- The negative assertion is explicit: deletion must fail while send is live.
- Comments document expected flakiness source (device speed), indicating this is intentionally probabilistic but strongly biased by large payload.
- Useful reference for understanding btrfs-progs test conventions: precondition checks, `run_check` wrappers, and cleanup discipline.
