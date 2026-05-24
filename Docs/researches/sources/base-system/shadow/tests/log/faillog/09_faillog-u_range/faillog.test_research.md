# Research: sources/base-system/shadow/tests/log/faillog/09_faillog-u_range/faillog.test

Source group: `group-006333-3ee0c2d8f7a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/09_faillog-u_range/config.txt`

- **Purpose**: Declares test precondition data for this case: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Plain-text requirement line, no executable logic.
- **Dependencies**: Depends on the broader test harness honoring/setting this prerequisite.
- **Integration role**: Aligns expected faillog range behavior (`-u 38-1001`) with a known in-range real account (`foo` at UID 1000).
- **Risks**: If `foo` is missing or has a different UID, output diff assertions in the test can fail for environment reasons rather than functional regressions.
- **Study notes**: Treat this as environment contract, not test logic.

## `sources/base-system/shadow/tests/log/faillog/09_faillog-u_range/faillog.test`

- **Purpose**: End-to-end test that validates `faillog -u 38-1001` reports entries in the requested UID range after failed login attempts.
- **Important symbols/configuration**:
  - `set -e`: abort on first failing command.
  - Sources `../../../common/config.sh` and `../../../common/log.sh` for harness functions.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - `trap '...FAILURE...restore_config' 0`: fail-safe cleanup/logging on script exit until explicitly cleared.
  - Test action sequence:
    1. Truncate `/var/log/faillog`.
    2. Trigger failed logins via `./login.exp foo` and `./login.exp irc`.
    3. Run `faillog -u 38-1001 > tmp/faillog.out`.
    4. Compare normalized output (`cut -c-28`) to `data/faillog.list`.
- **Dependencies**:
  - System utilities: `faillog`, `cut`, `diff`, shell redirection.
  - Writable `/var/log/faillog`.
  - Expect script `login.exp`.
  - Expected baseline file `data/faillog.list`.
- **Integration role**: Verifies shadow’s logging/reporting path from PAM/login failure event creation to CLI range filtering/output formatting.
- **Risks**:
  - Test mutates real `/var/log/faillog`; comment notes created file “will not be restored,” so host contamination is possible.
  - Output comparison trims to first 28 chars, which may hide regressions outside that width.
  - Assumes accounts like `foo`/`irc` and `login` behavior are stable across environments.
- **Study notes**:
  - The UID range intentionally includes system and regular users.
  - This is closer to black-box behavior validation than unit-level symbol testing.

## `sources/base-system/shadow/tests/log/faillog/09_faillog-u_range/login.exp`

- **Purpose**: Generates a failed login attempt for a target user to produce faillog entries.
- **Important symbols/configuration**:
  - Argument handling: defaults user to `foo`, or uses first CLI arg.
  - `expect_after default { ... FAIL ... exit 1 }`: any unmatched interaction fails fast.
  - Spawns `/bin/bash`, then runs `login $user`.
  - Expects `Password:` prompt, sends `badpass`, expects return to `login:` prompt.
  - Sends `exit` and returns success (`exit 0`) when flow matches.
- **Dependencies**:
  - `expect` runtime (`#!/usr/bin/expect`).
  - Interactive `login` command available from shell.
  - Prompt expectations (`"# "`, `"Password: "`, `"login: "`) matching environment.
- **Integration role**: Synthetic event injector used by `faillog.test` to create controlled failed-auth records.
- **Risks**:
  - Prompt-string fragility: root prompt `# ` and login prompt text can vary by distro/localization.
  - Tight timeouts (`2` then `5`) may cause flaky failures on slower systems.
  - Uses known plaintext bad password; acceptable for test, but sensitive in non-isolated logs.
- **Study notes**:
  - Designed for deterministic failure generation, not authentication correctness testing.
  - Double `set timeout`/`expect_after` is redundant but harmless here.

