# Research: sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/default/useradd

Source group: `group-006139-100b3dc5601c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `groupdel` test case `06_groupdel_delete_group_error_locked_group`.
- Provides a synthetic `/etc/default/useradd` so tooling in the test environment has deterministic `useradd` defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure tests do not depend on real system shells.
- `GROUP=10`: default primary group id when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date (old fixed date, likely for stable parsing behavior).
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` indicate optional defaults not active in this fixture.

**Dependencies**
- Consumed by Shadow `useradd(8)` behavior in test setup/runtime.
- Depends on parser expectations for `/etc/default/useradd` key-value format.

**Integration role**
- Sits under test-specific `config/etc/default/`, so it is part of isolated test environment provisioning.
- Supports reproducible preconditions for the `groupdel` locked-group error scenario, even if `groupdel` itself is the target command.

**Risks / fragility**
- Hardcoded legacy values (`EXPIRE` date, fake shell) could break if validation rules become stricter.
- `GROUP=10` and `HOME=/tmp` may encode distro assumptions; portability risk across environments or future test harness changes.
- If tests implicitly rely on these defaults, behavior may be non-obvious when debugging failures.

**Study notes**
- Cross-check with `man useradd` and Shadow source that reads `/etc/default/useradd` to confirm which fields are actually exercised by this test.
- Verify whether this file is only environmental noise or an asserted input for setup steps in `06_groupdel_delete_group_error_locked_group`.

