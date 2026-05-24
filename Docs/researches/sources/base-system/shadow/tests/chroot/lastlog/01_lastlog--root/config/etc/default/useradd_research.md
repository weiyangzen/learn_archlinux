# Research: sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config/etc/default/useradd

Source group: `group-004721-5ac39b891822`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults inside a chrooted shadow test scenario (`tests/chroot/lastlog/...`).  
It provides a deterministic `/etc/default/useradd` so test behavior is driven by known values rather than host defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Nonstandard shell path; useful to verify config is actually read/applied.
- `GROUP=10`
  - Default group when `-n` is used (per inline comment).
- `HOME=/tmp`
  - Default home base directory for created users.
- `INACTIVE=12`
  - Days after password expiry before account disable.
- `EXPIRE=2007-12-02`
  - Default account expiry date (intentionally old/static for reproducibility).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd(8)` from shadow utilities.
- Semantics depend on shadow’s option handling (`-n`, default primary group creation behavior).
- Relies on test chroot layout under `config/etc/default/`.

### Integration role
- Acts as input configuration for the `01_lastlog--root` chroot test.
- Helps validate behavior under explicit defaults, including edge-like values (invalid shell path, past expiry date).

### Risks / gotchas
- `SHELL=/bin/foobar` may fail account usability if used outside test context.
- `EXPIRE=2007-12-02` can force immediate-expired accounts, potentially affecting test expectations if reused.
- `GROUP=10` is distro/context-sensitive; assuming real system group meaning in tests can be fragile.

### Study notes
- This file is comments-heavy and documents expected `useradd` semantics inline; useful as a quick map of which defaults are intended to be asserted.
- Because it is in a test fixture path, treat values as intentional test controls, not production recommendations.

