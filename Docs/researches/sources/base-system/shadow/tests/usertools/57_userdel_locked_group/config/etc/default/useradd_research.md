# Research: sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config/etc/default/useradd

Source group: `group-007536-995919704c08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults, scoped to the `57_userdel_locked_group` usertools test scenario.
- Provides deterministic non-system defaults so the test can verify behavior without relying on host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell, useful to detect whether defaults are actually consumed.
- `GROUP=10`: fixed fallback primary group when `-n` behavior is involved.
- `HOME=/tmp`: default home root for created accounts in this test context.
- `INACTIVE=12`: grace period (days) after password expiry before disable.
- `EXPIRE=2007-12-02`: explicit account expiration default (historical date, likely deliberate test input).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so related behavior should remain default/off unless overridden elsewhere.

**Dependencies**
- Parsed by shadow’s `useradd` tooling (or test wrappers invoking it).
- Semantics depend on shadow config parsing and date handling rules.
- Interacts with test-provided `/etc` layout under this fixture path, not production `/etc`.

**Integration role**
- Acts as part of a test-local fake root/config tree for user management commands.
- Supports reproducible behavior in the locked-group deletion test by pinning account creation defaults that may affect subsequent `userdel`/group state assertions.

**Risks / edge cases**
- `EXPIRE=2007-12-02` can immediately create expired accounts; tests may pass only because they expect this or avoid login/auth paths.
- `SHELL=/bin/foobar` may fail in flows validating executable shells if not mocked/ignored.
- `GROUP=10` assumes fixture group database maps GID 10 meaningfully; mismatch can cause fragile failures.

**Study notes**
- For this test family, verify companion fixture files (`passwd`, `group`, possibly `login.defs`) to understand why these specific defaults are chosen.
- Check whether assertions depend on account creation side effects (home/mail/skel) versus purely deletion/locking logic.

