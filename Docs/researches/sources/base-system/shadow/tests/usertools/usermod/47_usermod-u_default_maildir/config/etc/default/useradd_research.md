# Research: sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/default/useradd

Source group: `group-008202-e48430a61786`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod/useradd` behavior, overriding `/etc/default/useradd` defaults in scenario `47_usermod-u_default_maildir`.
- Provides deterministic non-standard defaults (shell, home, group, aging fields) so the test can verify option/default resolution reliably.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default login shell.
- `GROUP=10`: default primary group when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: account default expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references (not active in this fixture).

**Dependencies**
- Consumed by Shadow tools (`useradd`, potentially `usermod` logic interacting with defaults) via `/etc/default/useradd` parsing.
- Depends on test harness mounting/using this path as the active config for the test case.
- Effective behavior may also depend on `/etc/login.defs`, NSS/group database, and filesystem state (`/tmp`, shell path existence).

**Integration role**
- Acts as per-test configuration input inside the repository’s source-level test suite.
- Helps validate precedence between command-line flags and configured defaults, especially around home/maildir-related behavior implied by test directory naming.

**Risks / edge cases**
- `EXPIRE` is a historical past date; if interpreted literally, created accounts may be immediately expired, which can affect assertions if test expectations are not tightly scoped.
- `SHELL=/bin/foobar` likely does not exist; tests must avoid requiring executable shell validity unless that is the assertion target.
- `GROUP=10` is distro/environment-sensitive unless group DB is fully controlled in test environment.
- `HOME=/tmp` can cause collisions if isolation is weak.

**Study notes**
- In follow-up, confirm in the matching test script what exact field is asserted (maildir/default-home/default-shell/etc.) to separate intentional “weird” values from behavior under test.
- Check parser expectations for date format and whether empty/commented keys are ignored consistently.

