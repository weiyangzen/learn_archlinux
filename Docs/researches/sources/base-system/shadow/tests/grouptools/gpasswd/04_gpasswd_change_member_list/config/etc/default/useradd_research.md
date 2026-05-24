# Research: sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config/etc/default/useradd

Source group: `group-005760-8e29587cbca0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in Shadow’s `gpasswd` test scenario.
- Provides non-default, explicit values to validate account-creation behavior under controlled defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell, useful for detecting whether `useradd` consumes this file.
- `GROUP=10`: default primary group when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options (documenting supported knobs but inactive here).

**Dependencies**
- Parsed by `useradd(8)` logic in Shadow.
- Semantics depend on account/group database and date handling in surrounding test environment.

**Integration role**
- Lives under a specific `gpasswd` test case config tree; likely injected into isolated test rootfs/chroot so user/group operations observe deterministic defaults.
- Helps ensure group/member-list operations are tested with known account-creation defaults.

**Risks / edge cases**
- `EXPIRE` is a historical past date; if actively applied, created users may be immediately expired, which can cause brittle behavior if tests assume active accounts.
- Nonexistent shell path (`/bin/foobar`) can fail login/shell-validation paths, intentionally or accidentally.
- Numeric `GROUP=10` is distro/environment-sensitive if gid mappings differ.
- Date parsing may vary if locale/format assumptions change.

**Study notes**
- For debugging related failures, check whether test harness actually binds this file into the runtime `etc/default/useradd`.
- Correlate with `useradd -D` output inside the test environment to confirm defaults are loaded.
- Confirm whether the test intends these values to be exercised directly or only to verify isolation from host defaults.

