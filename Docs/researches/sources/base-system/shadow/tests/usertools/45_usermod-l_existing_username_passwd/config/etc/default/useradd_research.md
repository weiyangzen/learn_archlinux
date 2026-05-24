# Research: sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config/etc/default/useradd

Source group: `group-007488-9b4452b6fc8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd`, supplying deterministic defaults used by `useradd(8)` in this test environment.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for newly created users.
- `GROUP=10`: default primary group only when `-n` is used (per comments).
- `HOME=/tmp`: base/default home directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- Optional but commented controls: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Parsed by shadow `useradd` logic (and related account-creation paths).
- Behavior is option-dependent (`-n`, `-g`, etc.) as documented in inline comments.

**Integration role**
- Provides controlled defaults under `tests/usertools/.../config/etc/default/`, likely injected into test runtime to avoid host `/etc/default/useradd` variability.
- Helps ensure repeatable account metadata during test setup around user/username operations.

**Risks / edge considerations**
- Intentionally unusual/stale values (`/bin/foobar`, old `EXPIRE` date) can create immediate-expiry or invalid-shell outcomes if reused outside isolated tests.
- `GROUP=10` and `HOME=/tmp` may mask real-world distro defaults and could affect assumptions in adjacent tests.
- Commented `SKEL`/mail-spool settings mean those behaviors are not exercised by this fixture unless overridden elsewhere.

**Study notes**
- This file is mostly about environment control, not production policy.
- For debugging failures, verify whether test harness actually binds this file into `useradd`’s config path and whether CLI flags override these defaults.

