# Research: sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config/etc/default/useradd

Source group: `group-007879-31bf1f1423f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in shadow’s `46_useradd-G_UID_duplicate` test scenario.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and not affected by host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default shell to verify `useradd` reads this file.
- `GROUP=10`: default group ID used when `-n` is specified.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented documentation (not active).

**Dependencies**
- Consumed by `useradd(8)` logic that parses `/etc/default/useradd`.
- Behavior also depends on user/group database state (e.g., available GID/UID mappings) in the surrounding test harness.

**Integration role**
- Lives under test-local `config/etc/default/useradd`, indicating it is injected into the test environment for this specific case.
- Supports validation of option/default interactions in a duplicate-UID-focused test (`-G` + UID duplicate scenario per directory name), while keeping other defaults explicit.

**Risks / edge considerations**
- `EXPIRE=2007-12-02` is intentionally old; if assertions are not scoped, this can trigger immediate expiry semantics.
- `SHELL=/bin/foobar` may fail validity checks if test unexpectedly enforces shell existence.
- `GROUP=10` assumes that GID 10 is meaningful/available in the test’s synthetic passwd/group setup.

**Study notes**
- For this test family, treat this file as authoritative for default-field expectations.
- When analyzing failures, separate effects caused by CLI flags from defaults sourced here (especially shell/home/group/expiry fields).

