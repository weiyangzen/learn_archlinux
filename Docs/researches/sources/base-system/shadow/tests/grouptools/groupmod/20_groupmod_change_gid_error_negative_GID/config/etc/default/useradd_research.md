# Research: sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/default/useradd

Source group: `group-006238-ff95d463321c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s grouptools test case `20_groupmod_change_gid_error_negative_GID`.
- Provides a deterministic `/etc/default/useradd` so test behavior is isolated from host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to detect whether code blindly consumes defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` (left unset, so default program behavior applies).

**Dependencies**
- Consumed by `useradd(8)` logic in Shadow during test setup/execution.
- Indirectly relevant to `groupmod` test flow if users/groups are created as prerequisites in the same harness.

**Integration role in this test**
- Lives under test-local `config/etc/default/useradd`, implying the test harness likely overlays or chroots this config.
- Ensures stable defaults while validating negative-GID error handling in `groupmod`, reducing environmental noise.

**Risks / edge cases**
- If harness accidentally uses host `/etc/default/useradd` instead of this fixture, results become non-reproducible.
- `EXPIRE` is a historical date; any user creation using this default may produce immediately expired accounts, which can affect setup steps.
- Invalid shell path (`/bin/foobar`) could break flows that validate shell existence.

**Study notes**
- Verify in surrounding test scripts how this file is injected (bind mount/chroot/env override).
- Confirm whether `useradd` is actually invoked in this case or file is just part of shared fixture layout.
- Check if negative-GID assertion is strict on `groupmod` argument parsing vs. side effects from account defaults.

