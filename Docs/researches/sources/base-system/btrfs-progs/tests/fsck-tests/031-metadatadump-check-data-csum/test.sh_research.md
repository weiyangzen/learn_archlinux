# Research: sources/base-system/btrfs-progs/tests/fsck-tests/031-metadatadump-check-data-csum/test.sh

## Purpose
This fsck test validates a specific `btrfs check` behavior: when run against a filesystem restored from a metadata-only dump (`btrfs-image`), `--check-data-csum` must not produce false corruption errors.

## Important symbols and configuration
- `source "$TEST_TOP/common"`: imports shared test harness functions and environment variables.
- Prerequisite gates: `check_prereq btrfs`, `mkfs.btrfs`, `btrfs-image`.
- Environment setup: `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`.
- Data creation: `dd if=/dev/urandom ... bs=4k count=16` writes non-deterministic content to guarantee data blocks differ after wipe/restore cycle.
- Snapshot/dump flow:
  - `_mktemp_local restored_image`
  - `btrfs-image "$TEST_DEV" restored_image` (create metadata dump)
  - `prepare_test_dev` (wipe device)
  - `btrfs-image -r restored_image "$TEST_DEV"` (restore metadata)
- Assertion: `btrfs check --check-data-csum "$TEST_DEV"` is expected to succeed with no errors.
- Cleanup: `rm -rf -- restored_image`.

## Dependencies
- Test harness from `tests/common` (via `$TEST_TOP/common`).
- External tools: `btrfs`, `mkfs.btrfs`, `btrfs-image`, `dd`, root helper (`$SUDO_HELPER`).
- Harness variables: `$TOP`, `$TEST_DEV`, `$TEST_MNT`, `$SUDO_HELPER`.

## Integration role
This test acts as a regression guard in the fsck test suite for metadata-dump workflows. It ensures checksum verification logic in `btrfs check` is context-aware and does not incorrectly validate unavailable original data blocks after metadata-only restore.

## Risks and edge cases
- Relies on harness semantics: if `prepare_test_dev` behavior changes, test intent can silently drift.
- Uses random payload and device-level wipe/restore; failures can be environment-related (device permissions, loopback behavior, or helper sudo policy).
- Cleanup is straightforward but assumes `restored_image` is local and removable.

## Study notes
- Core design insight: metadata-only images cannot preserve original data extents, so strict data checksum verification would be invalid in this scenario.
- The test encodes this expectation by forcing data divergence before restore, then requiring `btrfs check --check-data-csum` to pass.
- File is short and single-purpose, making it a useful reference when diagnosing fsck behavior around `btrfs-image` restore paths.
