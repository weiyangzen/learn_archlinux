# Research: sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config/etc/default/useradd

Source group: `group-007955-94b832a99abc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used by a Shadow test case (`65_useradd_locked_group`). It overrides system-level defaults so the test can validate behavior under controlled nonstandard settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: sets default login shell for newly created users.
- `GROUP=10`: default primary group ID when `useradd -n` is used (instead of creating a per-user group).
- `HOME=/tmp`: base/default home directory path.
- `INACTIVE=12`: account disable delay after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so they should not apply in this fixture.

### Dependencies
- Consumed by `useradd(8)` logic reading `/etc/default/useradd`.
- Coupled to the test harness that mounts/copies this file into a test root (`config/etc/default/useradd` layout suggests fixture-root injection).
- Behavior may depend on group ID `10` existing in the test environment’s `/etc/group`.

### Integration role
- Provides deterministic defaults so the test can isolate locked-group/useradd behavior without relying on host defaults.
- Likely part of an integration-style test where command-line flags plus this config determine expected account metadata.

### Risks / edge cases
- `SHELL=/bin/foobar` may not exist; if shell validation is enforced in a path, account creation may fail or differ by build/config.
- `EXPIRE=2007-12-02` is in the past, which can make newly created accounts immediately expired; useful for testing but fragile if assertions assume login viability.
- `GROUP=10` can be environment-sensitive if GID mapping differs or missing.
- `HOME=/tmp` may create collisions/permission side effects in parallel tests unless isolated rootfs is guaranteed.

### Study notes
- Key behavior to confirm in surrounding tests: precedence between CLI flags (`-g`, `-n`, etc.) and `/etc/default/useradd`.
- Verify whether this specific test expects account creation success despite past `EXPIRE` and potentially invalid shell path.
- Cross-check fixture usage with sibling test directories to understand which fields are intentionally stress values vs incidental defaults.

