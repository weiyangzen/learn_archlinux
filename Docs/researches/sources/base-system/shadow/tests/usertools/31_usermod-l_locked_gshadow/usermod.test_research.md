# Research: sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/usermod.test

Source group: `group-007430-02c0a6017fde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config.txt`

- **Purpose**: Declares precondition for this test case: user `foo` must already exist.
- **Important symbols/configuration**: Single scenario requirement (`user foo exists.`); no other knobs.
- **Dependencies**: Consumed by the test harness/setup logic (likely via shared `save_config`/fixture tooling), not by shell logic directly.
- **Integration role**: Defines baseline identity state so `usermod -l foo2 foo` is meaningful and deterministic.
- **Risks**:
  - If fixture setup does not actually create `foo`, the failure reason may be wrong (user-not-found vs lock handling).
  - Sparse config text relies on external parser conventions.
- **Study notes**: This file is intentionally minimal; main behavior validation lives in `usermod.test`.

## FILE: `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/usermod.test`

- **Purpose**: Regression/behavior test ensuring `usermod -l` fails when `/etc/gshadow` is locked.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failures.
  - `trap '... restore_config; rm -f /etc/gshadow.lock' 0`: cleanup and failure logging on exit.
  - `touch /etc/gshadow.lock`: simulates lock contention.
  - `usermod -l foo2 foo 2>tmp/usermod.err`: action under test.
  - Expected exit status: `10` (`test "$status" = "10"`).
  - Error output check: `diff -au data/usermod.err tmp/usermod.err`.
  - State integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared test libs: `../../common/config.sh`, `../../common/log.sh`.
  - Helper tools/files: `../../common/compare_file.pl`, `data/usermod.err`, `config/etc/*`.
  - System utilities: `usermod`, `diff`, `touch`, `cat`, shell.
- **Integration role**:
  - Part of Shadow’s `usertools` suite validating lock-handling and transactional safety (no file mutations on failure).
  - Confirms both API contract (exit code + message) and side-effect contract (all account DB files unchanged).
- **Risks**:
  - Hardcoded status `10` can break if upstream error-code mapping changes.
  - Direct use of `/etc/gshadow.lock` depends on lock-file semantics and permissions in the test environment.
  - `set -e` plus `&& exit 1 || { status=$?; }` is subtle; fragile if command structure is edited.
- **Study notes**:
  - Good negative-path coverage: asserts failure diagnostics and immutability of all four account files.
  - Cleanup discipline is strong (trap + explicit lock removal), reducing cross-test contamination.

