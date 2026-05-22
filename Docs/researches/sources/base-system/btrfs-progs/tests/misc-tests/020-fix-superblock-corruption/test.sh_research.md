# Research: sources/base-system/btrfs-progs/tests/misc-tests/020-fix-superblock-corruption/test.sh

## Purpose
This test validates a recovery path for Btrfs metadata corruption: it intentionally corrupts the primary superblock region, verifies that `btrfs check` detects the failure, restores the primary superblock from backup copy `-s 1` using `btrfs-select-super`, and then confirms filesystem consistency check succeeds.

## Important symbols and config
- `FIRST_SUPERBLOCK_OFFSET=65536`: byte offset targeted for corruption; used as `dd seek` with `bs=1`.
- `test_superblock_restore()`: main test routine containing setup, fault injection, detection assertion, repair, and post-repair validation.
- `run_check_mkfs_test_dev`: recreates a fresh filesystem on test device before each run.
- `run_check $SUDO_HELPER dd ... conv=notrunc`: writes four zero bytes into the primary superblock area to break checksum validation.
- `run_mayfail "$TOP/btrfs" check "$TEST_DEV" && _fail ...`: negative assertion; test fails if corruption is *not* detected.
- `run_check "$INTERNAL_BIN/btrfs-select-super" -s 1 "$TEST_DEV"`: recovery step selecting backup superblock index 1.
- `run_check "$TOP/btrfs" check "$TEST_DEV"`: final positive assertion that check passes after restore.

## Dependencies
- Sourced harness: `source "$TEST_TOP/common"`.
- Required tools: `btrfs-select-super`, `btrfs` (enforced via `check_prereq`).
- Harness-provided environment/functions: `setup_root_helper`, `prepare_test_dev`, `run_check`, `run_mayfail`, `_fail`, and variables like `TEST_DEV`, `TOP`, `INTERNAL_BIN`, `SUDO_HELPER`.
- Runtime requirement: privileged block-device write access (`dd` against `$TEST_DEV`).

## Integration role in test suite
- Lives under `misc-tests`, serving as a targeted regression/smoke test for superblock restoration behavior.
- Exercises interaction between low-level corruption handling and user-space recovery tooling.
- Encodes expected operational sequence for disaster-recovery validation in automated CI/local test harnesses.

## Risks and edge cases
- Hardcoded offset assumes canonical primary superblock location; if layout assumptions change, test intent may drift.
- Zeroing only four bytes is checksum-focused corruption; it may not represent broader metadata damage patterns.
- Relies on backup superblock `-s 1` availability and correctness; unusual device states could produce non-deterministic failures.
- Uses real destructive writes to test device; harness isolation is critical to prevent accidental data loss.

## Study notes
- This script is intentionally minimal and delegates correctness checks to common harness helpers.
- The assertion pattern is two-phase: explicit expected failure before repair, then required success after repair.
- Good reference for understanding btrfs test idioms: `run_check` for must-pass, `run_mayfail` for expected-failure paths.
