# Research: sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config/etc/default/useradd

Source group: `group-007448-124a9223303b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s user tools tests, specifically the `35_usermod-u_invalid_UID` scenario.
- Provides a controlled `/etc/default/useradd` baseline so test behavior is deterministic, independent of host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard default shell value.
- `GROUP=10`: default group ID used when relevant flags (notably `-n`) influence group behavior.
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: default inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd`/related Shadow utilities during test execution.
- Semantics depend on Shadow’s parser for `/etc/default/useradd` and date/UID/account-policy handling in user management tools.

**Integration role in test suite**
- Lives under test-local `config/etc/default/useradd`, indicating sandboxed config injection for this specific test case.
- Supports regression-style validation by forcing predictable defaults that may interact with UID modification flows (`usermod -u`) and account metadata.

**Risks / edge cases**
- `SHELL=/bin/foobar` likely does not exist; this is intentional for robustness but could mask failures if tests accidentally depend on valid shell existence.
- `EXPIRE=2007-12-02` is far in the past; may trigger immediate expiry logic and side effects unrelated to UID handling if not isolated correctly.
- `GROUP=10` and `HOME=/tmp` may collide with host assumptions if test isolation is incomplete.

**Study notes**
- When analyzing failures in this test, first verify whether behavior comes from invalid UID handling or from these intentionally “hostile” defaults.
- Cross-check how this config is mounted/loaded in the harness to ensure it overrides system `/etc/default/useradd` as intended.


