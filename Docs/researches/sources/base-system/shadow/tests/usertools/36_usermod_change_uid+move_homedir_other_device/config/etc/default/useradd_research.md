# Research: sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config/etc/default/useradd

Source group: `group-007452-4e66d38dba6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` defaults file (`/etc/default/useradd`) used in a specific usertools test scenario (`36_usermod_change_uid+move_homedir_other_device`).
- Provides deterministic, nonstandard defaults so test behavior is controlled and not host-dependent.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: forces an unusual default shell to verify config consumption rather than relying on system defaults.
- `GROUP=10`: default group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented reference options (not active in this fixture).

**Dependencies**
- Parsed by Shadow `useradd(8)` logic in test execution.
- Behavior depends on option interactions documented in comments (`-n`, `-g`) and on surrounding test harness that injects this config path.

**Integration role**
- Acts as controlled input for account creation defaults that can affect later `usermod`/home-move behavior in the same test flow.
- Ensures reproducible semantics for shell/group/home/expiry-related fields during setup before UID/home migration checks.

**Risks / edge considerations**
- Hardcoded `EXPIRE` in the past can trigger immediate-expiry behavior; intentional for testing but risky if reused outside fixture context.
- Nonexistent shell path (`/bin/foobar`) may fail validation in stricter environments unless test harness expects/mocks it.
- `HOME=/tmp` can increase collision or cleanup sensitivity during parallel tests if usernames are not unique.

**Study notes**
- Key detail to verify in source: exactly when `GROUP` applies (`-n` path) vs default user-private-group behavior.
- Track whether this fixture is read directly from test root or copied/chroot-mounted into runtime `/etc/default/useradd`.
- Compare with neighboring test fixtures to identify which defaults are specifically varied to isolate UID/home-move behavior.

