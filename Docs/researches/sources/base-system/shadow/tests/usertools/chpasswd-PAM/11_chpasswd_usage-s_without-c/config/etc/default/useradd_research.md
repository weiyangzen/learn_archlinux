# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config/etc/default/useradd

Source group: `group-007592-caf8cae4633c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` default settings inside a `shadow` test scenario (`chpasswd-PAM/11_chpasswd_usage-s_without-c`).  
It defines nonstandard defaults so tests can verify behavior against explicit baseline values rather than host defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful for detecting whether default shell propagation is used.
- `GROUP=10`: fixed default primary group when `-n` behavior is involved.
- `HOME=/tmp`: redirects default home base away from normal `/home`.
- `INACTIVE=12`: post-expiry disable window in days.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical/expired).
- `SKEL`, `CREATE_MAIL_SPOOL`: present as commented reference options, not active.

### Dependencies
- Consumed by `useradd(8)` behavior in the test environment.
- Indirectly relevant to `chpasswd` test flow where account creation defaults may affect expected output/state.
- Depends on harness mounting/copying this file into test-local `etc/default/useradd`.

### Integration role
Acts as deterministic environment input for this specific test case directory.  
Its values help isolate and reproduce account-creation semantics during PAM/user-tools testing.

### Risks
- Stale/legacy values (especially `EXPIRE=2007-12-02`) can cause brittle assumptions if test intent changes.
- `SHELL=/bin/foobar` may fail on systems where validation is stricter than expected.
- If harness accidentally uses host `/etc/default/useradd` instead, test behavior will drift.

### Study notes
- Confirm whether the test asserts default shell/home/group directly, or only side effects.
- Check nearby test scripts for explicit expectation of `EXPIRE`/`INACTIVE`.
- Verify fixture isolation: this file should override host config only within test sandbox.

