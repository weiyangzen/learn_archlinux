# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config/etc/default/useradd

Source group: `group-007668-8556b70769ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside the `chpasswd-PAM/31_chpasswd_locked_shadow` test scenario.
- Provides deterministic, non-production defaults so account creation behavior is predictable during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to verify defaults are read rather than relying on host system defaults.
- `GROUP=10`: fixed default primary group when `-n` mode is involved (per comments).
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: hardcoded expiry date in the past, forcing expiry-related behavior.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so those defaults are not explicitly overridden in this fixture.

**Dependencies**
- Consumed by shadow-utils tooling (`useradd`) and whatever test harness sets this file as `/etc/default/useradd` in the test environment.
- Semantics depend on `useradd` option handling (`-n`, `-g`) and account aging logic.

**Integration role**
- Part of a test-local pseudo-`/etc` tree under `config/etc/default/`.
- Supports validating interactions among `useradd` defaults, password/account state, and PAM/chpasswd behavior in the locked-shadow test case.

**Risks / edge cases**
- If accidentally used outside isolated test env, it can create unusable accounts (`/bin/foobar`, expired date, `/tmp` home).
- Date-sensitive expectations: `EXPIRE=2007-12-02` is permanently historical and may drive immediate-expiry paths.
- Commented options may cause behavior differences across platforms/build configs if tool defaults vary.

**Study notes**
- Correlate this fixture with the test script/assertions in `31_chpasswd_locked_shadow` to see which fields are asserted vs incidental.
- Check whether the harness bind-mounts/copies this into runtime `/etc/default/useradd`; that determines true coverage of these defaults.
- Verify whether the test relies on `GROUP=10` specifically or just on “non-host-default” behavior.

