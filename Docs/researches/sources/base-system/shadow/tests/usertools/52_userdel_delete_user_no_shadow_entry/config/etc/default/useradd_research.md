# Research: sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry/config/etc/default/useradd

Source group: `group-007516-020ed2cda755`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usertools` suite, providing a custom `/etc/default/useradd` during `52_userdel_delete_user_no_shadow_entry`.
- Establishes deterministic defaults so user-management behavior can be exercised under non-standard account defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell path.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented guidance, not active settings.

**Dependencies**
- Consumed by `useradd(8)` semantics in Shadow tooling.
- Relies on test harness mounting/redirecting this file as effective `etc/default/useradd`.
- Interacts indirectly with group/account state (`/etc/group`, passwd/shadow handling) via `useradd`/`userdel` flows.

**Integration role**
- Supports a negative/edge test around deleting a user lacking a shadow entry by ensuring account defaults are controlled and reproducible.
- Helps isolate deletion logic from host defaults by pinning shell/home/group/expiry parameters.

**Risks**
- Very old `EXPIRE` date can force immediate-expiry behavior if account creation is part of setup, potentially masking unrelated failures.
- `SHELL=/bin/foobar` may trigger validation/path issues if tests unexpectedly execute login-shell checks.
- `GROUP=10` assumes a meaningful group mapping in the test environment; mismatch can introduce fixture brittleness.

**Study notes**
- For this test family, verify whether account creation happens before `userdel`; if yes, expiry/shell defaults may influence setup state.
- Compare with neighboring test fixtures to identify which defaults are intentionally varied vs. inherited baseline.
- Track whether the test harness copies this file verbatim or merges with existing defaults, since merge behavior changes effective config.

