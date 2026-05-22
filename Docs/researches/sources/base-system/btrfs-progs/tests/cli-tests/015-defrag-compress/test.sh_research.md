# Research: sources/base-system/btrfs-progs/tests/cli-tests/015-defrag-compress/test.sh

## Purpose
This CLI test validates parsing and acceptance of `btrfs filesystem defrag -c` compression options. It ensures defrag command-line handling supports the plain `-c` form and explicit compressor selections (`lzo`, `zlib`, `zstd`) without syntax/option parsing failures.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the shared test harness environment and helper functions.
- `setup_root_helper`: prepares privileged execution wrapper (`$SUDO_HELPER`).
- `prepare_test_dev`: allocates/initializes a temporary block device context for testing.
- `run_check_*` helpers: standard harness wrappers that execute commands and fail test on non-zero status.
- `run_check $SUDO_HELPER dd if=/dev/zero of="$TEST_MNT"/file bs=1M count=1`: creates a 1 MiB test file in mounted test fs.
- Defrag invocations under test:
  - `filesystem defrag -v -c`
  - `filesystem defrag -v -clzo`
  - `filesystem defrag -v -czlib`
  - `filesystem defrag -v -czstd`
- `run_check_umount_test_dev`: teardown/cleanup unmount step.

## Dependencies
- Bash runtime (`#!/bin/bash`).
- btrfs-progs test harness from `$TEST_TOP/common`.
- Environment variables/functions provided by harness: `TEST_TOP`, `TOP`, `TEST_MNT`, `SUDO_HELPER`, `run_check*` routines.
- External binaries: `dd`, `btrfs` executable at `$TOP/btrfs`.
- Privileged mount/mkfs operations (root helper availability required).

## Integration Role
- Located in `tests/cli-tests/015-defrag-compress/`, this script is part of btrfs-progs CLI regression coverage.
- It specifically protects option parsing behavior for defrag compression flags, acting as a narrow smoke/regression test around command-line compatibility.
- It integrates with the broader test framework lifecycle: device prep -> mkfs -> mount -> test actions -> unmount.

## Risks / Gaps
- Coverage is parser-focused only; it does not verify resulting compression type on disk.
- No negative-case checks (invalid compressor names, conflicting options, unsupported kernel feature behavior).
- Relies on host environment/tooling (`dd`, privilege helper, mount ability), so failures may be environmental rather than parser regressions.
- Uses one tiny test file (1 MiB), so behavioral edge cases for larger/extents-fragmented files are out of scope.

## Study Notes
- The test name and header comment (`Test parsing of option 'defrag -c'`) align with its narrow intent.
- Compact option style (`-clzo`, `-czlib`, `-czstd`) is intentionally exercised to catch getopt parsing regressions.
- If extending this test, pair parser checks with post-operation inspection (e.g., extent/compression verification) in a separate functional test to keep this CLI test fast.
