# Research: sources/base-system/shadow/tests/grouptools/groupmod/14_groupmod_change_group_name_error_used_name/config/etc/default/useradd

Source group: `group-006215-3d03198fc6e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/14_groupmod_change_group_name_error_used_name/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults inside a `groupmod` error-case test environment (`change_group_name_error_used_name`).
- Provides deterministic account-creation defaults so surrounding setup steps behave predictably.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; likely a sentinel to ensure fixture values are actually consumed.
- `GROUP=10`: default primary group when `useradd -n` path is used.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: fixed default expiry date (static, intentionally old for deterministic behavior).
- Commented knobs (`SKEL`, `CREATE_MAIL_SPOOL`) indicate optional behaviors explicitly left disabled/unset in this fixture.

**Dependencies**
- Consumed by Shadow’s `useradd(8)` logic via `/etc/default/useradd`.
- Depends on test harness mounting/copying this file into the test root under `config/etc/default/useradd`.

**Integration role**
- Indirect support file for a `groupmod` test: not a `groupmod` config itself, but can affect any preparatory user/group creation done by test scripts.
- Helps keep environment reproducible across runs and hosts.

**Risks / caveats**
- Nonexistent shell (`/bin/foobar`) can fail in environments where shell validity is enforced.
- Hardcoded historical `EXPIRE` date may trigger immediate-expiry behavior if the test unexpectedly inspects account aging.
- `GROUP=10` assumes group-ID semantics that may differ from host defaults if isolation is incomplete.

**Study notes**
- Verify where this fixture is injected (test root/chroot/container) and whether host `/etc/default/useradd` is fully isolated.
- Check the specific `14_groupmod_change_group_name_error_used_name` script to see whether any `useradd` invocation actually relies on these defaults or if this file is inert in this case.

