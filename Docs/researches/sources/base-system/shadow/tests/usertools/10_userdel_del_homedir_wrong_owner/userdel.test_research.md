# Research: sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/userdel.test

Source group: `group-007346-29ab4e22c387`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/config.txt`

- **Purpose**: Declares the fixture precondition for this test case: user `foo` must exist before `userdel.test` runs.
- **Important symbols/configuration**: Single directive `user foo exists`.
- **Dependencies**: Consumed by the shadow test harness (not shown here) that provisions users/groups before test execution.
- **Integration role**: Ensures deterministic setup so the test can focus on `userdel -r` behavior when home ownership is wrong.
- **Risks**: If harness parsing changes or fixture creation fails, the shell test will fail for setup reasons rather than behavior under test.
- **Study notes**: This file is intentionally minimal; all behavioral assertions are in `userdel.test`.

### FILE: `sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/userdel.test`

- **Purpose**: Verifies `userdel -r foo` does **not** delete `/home/foo` when that directory is not owned by `foo`, while still removing account entries and mail spool.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failure.
  - Harness imports: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Exit trap initially marks failure + cleanup; cleared on success.
  - Expected failure status: `12`.
  - Expected stderr checked with `diff -au data/userdel.err tmp/userdel.err`.
  - Account DB checks via `../../common/compare_file.pl` against `data/{passwd,group,shadow,gshadow}`.
- **Dependencies**:
  - System tools: `userdel`, `chown`, `diff`, shell coreutils.
  - Writable system paths: `/etc/*`, `/home/foo`, `/var/mail/foo`.
  - Test data files under local `data/` and temp output under `tmp/`.
- **Integration role**:
  - Negative-path regression test for `usertools/userdel` semantics and safety.
  - Confirms partial-success behavior: account removal + mail spool deletion, but home directory retained due to ownership mismatch.
- **Risks**:
  - Hard-coded status `12` may vary across implementations/versions and cause brittle failures.
  - Assumes mail spool path `/var/mail/foo`; distro/path differences could break portability.
  - Uses real system locations and privileged operations; isolation/containerization is required to avoid host damage.
  - `set -e` plus compound command logic is deliberate but fragile if refactored.
- **Study notes**:
  - Test intentionally sets `/home/foo` owner to `root:root` before deletion attempt.
  - The command is expected to fail, but state transitions are still asserted in detail (stderr + DB files + filesystem side effects).

