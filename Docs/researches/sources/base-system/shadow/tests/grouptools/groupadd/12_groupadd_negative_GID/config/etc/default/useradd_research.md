# Research: sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/default/useradd

Source group: `group-006056-15ac76d7c865`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s default `useradd` config file format/values, placed under a `groupadd` negative-GID test scenario.
- Provides deterministic `/etc/default/useradd` content so test environment behavior is controlled.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell value.
- `GROUP=10`: default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date (hardcoded past date).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

**Dependencies**
- Consumed by `useradd(8)` via `/etc/default/useradd` semantics.
- Indirect dependency on Shadow tools/parser handling key-value defaults and comments.

**Integration role**
- Acts as environment/config input in the test tree for `grouptools/groupadd/12_groupadd_negative_GID`.
- Likely ensures surrounding account-management defaults are fixed while the test targets `groupadd` negative GID behavior.

**Risks / edge considerations**
- Odd fixture values (`/bin/foobar`, past `EXPIRE`, `HOME=/tmp`) can cause surprising failures if reused outside isolated tests.
- Confusion risk: file lives in a `groupadd` test path but settings are for `useradd`; maintainers may assume direct relevance to `groupadd`.

**Study notes**
- Check sibling test cases for whether this same fixture is reused or overridden.
- Verify which fields are actually read during this specific test; many entries may be intentional noise to test isolation.

