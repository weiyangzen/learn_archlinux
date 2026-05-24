# Research: sources/base-system/shadow/tests/failures/grpck/01_grpck_system_group_open_failure/config/etc/default/useradd

Source group: `group-005325-6185264ee779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpck/01_grpck_system_group_open_failure/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s failure-path test suite (`grpck`), providing a controlled `/etc/default/useradd` configuration. It helps ensure tooling behavior is deterministic under this scenario, even with unusual/default-breaking values.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base directory override.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: hard-coded default account expiration date (in the past).
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mailbox provisioning)

### Dependencies
- Consumed by Shadow utilities that read `/etc/default/useradd` (primarily `useradd`; indirectly relevant to test flows involving account/group consistency checks).
- Depends on parser support for key-value format and date parsing for `EXPIRE`.

### Integration role
- Lives under `tests/failures/.../config`, so it is part of an isolated test environment, not production defaults.
- Supports negative/edge-case testing by injecting atypical defaults that may influence user/group operations exercised around `grpck` failure handling.

### Risks
- If accidentally reused outside test harness, values are unsafe/unrealistic (`/bin/foobar`, expired default date, `/tmp` home root).
- Date-sensitive assertions may become brittle if test expectations implicitly rely on expiry semantics.
- Behavior can vary if upstream parsing/validation rules for invalid shell or past expiry change.

### Study notes
- Cross-check the corresponding test driver for which fields are actually asserted vs. merely present as fixture noise.
- Verify whether `grpck` path under test reads this directly or only through setup steps invoking `useradd`.
- Useful for understanding how Shadow test fixtures model “bad but parseable” admin defaults.

