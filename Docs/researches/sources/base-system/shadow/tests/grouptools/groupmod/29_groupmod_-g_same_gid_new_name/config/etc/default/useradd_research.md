# Research: sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/default/useradd

Source group: `group-006269-fae42d32601a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults inside a Shadow test scenario (`groupmod` case).
- Provides a controlled `/etc/default/useradd` so account/group creation behavior is deterministic during test setup.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard shell value; useful as a sentinel in tests.
- `GROUP=10`: default primary group when `useradd -n` is used (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: grace period after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented optional keys:
  - `SKEL` for skeleton files source.
  - `CREATE_MAIL_SPOOL` for mailbox creation behavior.

**Dependencies**
- Parsed by Shadow’s `useradd(8)` behavior for `/etc/default/useradd`.
- Semantics reference Debian/adduser-style concepts in comments (`DHOME`, `USERS_GID`, etc.), but this file itself is plain key-value config.

**Integration role**
- Lives under a `groupmod` test case path; likely part of shared environment config used while preparing users/groups before validating `groupmod -g ...` behavior.
- Helps ensure group/user defaults do not vary with host system configuration.

**Risks / caveats**
- Values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE` date) and unsafe for real systems.
- If this fixture leaks into non-test execution, account creation could fail or produce expired/invalid accounts.
- Comments describe option interactions (`-n`, `-g`); test readers should verify actual code-path precedence in current Shadow version.

**Study notes**
- Confirm how `useradd` in this test harness consumes `/etc/default/useradd` versus CLI flags.
- Check whether this specific `groupmod` test actually relies on `GROUP`/`EXPIRE` or just carries a standard fixture blob.
- Compare with neighboring test configs for differences that drive case-specific behavior.

