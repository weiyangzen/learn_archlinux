# Research: sources/base-system/btrfs-progs/tests/misc-tests/017-recv-stream-malformatted/test.sh

## Purpose
This shell test validates that `btrfs receive` rejects obviously malformed or truncated send streams. It covers three negative-path inputs: empty input, one-byte input, and a 17-byte garbage header.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and environment.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: skips/fails early if required tools are unavailable.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: standard fixture lifecycle for creating and mounting a disposable test filesystem.
- `run_mayfail ... "$TOP/btrfs" receive "$TEST_MNT"`: executes `btrfs receive` in expected-failure mode.
- `_fail "unexpected: ..."`: explicit assertion failure if malformed stream is incorrectly accepted.

## Dependencies
- Bash runtime (`#!/bin/bash`).
- btrfs-progs test harness (`$TEST_TOP/common` and helper functions).
- External commands/tools: `mkfs.btrfs`, `btrfs`, and likely sudo/root mediation via `$SUDO_HELPER`.
- Test environment variables supplied by harness: `$TOP`, `$TEST_MNT`, `$TEST_TOP`.

## Integration Role
- Located under `tests/misc-tests`, it acts as a regression/robustness guard for input validation in receive-stream parsing.
- Integrates with the common harness conventions (prereq checks, device prep, mount/unmount checks) so it can run in batch with the broader btrfs test suite.

## Risks / Observations
- Coverage is intentionally shallow: only very small malformed inputs are tested, not near-valid but structurally wrong streams.
- Assertions only check rejection behavior (command failure), not detailed error codes/messages.
- Typo in failure text (`shrot`) is harmless functionally but can reduce log readability/searchability.
- Root-helper and mount workflow mean environmental misconfiguration could cause false negatives unrelated to parser correctness.

## Study Notes
- `run_mayfail` + `_fail` idiom means: test passes when `btrfs receive` fails, and fails when it succeeds.
- The three `echo -n` payloads probe parser boundaries around stream header handling.
- The test ensures teardown with `run_check_umount_test_dev` after negative receive attempts.
