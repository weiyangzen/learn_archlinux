# Research: sources/base-system/btrfs-progs/tests/common

## Purpose
Central shared shell library for all test categories: command wrappers, environment setup, privilege handling, image/device helpers, dataset generation, and result validation.

## Important symbols/config
- Execution wrappers: `run_check`, `run_check_stdout`, `run_mayfail*`, `run_mustfail*`.
- Command expansion pipeline: `_get_spec_ins`, `_cmd_spec`, `_is_target_command`, `expand_command`.
- Override knobs: `TEST_ENABLE_OVERRIDE`, `TEST_ARGS_CHECK`, `TEST_ARGS_MKFS`, `TEST_ARGS_CONVERT` (via `common.local`).
- Instrumentation injection: `INSTRUMENT` applied selectively to btrfs-family binaries.
- Root access: `setup_root_helper`, `root_helper`, `SUDO_HELPER`, `NEED_SUDO_VALIDATE`.
- Image/fs helpers: `check_image`, `extract_image`, `check_all_images`, `prepare_test_dev`, `run_check_mkfs_test_dev`, mount/umount wrappers.
- Device orchestration: `setup_loopdevs`/`prepare_loopdevs`/`cleanup_loopdevs`, plus null_blk helpers.
- Data generation and checks: `generate_dataset`, `check_test_results` (subpage warning guard).

## Dependencies
- External tools: `sudo`, `mount`, `losetup`, `dd`, `truncate`, `find`, `xz`, `mktemp`, and test-specific programs.
- Btrfs binaries at `$TOP` and internal helpers (`btrfs-image`, etc.).
- `common.local` for local override policy.

## Integration role
This is the backbone of the test framework; all runner scripts source it and inherit consistent behavior for logging, failure semantics, argument injection, and privilege boundaries.

## Risks
- Complex command rewriting can produce surprising behavior if argument positions change.
- `run_mustfail_stdout`/`run_mayfail_stdout` intentionally avoid `pipefail`; misuse can hide pipeline-side errors.
- Many operations assume GNU tool semantics (`mktemp --tmpdir`, `stat --format`, etc.).

## Study notes
- `_not_run` exits `0`, so skipped tests are non-failing by design.
- `check_test_results` currently enforces no "not nodesize aligned" warnings, guarding subpage-related regressions.
