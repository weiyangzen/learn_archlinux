# Research: `sources/base-system/btrfs-progs/tests/misc-tests/028-superblock-recover/test.sh`

## Purpose
This shell test validates that `btrfs rescue super-recover` can detect and repair corruption in any of the Btrfs superblock copies (primary, second, third). It intentionally corrupts superblock data on a prepared test device, verifies mount failure, runs recovery, and then confirms mountability is restored.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness utilities and environment variables.
- Prerequisite checks:
  - `check_prereq btrfs`
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs-select-super`
- Test environment setup:
  - `setup_root_helper`
  - `prepare_test_dev 260G`
  - `run_check_mkfs_test_dev`
- Core function: `check_corruption(sb_offset, source_sb)`
  - Corrupts 1 KiB at `sb_offset + 1` KiB via `dd`.
  - Optional branch (`source_sb` set) copies one backup superblock over the primary region using `dd` with `seek=64`, `count=4`, and `skip` computed as `16 << (source_sb * 12)`.
  - Expects direct `mount` to fail after corruption.
  - Runs `btrfs rescue super-recover -yv` and treats exit code `2` as expected successful recovery signal.
  - Re-mounts and unmounts to assert recovery worked.
- Invocations:
  - `check_corruption 64` (first superblock)
  - `check_corruption 65536 1` (second)
  - `check_corruption 268435456 2` (third)

## Dependencies
- Runtime commands: `btrfs`, `mkfs.btrfs`, `btrfs-select-super`, `dd`, `mount`.
- Harness-provided helpers/vars: `run_check`, `run_mustfail`, `run_mayfail`, `_fail`, `TEST_DEV`, `TEST_MNT`, `SUDO_HELPER`, `TOP`.
- Requires privileged operations (raw writes to block/image device and mount operations).

## Integration Role
This test is part of `btrfs-progs/tests/misc-tests`, covering resilience and repair behavior rather than functional filesystem operations. It complements other corruption/recovery tests by asserting recovery behavior across all superblock replica positions and by enforcing expected CLI exit semantics for `super-recover`.

## Risks and Edge Cases
- Exit-code coupling: it hard-requires return code `2` from `super-recover`; behavioral changes upstream could produce false negatives.
- Offset arithmetic and `dd` assumptions are low-level; portability depends on consistent block semantics and image layout.
- Uses direct `mount` instead of harness mount helper intentionally; if mount behavior differs across environments, failures may be environmental rather than functional.
- Large device preparation (`260G`) can be resource-heavy in constrained CI setups.

## Study Notes
- The script validates both detection and practical recoverability (mount succeeds post-repair), not only command output.
- The backup-superblock copy path (`source_sb` branch) is key: it simulates scenarios where alternate superblock state must be used to reconstruct a usable primary superblock.
- The test’s structure is deterministic and sequential, making it useful for debugging regressions in superblock recovery logic.
