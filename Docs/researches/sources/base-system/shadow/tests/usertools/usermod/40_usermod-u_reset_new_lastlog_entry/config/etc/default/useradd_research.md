# Research: sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/config/etc/default/useradd

Source group: `group-008172-0b7566af9aae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by a `shadow` test case (`usermod` suite, scenario `40_usermod-u_reset_new_lastlog_entry`).
- Provides deterministic, nonstandard defaults so test behavior can verify how account-modification logic interacts with `useradd` defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell, useful for detecting whether defaults are read/applied.
- `GROUP=10`: default group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiration.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options indicate supported knobs but disabled in this fixture:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Consumed by shadow-utils tooling (`useradd`, and indirectly relevant to `usermod` test setup/expectations).
- Depends on parser behavior for `/etc/default/useradd` key-value format and date parsing for `EXPIRE`.

**Integration role**
- Lives under test-local `config/etc/default/useradd`, so it likely overlays/replaces system defaults in an isolated test environment.
- Helps ensure the `usermod -u`/lastlog-related test runs against controlled account defaults rather than host distro defaults.

**Risks / edge cases**
- Hardcoded historical date (`2007-12-02`) can force immediate-expired-account semantics; good for testing, risky if reused outside isolated tests.
- `SHELL=/bin/foobar` likely nonexistent; intentional for detection, but could break flows that assume executable shells.
- `GROUP=10` assumes test environment semantics for that GID; may differ across distros if not fully namespaced.

**Study notes**
- This is configuration-only (no logic), but values are intentionally “sharp” to expose hidden coupling.
- When analyzing related test scripts, check which fields are asserted vs merely inherited; especially whether `usermod` should preserve/reset defaults and how lastlog entries are impacted by UID changes.

