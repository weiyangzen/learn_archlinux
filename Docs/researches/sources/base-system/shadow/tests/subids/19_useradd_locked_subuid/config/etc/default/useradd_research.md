# Research: sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/default/useradd

Source group: `group-007052-b9301bbb8048`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/default/useradd`

- **Purpose**: Test fixture for `useradd(8)` defaults, scoped to the `shadow` test case `19_useradd_locked_subuid`. It supplies deterministic `/etc/default/useradd` values so test behavior does not depend on host defaults.
- **Important symbols/configuration**:
  - `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify default-shell handling is read from config rather than assumed.
  - `GROUP=10`: default primary group used with `-n`; comments clarify normal behavior vs explicit group behavior.
  - `HOME=/tmp`: default home base for account creation in this test environment.
  - `INACTIVE=12`: grace period after password expiry before permanent disable.
  - `EXPIRE=2007-12-02`: default account expiry date (fixed historical date).
  - `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behaviors not enabled here.
- **Dependencies**: Consumed by `useradd` from the shadow suite; semantics depend on `useradd(8)` parsing rules for `/etc/default/useradd`.
- **Integration role**: Acts as controlled input in the locked-subuid test scenario, shaping account defaults that can affect user creation side effects and validation assertions.
- **Risks/edge cases**:
  - `/bin/foobar` may not exist, which can trigger failures or specific fallback/error paths.
  - Expire date in the past can force immediate-expired-account behavior, potentially coupling tests to date-handling logic.
  - `GROUP=10` assumes that numeric GID handling is valid in the test namespace/environment.
- **Study notes**:
  - Compare this fixture against neighboring `subids/*/config/etc/default/useradd` files to identify which fields are varied per scenario.
  - Correlate with the test script/assertions for `19_useradd_locked_subuid` to see which defaults are intentionally exercised vs incidental.

