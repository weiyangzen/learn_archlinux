# Research: sources/base-system/shadow/tests/usertools/03/useradd_change_defaults/useradd.default

Source group: `group-007321-167a2857f84d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/03/useradd_change_defaults/useradd.default`

### Purpose
Test fixture for `shadow`’s `useradd` defaults handling in the `useradd_change_defaults` test scenario. It represents an `/etc/default/useradd`-style config with explicit non-default values to validate parsing and update behavior.

### Important symbols / configuration
- `GROUP=1`: default group id when `-n` is used (per embedded comment semantics).
- `HOME=/var/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=1979-11-24`: default account expiration date.
- `SKEL=/etc/skel`: skeleton files source.
- `CREATE_MAIL_SPOOL=yes`: create mail spool on account creation.
- `SHELL=/usr/bin/foobar`: explicit shell override (intentionally unusual path for test sensitivity).
- Commented `# SHELL=/bin/sh` shows canonical/expected baseline, then overridden later by active `SHELL=` line.

### Dependencies
- Consumed by `useradd(8)` defaults parser logic in shadow tools/tests.
- Depends on filesystem paths referenced by values (`/etc/skel`, shell path, home base path) for behavior-level tests.
- Tied to surrounding test harness under `tests/usertools/03/...`.

### Integration role
Acts as controlled input state for tests that verify:
- default display/change operations,
- serialization round-trips,
- precedence of active vs commented entries,
- handling of atypical but syntactically valid values.

### Risks / edge cases
- `SHELL=/usr/bin/foobar` may be nonexistent: good for parser tests, risky if executed in functional account-creation tests without isolation.
- `EXPIRE=1979-11-24` is in the past, which can trigger immediate-expiration behavior depending on test path.
- `GROUP=1` is distro-sensitive semantically (name mapping differs), so tests should assert numeric handling, not distro assumptions.

### Study notes
- Compare expected outputs of `useradd -D` before/after mutation against this fixture.
- Check whether test asserts strict key order/preservation of comments.
- Verify which fields are parsed as raw strings vs validated at write/apply time.

