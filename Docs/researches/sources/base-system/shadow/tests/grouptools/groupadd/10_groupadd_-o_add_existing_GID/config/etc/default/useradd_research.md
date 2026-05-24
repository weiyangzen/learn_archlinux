# Research: sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/config/etc/default/useradd

Source group: `group-006048-0fb4f5847227`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `groupadd` test scenario `10_groupadd_-o_add_existing_GID`.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and not affected by host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard default shell, useful to verify config parsing/isolation.
- `GROUP=10`: default group ID when `useradd -n` is used; relevant to group/user default interaction.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password inactivity grace period (days) before disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (documented but inactive).

**Dependencies**
- Consumed by Shadow `useradd(8)` logic that reads `/etc/default/useradd`.
- Indirectly tied to grouptools test harness layout under `config/etc/default/...`, which likely stages this file into a test root.

**Integration role in this test**
- Even though this is a `groupadd`-focused case, fixture-level account defaults help ensure surrounding account/group tool behavior remains reproducible.
- `GROUP=10` is the most likely value intersecting with existing-GID scenarios by setting deterministic default group behavior.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is long-expired; if any test path creates users, they may be immediately expired depending on code path.
- Fake shell path (`/bin/foobar`) could fail account creation/login-shell validation if such validation is active in tested code paths.
- If harness accidentally leaks this file outside isolated test root, host/useradd behavior could be impacted.

**Study notes**
- Confirm in harness setup where this file is bind-mounted/copied and whether `groupadd` test actually triggers `useradd` defaults.
- Check whether this case asserts behavior specifically around `GROUP=10` or just uses a shared fixture template.
- Track parsing expectations: date format (`YYYY-MM-DD`) and integer fields (`GROUP`, `INACTIVE`) are useful for negative/format tests.

