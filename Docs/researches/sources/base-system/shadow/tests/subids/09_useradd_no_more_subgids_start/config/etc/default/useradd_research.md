# Research: sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/config/etc/default/useradd

Source group: `group-007012-076c668deb50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults in a Shadow test scenario (`09_useradd_no_more_subgids_start`). It defines baseline account-creation defaults that the test harness can load via `/etc/default/useradd`.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default login shell; useful to verify `useradd` reads configured shell instead of assuming `/bin/sh` or system defaults.
- `GROUP=10`: default primary group when `-n` is used (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password-expiry inactivity window before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (documented but inactive).

### Dependencies
- Consumed by Shadow’s `useradd` implementation and its config parser for `/etc/default/useradd`.
- Behavior also depends on runtime flags (`-n`, `-g`) as noted in comments.
- Relies on test environment wiring that mounts this file into expected config path.

### Integration role
Acts as controlled input for account-default resolution during tests in `tests/subids/...`, helping isolate config-driven behavior from host distro defaults.

### Risks
- Invalid/nonexistent shell path (`/bin/foobar`) may cause account usability issues if not strictly test-scoped.
- Stale `EXPIRE` date (`2007-12-02`) forces immediate expiration semantics; can surprise tests not expecting it.
- `HOME=/tmp` is unsafe for real systems; only appropriate as fixture data.
- Comments mention Debian/adduser semantics; potential drift from actual Shadow behavior over time.

### Study notes
- Verify which fields `useradd` in this test actually consumes vs ignores.
- Check related test assertions for shell/group/home/expiry to confirm intent of each non-default value.
- Compare with neighboring `tests/subids/*/config/etc/default/useradd` fixtures to see what this case isolates specifically.

