# Research: sources/base-system/shadow/tests/grouptools/groupmod/08_groupmod_change_group_name_no_gshadow_file/config/etc/default/useradd

Source group: `group-006191-dd33047fc359`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/08_groupmod_change_group_name_no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` inside a `groupmod` test scenario (`change_group_name_no_gshadow_file`).
- Provides deterministic `useradd` defaults in the test environment so account/group-related tool behavior is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to verify code reads config as-is rather than assuming common shells.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

**Dependencies**
- Consumed by Shadow utilities that parse `/etc/default/useradd` (primarily `useradd` and shared config-reading codepaths).
- Depends on test harness mounting this file under a synthetic `/etc` tree for the case.

**Integration role**
- Part of the test case’s config snapshot; helps ensure stable environment even if host defaults differ.
- In a `groupmod`-focused test, this file likely serves as ambient system config rather than the direct object under test.

**Risks / edge cases**
- The old `EXPIRE` date (`2007-12-02`) can trigger expiry-related behavior if test logic unexpectedly touches account creation paths.
- Nonexistent shell path (`/bin/foobar`) may cause failures if any step validates shell executability instead of only parsing defaults.
- `GROUP=10` may collide with assumptions if fixture `/etc/group` content diverges.

**Study notes**
- Cross-check this fixture against sibling files in the same test case (`/etc/group`, `/etc/passwd`, presence/absence of `/etc/gshadow`) to confirm whether `useradd` config is merely inert context.
- If debugging failures, verify which binaries in the test actually read `/etc/default/useradd`; not all `groupmod` paths should.

