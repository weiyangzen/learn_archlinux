# Research: sources/base-system/shadow/tests/usertools/usermod/38_usermod-u_lastlog_not_created/config/etc/default/useradd

Source group: `group-008164-6af118c6620d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/38_usermod-u_lastlog_not_created/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod` test case `38_usermod-u_lastlog_not_created`.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and not influenced by host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell to validate config parsing/propagation rather than real login viability.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date, likely intentional for predictable test semantics).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults for those features are not explicitly asserted by this fixture.

**Dependencies**
- Consumed by Shadow user-management tooling (`useradd`, potentially indirectly by test setup around `usermod` scenarios).
- Depends on parser behavior for `/etc/default/useradd` key-value format.

**Integration role in test suite**
- Acts as environment input under `tests/.../config/etc/default/useradd`.
- Supports a test focused on `usermod -u` and lastlog creation behavior by pinning account defaults, reducing side effects from system/global config.

**Risks / edge cases**
- `EXPIRE` in the past could trigger account-state side effects if test logic unexpectedly evaluates expiry.
- Fake shell path (`/bin/foobar`) can break flows that validate shell existence; safe only if test scope avoids login/shell validation.
- `GROUP=10` may map differently across distros if any code under test consults real group DB rather than isolated fixtures.

**Study notes**
- For this test family, verify exactly which fields are read during setup vs ignored during `usermod -u`.
- Check whether lastlog behavior is expected to be independent of defaults like `SHELL`, `HOME`, and `EXPIRE`; if yes, these values mainly serve isolation noise.

