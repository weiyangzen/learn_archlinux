# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/config/etc/default/useradd

Source group: `group-007588-8e1b15139e88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used in a Shadow test scenario (`chpasswd-PAM/09_chpasswd_usage-e-c_exclusive`). It provides deterministic `/etc/default/useradd` values so account-creation behavior is predictable during the test.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify config consumption rather than real login validity.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: sets default base home dir.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical, deterministic).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults for those remain unset/not forced by this fixture.

### Dependencies
- Consumed by Shadow `useradd(8)` logic reading `/etc/default/useradd`.
- Indirectly relevant to tests involving `chpasswd` + PAM because account defaults influence user state and lifecycle during setup.

### Integration Role
Acts as test-local system config under `config/etc/default/useradd`, likely overlaid into a test rootfs/chroot. Supports reproducible behavior across test runs by pinning default account parameters.

### Risks
- `SHELL=/bin/foobar` may break flows that require an existing shell binary if test setup unexpectedly validates shell existence.
- `EXPIRE=2007-12-02` guarantees expired accounts on modern dates; useful for edge testing but risky if reused outside intended case.
- `HOME=/tmp` can cause cross-test contamination if cleanup/isolation is weak.

### Study Notes
- Confirm how this fixture is mounted/applied in the harness (copy vs bind vs chroot overlay).
- Check whether this specific test asserts option exclusivity only, or also user lifecycle side effects from `INACTIVE`/`EXPIRE`.
- Compare with sibling test configs to identify which fields are varied for this case vs shared baseline.

