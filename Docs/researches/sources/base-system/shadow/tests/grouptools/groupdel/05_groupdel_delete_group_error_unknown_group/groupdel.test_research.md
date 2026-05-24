# Research: sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/groupdel.test

Source group: `group-006133-945d1822aa37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config.txt`

- **Purpose**
  - Defines fixture state for this test scenario: a user `foo` exists and is a member of `users`, while no group `foo` is declared.
- **Important symbols/configuration**
  - Commented credentials document expected test account passwords (`root`, `myuser`) but are metadata, not executable logic.
  - Core fixture line: `user foo, in group users`.
- **Dependencies**
  - Consumed indirectly by the shared test setup helpers (`change_config` from common scripts) that materialize `/etc/{passwd,group,shadow,gshadow}` test files.
- **Integration role**
  - Creates the precondition required to validate `groupdel foo` against an **unknown group** case (name collides with a username, not a group).
- **Risks**
  - If fixture parsers interpret lines differently across environments, test intent could drift.
  - Ambiguity risk for readers: `foo` exists as user, so failure must be specifically “group not found,” not generic name validation.
- **Study notes**
  - This file is the semantic anchor for why exit status `6` is expected in the shell test.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/groupdel.test`

- **Purpose**
  - Verifies `groupdel` fails when target group does not exist, including correct exit code, error message, and no mutation of account databases.
- **Important symbols/configuration**
  - `set -e`: abort on unexpected command failure.
  - Common harness imports: `config.sh`, `log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status ... "FAILURE"; restore_config' 0`.
  - Main assertion path:
    - Run `groupdel foo`, capture stderr in `tmp/groupdel.err`.
    - Assert non-zero and exact `status == 6`.
    - Assert stderr matches golden file via `diff -au data/groupdel.err tmp/groupdel.err`.
  - State integrity checks:
    - `compare_file.pl` compares fixture `config/etc/*` against live `/etc/*` for `passwd`, `group`, `shadow`, `gshadow`.
- **Dependencies**
  - External binary: `groupdel`.
  - Shared test utilities/scripts under `../../../common/`.
  - Golden output file: `data/groupdel.err`.
  - Writable temp path: `tmp/groupdel.err`.
- **Integration role**
  - Negative test in Shadow grouptools suite; guards CLI/API contract for “unknown group” behavior and regression in side effects.
- **Risks**
  - Exit code assertion (`6`) is strict; upstream behavior changes could break test even if failure remains semantically correct.
  - Error-message diff is locale/text-sensitive.
  - Direct `/etc/*` comparison assumes harness properly sandboxes/rebinds these paths; otherwise environment coupling risk.
- **Study notes**
  - Pattern is robust: validate return code + message + file immutability.
  - Trap is explicitly cleared at end (`trap '' 0`) only after success path restores config.

