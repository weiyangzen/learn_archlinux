# Research: sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config/etc/default/useradd

Source group: `group-005940-5fbd08023a56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `gpasswd` test scenario: provides a custom `/etc/default/useradd` so account-creation defaults are deterministic during the test run.
- Encodes nonstandard defaults (e.g., shell, home, expiry settings) to validate behavior under explicit configuration.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for `useradd`.
- `GROUP=10`: default primary group when `-n` mode behavior relies on configured group fallback.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented but relevant knobs:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` logic in Shadow tools.
- Indirectly affects any test steps that create users before/around `gpasswd` admin-list changes.
- Depends on test environment honoring this file as `/etc/default/useradd`.

**Integration role**
- Lives under `tests/grouptools/gpasswd/.../config`, indicating it is injected as test-local system config.
- Helps isolate test behavior from host defaults by pinning account creation parameters.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be intentionally invalid/nonexistent; useful for robustness checks but can break flows that require executable shells.
- `EXPIRE=2007-12-02` is long in the past, so newly created accounts may start expired depending on test path.
- `HOME=/tmp` can cause collisions or cleanup issues if multiple users/tests run concurrently.
- `GROUP=10` assumes group ID semantics that may vary outside controlled fixtures.

**Study notes**
- Verify in the related test script whether user creation is part of preconditions for `gpasswd` admin changes.
- Check if the test asserts behavior impacted by expired/inactive defaults vs merely needing deterministic parsing.
- Compare with neighboring test fixture configs to identify which values are essential versus stress-oriented.

