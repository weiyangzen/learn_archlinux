# Research: sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/userdel.test

Source group: `group-008013-44aceb644dbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/config.txt`
- **Purpose:** Declares precondition for this scenario: test user `foo` must already exist.
- **Important symbols/config:** Single requirement line `user foo exists`; likely consumed by the shared test harness to seed/validate account state.
- **Dependencies:** Depends on harness behavior (not shown here) that interprets this config format.
- **Integration role:** Minimal fixture metadata for the `userdel` symlink-home regression/safety test.
- **Risks:** If harness parsing changes or user setup is skipped, the main test script will fail in setup steps (`chown`, `userdel`).
- **Study notes:** Treat this file as scenario contract, not logic; check sibling tests to confirm all accepted config directives.

### `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/userdel.test`
- **Purpose:** Verifies `userdel -r foo` does **not** delete a home directory when `/home/foo` is a symlink, while still removing account entries and mail spool.
- **Important symbols/config:**
  - `set -e` for strict failure behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config` manage system account files for isolated testing.
  - Failure trap restores config and cleans `/var/mail/foo`, `/home/foo`, `/home/foo2`.
  - Expects `userdel -r foo` to fail with status `12`.
  - Validates stderr against fixture `data/userdel.err`.
  - Verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture files via `compare_file.pl`.
  - Confirms `/home/foo` symlink and `/home/foo2/file` remain; `/var/mail/foo` is removed.
- **Dependencies:** POSIX shell, `userdel`, `diff`, `chown`, filesystem paths `/home` and `/var/mail`, harness scripts, Perl comparator script, and `data/*` expected outputs.
- **Integration role:** Safety regression test in Shadow’s user tools suite: ensures recursive deletion behavior avoids following/removing symlink targets.
- **Risks:**
  - Assumes specific `userdel` exit code (`12`) and exact stderr text; can be brittle across versions/localization.
  - Touches real system-like paths and account DB files; requires controlled test environment and suitable privileges.
  - Cleanup relies on trap path correctness; partial failures could leave artifacts.
- **Study notes:** Key behavior under test is split outcome: account removed + mail removed, but symlinked home target preserved. If behavior changes, update both status/error fixtures and account-file expectations together.

