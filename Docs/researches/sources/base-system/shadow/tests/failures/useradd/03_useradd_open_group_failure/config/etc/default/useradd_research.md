# Research: sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/default/useradd

Source group: `group-005472-236de3ecfced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in a failure-case scenario (`03_useradd_open_group_failure`).
- Provides deterministic `/etc/default/useradd` values so the test behavior is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path (likely to avoid host-dependent defaults).
- `GROUP=10`: default primary group used with `-n` per comments.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default expiry date (historical/static value for test determinism).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so behavior falls back to program defaults.

**Dependencies**
- Parsed by Shadow’s `useradd(8)` default-config reader for `/etc/default/useradd`.
- Behavior depends on test harness filesystem layout under `config/etc/...` (likely sandbox/chroot-style test environment).

**Integration role**
- Acts as input data for a negative-path test around group handling/opening.
- Ensures the failure is exercised with known `useradd` defaults rather than system-local settings.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) can introduce secondary failure causes if test setup doesn’t isolate that path from the targeted failure.
- Hard-coded `GROUP=10` is distro-convention-sensitive (comments mention Debian), so portability depends on fixture isolation.
- Old fixed `EXPIRE` date may trigger date-related behavior if the code path evaluates expiry during test execution.

**Study notes**
- Comments are valuable: they map defaults to `useradd` option semantics (`-n`, default user-group creation behavior).
- For debugging this test, verify which defaults are actually consumed in this specific failure path vs. merely present in fixture data.

