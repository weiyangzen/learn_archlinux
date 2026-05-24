# Research: sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/default/useradd

Source group: `group-006211-96f916f37ea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` grouptools scenario `13_groupmod_change_gid_error_used_GID`.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic, independent of host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional fixture value to verify config parsing and isolation from real system shell defaults.
- `GROUP=10`: default primary group used with `useradd -n`; relevant to group/GID-related test setups.
- `HOME=/tmp`: default home base for created users in test context.
- `INACTIVE=12`: default days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date for reproducibility).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so defaults are not explicitly overridden.

**Dependencies**
- Consumed by `useradd(8)` behavior in the test environment.
- Interacts indirectly with group state used by `groupmod` tests (via user/group creation defaults).
- Depends on test harness mounting/using this file as `/etc/default/useradd` inside the scenario.

**Integration role**
- Supports a `groupmod` error-path test (changing to an already-used GID) by stabilizing account-creation defaults that may be part of preconditions.
- Prevents host distro differences in `useradd` defaults from altering expected test outcomes.

**Risks**
- Historical `EXPIRE` date can cause account-creation side effects if a test unexpectedly relies on active accounts.
- Invalid shell path (`/bin/foobar`) may break steps that assume a runnable login shell.
- `GROUP=10` is distro-sensitive if tests leak outside isolated fixtures.

**Study notes**
- In this scenario, treat the file as **test data**, not production guidance.
- When debugging failures, confirm whether `useradd` actually loaded this fixture versus host `/etc/default/useradd`.
- Check whether failures come from fixture side effects (expiry/shell) versus the intended GID-collision logic.

