# Research: sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/default/useradd

Source group: `group-005602-2af0977eeae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-path tests, specifically under a `usermod` UID-change + shadow-rename failure scenario.
- Provides a deterministic `/etc/default/useradd` so account-management code reads known defaults during test setup/execution.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to ensure tests do not rely on host-valid shells.
- `GROUP=10`: fixed default group ID when `useradd -n` behavior is exercised.
- `HOME=/tmp`: forces predictable home base for created users.
- `INACTIVE=12`: sets password-expiry inactivity window.
- `EXPIRE=2007-12-02`: explicit default account expiration date (old/past value, useful for deterministic behavior).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate defaults are intentionally left to implicit behavior unless test overrides.

**Dependencies**
- Consumed by Shadow tools (`useradd` primarily; may influence broader account workflow in tests touching user defaults).
- Depends on parser/semantics of `/etc/default/useradd` in the tested Shadow version.

**Integration role**
- Lives under test-specific `config/etc/default/`, indicating isolated test environment injection rather than system-global config.
- Supports reproducible failure testing by removing host/environment variance in user default settings.

**Risks / edge cases**
- Hardcoded historical `EXPIRE` date may cause behavior differences if test logic unexpectedly validates “already expired” state.
- Fake shell path (`/bin/foobar`) can trigger unrelated failures if code under test starts validating shell existence.
- `GROUP=10` may conflict with assumptions in environments where numeric group mappings differ, if isolation is incomplete.

**Study notes**
- For this work item, focus on how `usermod` tests stage and mount this config before execution.
- Trace whether failure assertion is about rename atomicity/error handling, and verify this file is only a baseline fixture, not the primary failure trigger.

