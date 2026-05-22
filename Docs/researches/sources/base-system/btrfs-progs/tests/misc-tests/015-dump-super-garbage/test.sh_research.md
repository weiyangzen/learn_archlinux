# Research: `sources/base-system/btrfs-progs/tests/misc-tests/015-dump-super-garbage/test.sh`

## Purpose
This test validates robustness of `btrfs inspect-internal dump-super` when given garbage input (`/dev/urandom`). It enforces two expectations:
- Without force flags, the command must fail cleanly.
- With force flag (`-F`), the command may parse/dump garbage but must not crash and should exit successfully.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq btrfs`: gates execution on availability of `btrfs` tool/prerequisite.
- `TOP` / `TEST_TOP`: harness-provided root paths.
- `run_mustfail <msg> <cmd>`: assertion helper; command must return non-zero.
- `run_check <cmd>`: assertion helper; command must return zero.
- Command variants exercised:
  - `dump-super /dev/urandom`
  - `dump-super -a /dev/urandom`
  - `dump-super -fa /dev/urandom`
  - `dump-super -Ffa /dev/urandom` (repeated 6 times)

## Dependencies
- Bash runtime (`#!/bin/bash`).
- btrfs test framework (`$TEST_TOP/common` helpers).
- Built `btrfs` binary at `$TOP/btrfs`.
- Unix character device `/dev/urandom`.

## Integration Role
This script is a negative/robustness misc-test in btrfs-progs. It protects CLI/error-path behavior and memory-safety expectations by repeatedly feeding nondeterministic invalid superblock data. The repeated forced calls increase chance of surfacing intermittent parser crashes.

## Risks and Edge Cases
- Nondeterministic input means output content is unstable; test relies only on exit status.
- If CLI semantics for `-F`, `-f`, or `-a` change, assertions may become stale.
- Test does not validate stderr text or structured diagnostics, only pass/fail.
- Repetition count is fixed (6); it is probabilistic, not exhaustive fuzzing.

## Study Notes
- There is a small message mismatch: line comments mention "without force", but one failing case includes `-f` (`-fa`) and only omits `-F`; this implies `-F` is the critical bypass flag.
- The core contract under test is "must not crash" under forced dump from random data, which is a resilience guard rather than correctness of parsed fields.
