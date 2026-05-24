# Research: sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/default/useradd

Source group: `group-006021-cf73d342168b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow tools: a synthetic `/etc/default/useradd` used in an isolated test config tree.
- In this work item (`groupadd ... -K GID_MIN`), it primarily provides controlled baseline system defaults around account creation behavior.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value.
- `GROUP=10`: default primary group when `useradd -n` behavior is relevant.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Parsed by Shadow `useradd` defaults handling (`/etc/default/useradd` semantics).
- Coexists with other test config files in the same fixture tree (for end-to-end tool behavior under controlled `/etc`).

**Integration role in this test area**
- Even though the test target is `groupadd -K GID_MIN`, this file helps make the fixture environment complete and deterministic.
- The unusual values appear useful as sentinels to detect accidental coupling to `useradd` defaults during group-related test flows.

**Risks / caveats**
- If test harnesses unintentionally invoke account-creation paths, odd values (`/bin/foobar`, old `EXPIRE`) could trigger failures that look unrelated to `groupadd`.
- Comment drift risk: comments describe Debian-like defaults, but effective values are intentionally non-default for testing.

**Study notes**
- For `groupadd -K GID_MIN` behavior, verify actual source of `GID_MIN` precedence (typically `login.defs` and `-K` override), since this file likely is not the primary control point.
- Keep this file in mind as environment noise control, not the main logic driver for GID allocation tests.

