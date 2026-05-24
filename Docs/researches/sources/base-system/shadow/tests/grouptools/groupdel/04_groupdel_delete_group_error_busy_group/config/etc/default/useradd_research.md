# Research: sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/config/etc/default/useradd

Source group: `group-006131-1fb2b7631977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `grouptools/groupdel` test case `04_groupdel_delete_group_error_busy_group`.  
It provides a controlled `/etc/default/useradd` configuration so test behavior is deterministic when user/group operations are exercised around a “busy group” deletion failure path.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell value; likely intentional to confirm config parsing/propagation without requiring a valid interactive shell.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home directory base for created users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: explicit default account expiry date (fixed historical date).
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow user/group utilities (`useradd` defaults reader).
- Used indirectly by the test harness under this scenario directory; depends on test setup that mounts/copies this file into the test root’s `etc/default/useradd`.

### Integration role
Part of scenario-specific config injection for integration-style tests in Shadow’s grouptools suite.  
It helps isolate `groupdel` behavior from host system defaults by pinning useradd defaults in the test environment.

### Risks / gotchas
- Historical `EXPIRE` date can cause immediate-expiry semantics if account creation is involved; good for deterministic edge behavior but risky if reused outside tests.
- Fake shell path (`/bin/foobar`) can break login-related flows if the fixture leaks into non-target tests.
- `GROUP=10` assumes a test-local group mapping; not portable to real systems without controlled `/etc/group`.

### Study notes
- For this specific `groupdel` “busy group” case, check whether user creation in setup uses `-n` or defaults influenced by this file.
- Compare sibling fixtures in adjacent test cases to identify which fields are varied to trigger different error paths.
- Validate in harness code whether commented options are intentionally ignored or toggled in other scenarios.

