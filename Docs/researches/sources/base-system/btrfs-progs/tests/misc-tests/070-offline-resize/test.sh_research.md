# Research: sources/base-system/btrfs-progs/tests/misc-tests/070-offline-resize/test.sh

Source group: `group-001092-21aba77cb2cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/misc-tests/070-offline-resize/test.sh`

**Purpose**
- Validates `btrfs filesystem resize --offline` behavior on single-device filesystems.
- Confirms supported growth modes and rejects unsupported/invalid cases.
- Ensures CLI option constraints and mounted-state constraints are enforced.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment (`run_check`, `run_mustfail`, mount helpers, temp helpers, etc.).
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard gate on required binaries.
- `setup_root_helper`: prepares privileged execution path for commands needing root.
- `get_filesystem_size(mount)`:
  - Runs `btrfs filesystem usage -m`.
  - Parses `Device size:` line to integer MiB via `grep|awk|sed`.
- `create_backing_file(path, size_mb)`: `truncate`-based sparse backing file creation.
- Uses `TEST_DEV`, `TEST_MNT`, `run_check_mount_test_dev`, `run_check_umount_test_dev` from harness.
- Uses `setup_loopdevs/prepare_loopdevs/cleanup_loopdevs` for mounted-device negative case.

**Dependencies**
- Internal test framework: `$TEST_TOP/common` functions and variables.
- Built artifacts/paths: `"$TOP/mkfs.btrfs"` and `"$TOP/btrfs"`.
- System tools: `truncate`, `grep`, `awk`, `sed`, `losetup`, `tail`.
- Linux loop device support for final mounted-filesystem scenario.

**Integration role**
- Part of `btrfs-progs` misc tests for offline resize semantics.
- Exercises both successful and failure paths:
  - Success: `+1G`, `1:+1G`, `2G` from 1GiB baseline to expected 2048MiB.
  - Failure: invalid devid (`2:+1G`), shrink (`-10M`), `cancel`, bad format (`1:+1a`), multi-device FS, `--offline` with `--enqueue`, and mounted filesystem.
- Acts as regression protection for parser rules, feature restrictions, and state checks in resize command handling.

**Risks / fragility**
- Output parsing is format-sensitive (`Device size:` exact text); CLI output changes may break test without functional regression.
- Integer truncation in `sed 's/\..*//'` assumes predictable decimal formatting.
- Mounted test derives backing path with `losetup -l ... | awk '{print $6}'`; column layout differences could affect robustness.
- Repetitive setup/teardown blocks increase maintenance surface and chance of inconsistent cleanup on future edits.

**Study notes**
- Offline resize here is explicitly grow-only and single-device-only.
- Device-specific syntax (`<devid>:+size`) is validated, including invalid devid rejection.
- Option compatibility (`--offline` vs `--enqueue`) is tested at CLI contract level.
- Mounted-state rejection is tested by invoking offline resize against loop backing of an actively mounted Btrfs volume.

