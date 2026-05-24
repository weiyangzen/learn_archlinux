# Research: sources/base-system/shadow/tests/grouptools/groupadd/21_groupadd_invalid_GID_4294967295/groupadd.test

Source group: `group-006090-a7b3c34622f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/21_groupadd_invalid_GID_4294967295/config.txt`

- **Purpose**: Scenario fixture description for a `groupadd` negative test around invalid GID `4294967295`.
- **Important symbols/configuration**:
  - Documents test credentials comments (`root`, `myuser`) and a pre-seeded user/group topology for `foo`.
  - Notes mixed membership/admin presence across `/etc/group` and `/etc/gshadow`, including intentionally asymmetric entries (“only in /etc/group” / “only in /etc/gshadow”).
- **Dependencies**: Consumed indirectly by test harness setup (`save_config`/`change_config`) to establish deterministic account database state.
- **Integration role**: Provides baseline identity database semantics so the test can assert that a failed `groupadd` does not mutate any account files.
- **Risks**:
  - If fixture semantics drift from actual `config/etc/*` files, the test intent becomes unclear.
  - Asymmetric group/gshadow entries are useful but fragile if cleanup/restore logic is broken.
- **Study notes**:
  - This file is documentation-like metadata; actual enforcement is in prepared `config/etc/*` files.
  - Useful to understand why full-file integrity checks are done after failure.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/21_groupadd_invalid_GID_4294967295/groupadd.test`

- **Purpose**: Verifies `groupadd` rejects out-of-range/invalid numeric GID `4294967295` and exits with expected error semantics.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `log_start`/`log_status`: harness logging lifecycle.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/swap/rollback.
  - `trap '...FAILURE...restore_config' 0`: ensures rollback on abnormal exit.
  - Captures stderr in `tmp/groupadd.err`, expects exit status `3`, and exact stderr match via `diff -au data/groupadd.err`.
  - Verifies no mutation of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` using `../../../common/compare_file.pl`.
- **Dependencies**:
  - Shell includes: `../../../common/config.sh`, `../../../common/log.sh`.
  - External commands/tools: `groupadd`, `diff`, `cat`, Perl comparator script.
  - Fixture artifacts: `config/etc/*`, `data/groupadd.err`, writable `tmp/`.
- **Integration role**: Negative regression test in shadow’s group tools suite; guards validation boundaries and transactional safety for account database files.
- **Risks**:
  - Exit code `3` is implementation-specific; behavior changes upstream could require test updates.
  - Exact stderr diff is brittle across localization/message wording changes.
  - Assumes test harness can safely write and compare live `/etc/*` in isolated test environment.
- **Study notes**:
  - `4294967295` is the max 32-bit unsigned value and often treated as invalid sentinel (`-1` cast), making it a boundary-value test.
  - The test checks both API-level failure (code/message) and state-level invariance (no file changes), which is strong coverage for failure-path correctness.

