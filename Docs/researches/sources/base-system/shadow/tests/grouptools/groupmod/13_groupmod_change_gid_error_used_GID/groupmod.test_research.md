# Research: sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/groupmod.test

Source group: `group-006209-38e0e8209438`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config.txt`

- **Purpose**: Defines initial group-state fixture for the test case where `groupmod` tries to set a GID that already exists.
- **Important symbols/configuration**:
  - `group foo, GID 1000`
  - `group bar, GID 1001`
  - Key condition: target GID `1001` is preoccupied by `bar`.
- **Dependencies**: Consumed by the shared test harness (`change_config`/`save_config` flow from common scripts) to materialize `/etc/group`-like state before executing test logic.
- **Integration role**: This fixture is the precondition enabling negative-path validation of `groupmod -g`.
- **Risks**:
  - If fixture parsing format changes in harness, test may fail for setup reasons rather than `groupmod` behavior.
  - If UID/GID allocation defaults in test environment drift, hardcoded IDs may collide with ambient data unless fully isolated.
- **Study notes**: Minimal but critical; this file encodes the entire conflict scenario for expected exit/error behavior.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/groupmod.test`

- **Purpose**: Verifies `groupmod` rejects changing `foo`’s GID to already-used `1001`, returns expected failure code, emits expected error text, and leaves account databases unchanged.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/setup/teardown hooks from common harness.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on early exit.
  - Core command under test: `groupmod -g 1001 foo 2>tmp/groupmod.err && exit 1 || { status=$?; }`
  - Expected exit status: `4` (`test "$status" = "4"`).
  - Expected stderr checked by `diff -au data/groupmod.err tmp/groupmod.err`.
  - Invariance checks with `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shell utilities: `diff`, `cat`, `rm`, `test`.
  - Test harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Perl comparator: `../../../common/compare_file.pl`.
  - Baseline files under `config/etc/*` and expected stderr fixture `data/groupmod.err`.
- **Integration role**: Negative regression test in Shadow’s group tools suite; protects behavior contract for duplicate-GID handling and no-side-effects guarantees.
- **Risks**:
  - Exit code `4` is hardcoded; if project-wide exit-code mapping changes, test becomes brittle.
  - Exact stderr diff can be locale/message-format sensitive.
  - Relies on proper harness isolation of `/etc/*`; partial isolation could cause nondeterminism.
- **Study notes**:
  - The `&& exit 1 || status=$?` pattern intentionally fails if `groupmod` unexpectedly succeeds.
  - Test asserts both semantic failure and filesystem state immutability, making it stronger than message-only checks.


