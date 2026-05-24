# Research: sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/config/etc/default/useradd

Source group: `group-005848-fb768484d85c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `gpasswd` test suite (`28_gpasswd_lock_password`) that provides a custom `/etc/default/useradd` baseline. It controls default account-creation behavior so test outcomes are deterministic and can exercise edge cases (invalid shell path, fixed dates/paths).

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify behavior when defaults are unusual or invalid.
- `GROUP=10`: default primary group only when `useradd -n` is used (per file comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account disable period after password expiration.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical/past date).
- Commented options:
  - `SKEL` (skeleton directory for home initialization)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` logic in Shadow tooling/tests.
- Indirectly affects any test flow that creates users before/around `gpasswd` password/group-lock scenarios.
- Semantics depend on Shadow’s parser for `/etc/default/useradd`.

### Integration role in this test
- Acts as environment/config input under test-local `config/etc/default/useradd`.
- Lets the test harness run with controlled defaults instead of host defaults, reducing nondeterminism across systems.

### Risks / caveats
- `EXPIRE=2007-12-02` may force immediate expiration behavior in account-creation flows, which can surprise readers if not recognized as deliberate fixture data.
- `SHELL=/bin/foobar` can trigger failures unrelated to target behavior if shell validity is checked in code paths touched by the test.
- `HOME=/tmp` may create cleanup or collision concerns if test isolation is weak.

### Study notes
- For understanding failures, map which `useradd` invocations in this test rely on defaults vs explicit flags.
- Pay special attention to interactions of `-n`, `-g`, and default `GROUP`.
- Confirm whether the tested path reads this fixture file from a chroot/sandboxed test root or host path substitution.

