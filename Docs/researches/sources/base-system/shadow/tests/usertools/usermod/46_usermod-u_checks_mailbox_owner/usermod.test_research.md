# Research: sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/usermod.test

Source group: `group-008196-688af86acf44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/config.txt`
- **Purpose**: Declares the test precondition: user `foo` already exists with UID `1000`.
- **Important symbols/configuration**: Single fixture statement (`user foo exists, UID 1000`) used by the test harness to seed account state.
- **Dependencies**: Depends on the surrounding Shadow test framework’s config parser/fixture loader.
- **Integration role**: Establishes deterministic starting identity data before `usermod -u` behavior is exercised.
- **Risks**: If fixture interpretation changes, this test can silently validate the wrong state.
- **Study notes**: Treat this file as contract input; all passwd/shadow assertions in the paired `.test` rely on this initial UID.

## `sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/usermod.test`
- **Purpose**: Regression test for `usermod -u` when `/var/mail/foo` exists but is owned by another user (`bar:mail`), validating stderr, account databases, and mailbox file/perms outcomes.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle controls: `save_config`, `change_config`, `restore_config`, `trap ... 0`.
  - Core action: `usermod -u 4242 foo 2>tmp/usermod.err`.
  - Golden-file checks via `diff` and `../../../common/compare_file.pl`.
- **Dependencies**:
  - Shell tools: `echo`, `chown`, `cat`, `diff`, `stat`, `test`, `rm`.
  - Test fixtures: `data/usermod.err`, `data/passwd`, `data/mailbox.perms`, and `config/etc/{group,shadow,gshadow}`.
  - System state paths: `/etc/*`, `/var/mail/foo`.
- **Integration role**: End-to-end usermod behavior check in Shadow’s usertools suite, covering both command diagnostics and persistent account/mailbox side effects.
- **Risks**:
  - Requires privileged filesystem/user management access.
  - Assumes `bar` user and `mail` group are valid in the test environment.
  - Writes real-looking system paths; safety depends on harness isolation and cleanup trap.
- **Study notes**:
  - The test verifies stderr as a stable interface (golden diff), not just exit status.
  - It explicitly checks that mailbox file still exists and matches expected permission snapshot after UID change flow.
  - Cleanup is robust (`trap` + explicit final `rm`), reducing cross-test contamination.

