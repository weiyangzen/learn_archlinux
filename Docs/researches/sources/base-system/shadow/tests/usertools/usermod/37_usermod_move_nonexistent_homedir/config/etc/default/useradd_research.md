# Research: sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/config/etc/default/useradd

Source group: `group-008160-95d6492d65c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case (`37_usermod_move_nonexistent_homedir`).  
It provides a controlled `useradd` defaults file so account-related behavior is deterministic during test execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default shell, useful to verify defaults are read from config rather than host system assumptions.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default home base path for account creation.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow tooling (`useradd`/possibly `usermod` flows in tests) via `/etc/default/useradd` semantics.
- Relies on parser behavior for key-value lines and comment handling.

### Integration role
Part of an isolated test config tree under a specific `usermod` scenario.  
It helps validate behavior when moving home directories (including nonexistent homes) without interference from real system defaults.

### Risks / edge cases
- Hardcoded historical date (`2007-12-02`) can force immediate-expired account semantics if code path evaluates it.
- Fake shell path (`/bin/foobar`) may trigger failures if a test unexpectedly validates shell existence.
- `HOME=/tmp` may mask bugs tied to normal `/home/*` layouts.
- `GROUP=10` is distro-sensitive in real systems; safe in fixtures but not portable as a real default assumption.

### Study notes
- Compare this fixture with sibling test configs to see which defaults are intentionally varied per scenario.
- Trace test harness setup to confirm how this file is mounted/injected as `/etc/default/useradd`.
- Verify whether the target test asserts on home-move behavior only, or also on account metadata affected by `EXPIRE`/`INACTIVE`.

