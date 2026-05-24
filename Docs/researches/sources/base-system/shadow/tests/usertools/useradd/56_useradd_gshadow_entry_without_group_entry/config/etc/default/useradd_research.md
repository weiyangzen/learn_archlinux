# Research: sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config/etc/default/useradd

Source group: `group-007919-95b76f121e54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` default configuration in a Shadow test case (`56_useradd_gshadow_entry_without_group_entry`). It supplies deterministic defaults so the test can validate behavior when group database state is inconsistent (gshadow entry without matching group entry).

### Important symbols / configuration
- `SHELL=/bin/foobar`: forces a nonstandard default shell to verify `useradd` consumes configured shell defaults.
- `GROUP=10`: default GID when `-n` is used; comments clarify normal behavior is per-user primary group creation unless `-n`/`-g` alter it.
- `HOME=/tmp`: sets default home base path for predictable test filesystem effects.
- `INACTIVE=12`: default inactive days after password expiration.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented knobs, documenting optional behavior not enabled in this fixture.

### Dependencies
- Parsed by Shadow `useradd(8)` logic via `/etc/default/useradd`.
- Interacts with account/group backends (`/etc/passwd`, `/etc/group`, `/etc/gshadow`) during user creation.
- Semantics depend on command-line flags (`-n`, `-g`) as noted in inline comments.

### Integration role
Part of test-local config under `tests/usertools/useradd/.../config/etc/default/useradd`, likely injected into an isolated test root/chroot. It defines baseline defaults so the targeted edge-case assertion focuses on group/gshadow consistency handling rather than host-specific defaults.

### Risks / edge cases
- `EXPIRE=2007-12-02` is intentionally stale; if test logic unexpectedly validates account usability instead of metadata write behavior, it could cause side effects.
- Nonexistent shell path (`/bin/foobar`) could fail in environments that validate shell existence strictly.
- `GROUP=10` may map differently across distros, so tests must rely on isolated fixture databases, not host `/etc/group`.

### Study notes
- Compare this fixture with sibling `useradd` test configs to identify which defaults are varied per scenario.
- Trace where test harness mounts/copies `config/etc/default/useradd` to confirm exact scope.
- For behavior analysis, focus on precedence: CLI flags > `/etc/default/useradd` > compile/runtime defaults in `useradd`.

