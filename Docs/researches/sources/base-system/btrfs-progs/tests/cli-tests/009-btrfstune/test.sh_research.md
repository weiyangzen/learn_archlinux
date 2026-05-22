# Research: sources/base-system/btrfs-progs/tests/cli-tests/009-btrfstune/test.sh

## Purpose
This shell test validates CLI behavior of `btrfstune` across common and risky flags, including expected success paths, expected failures, and interactive safety prompts. It acts as a regression guard for argument parsing, feature toggles, UUID handling, and force-required operations.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the shared btrfs test harness.
- `check_prereq btrfstune`: skips/fails early if `btrfstune` is unavailable.
- `setup_root_helper`, `prepare_test_dev`: prepare privileged execution and a disposable test block device (`$TEST_DEV`).
- Command wrapper helpers:
- `run_check`: command must succeed.
- `run_mayfail`: command may fail without failing the test case immediately.
- `run_mustfail`: command must fail; includes a human-readable expectation message.
- `run_check_mkfs_test_dev`: resets/recreates filesystem state before specific checks.
- Key variables:
- `TOP`: location of built test binaries (`$TOP/btrfstune`).
- `TEST_DEV`: target device/file under test.
- `uuid` / `baduuid`: valid and invalid UUID inputs used for `-U` and `-M` checks.

## Dependencies
- Runtime:
- Bash (`#!/bin/bash`).
- Shared test framework from `$TEST_TOP/common`.
- `btrfstune` binary in `$TOP` and associated mkfs tooling used by `run_check_mkfs_test_dev`.
- Environment/privilege:
- Requires root-capable helper configuration (directly invoked by `setup_root_helper`).
- Requires a writable disposable test device prepared by harness.

## Integration Role
- Located in `btrfs-progs` CLI tests, this case specifically exercises `btrfstune` option handling in isolation.
- It is intended for automated suite execution where each check is deterministic after `run_check_mkfs_test_dev` reinitialization.
- It verifies both non-interactive paths (with `-f`) and interactive abort behavior (`echo n | ...`) for destructive operations.

## Behavioral Coverage Notes
- Smoke/usage:
- No-arg invocation is tolerated via `run_mayfail`.
- `--help` must succeed.
- Error path:
- `-r` on non-existent file must fail.
- Feature toggles on filesystems created without selected features:
- `-r` after `-O ^extref`.
- `-x` after `-O ^skinny-metadata`.
- `-n` after `-O ^no-holes`.
- Seeding status (`-S`):
- `-S 1` succeeds.
- interactive decline for `-S 0` is tolerated.
- `-f -S 0` must succeed.
- invalid `-S -1` must fail.
- UUID/metadata updates:
- FSID update (`-u`) requires force to pass after decline path.
- explicit fsid set (`-U <uuid>`) with interactive decline + forced success.
- metadata UUID rewrite (`-m`) with interactive decline + forced success.
- metadata UUID set (`-M <uuid>`) attempted without force (may fail), then must succeed with `-f`.
- UUID validation:
- malformed UUID (`1-2-3-4-5`) must be rejected for both `-U` and `-M`.

## Risks / Gaps
- The test confirms command exit behavior but does not validate post-operation on-disk state via follow-up inspection commands.
- `run_mayfail ... || true` patterns intentionally suppress failures in some paths; useful for prompt behavior testing but can hide subtle regressions unless complemented elsewhere.
- Interactive prompt handling assumes `echo n` behavior remains stable; prompt text/content changes are not asserted.
- Coverage is focused on CLI-level semantics, not long-run compatibility or mount/read-write verification after each mutation.

## Study Notes
- This script is a strong reference for required `-f` guardrails in `btrfstune` unsafe operations.
- The repeated `run_check_mkfs_test_dev` calls show a pattern of test isolation by state reset between option checks.
- If extending this test, the next highest-value addition is post-change verification (`btrfs inspect-internal`/mount checks) after each successful mutation.
