# Research: sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/config/etc/default/useradd

Source group: `group-006167-2b33af41c6e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` grouptools scenario `groupmod_change_gid_change_primary_group`.
- Provides a controlled `/etc/default/useradd` so account/group behavior is deterministic during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default shell (likely intentional to verify config propagation or avoid host defaults).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source).
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle).

**Dependencies**
- Parsed by `useradd(8)` from `shadow`.
- Semantics depend on user/group database state in the test root (`/etc/group`, `/etc/passwd` fixtures).
- Indirectly relevant to `groupmod` test because user primary-group setup affects how GID changes are validated.

**Integration role**
- Acts as baseline account-creation policy in this test environment.
- Ensures reproducible initial user/group attributes before `groupmod` operations (especially primary group/GID transition checks).

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail if test unexpectedly validates shell existence rather than config value.
- `EXPIRE=2007-12-02` is historically expired; if account expiry is exercised, users may be immediately expired.
- `GROUP=10` assumes group ID 10 exists in fixture data; missing group would change failure mode.

**Study notes**
- Verify where this file is mounted/read in the test harness (chroot/test root vs host).
- Cross-check paired fixtures (`/etc/group`, `/etc/passwd`, test script assertions) to see whether `GROUP=10` and `EXPIRE` are actually exercised or just inert defaults.
- For behavior tracing, inspect `useradd` option precedence (`-g`, `-n`, defaults file).

