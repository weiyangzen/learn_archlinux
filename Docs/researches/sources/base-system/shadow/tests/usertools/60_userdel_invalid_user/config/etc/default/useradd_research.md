# Research: sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config/etc/default/useradd

Source group: `group-007548-04b93124029b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` user tools: a synthetic `/etc/default/useradd` used in the `60_userdel_invalid_user` test environment. It provides deterministic defaults so test behavior is isolated from host system configuration.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is exercised.
- `HOME=/tmp`: test-local default home base.
- `INACTIVE=12`: default password inactivity lock period.
- `EXPIRE=2007-12-02`: explicit account expiry date (historical/past date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented documentation only.

### Dependencies
- Consumed by `useradd(8)`/shadow tooling that reads `/etc/default/useradd`.
- Depends on test harness mounting or copying this file into the test root at `etc/default/useradd`.

### Integration role
- Part of the test config tree under `tests/usertools/.../config`, likely injected into an isolated rootfs/chroot/container for reproducible user-management command tests.
- Even though the scenario name is `userdel_invalid_user`, this file stabilizes baseline account defaults that other helper setup steps may rely on.

### Risks / edge cases
- Nonexistent shell (`/bin/foobar`) can trigger failures if any test path accidentally validates login shell executability.
- Past `EXPIRE` date can cause account state side effects if a user is created during setup.
- `GROUP=10` may differ from distro conventions outside the fixture, so tests must stay isolated from host `/etc/group`.

### Study notes
- This file is documentation-rich and doubles as parser input coverage for key-value defaults.
- For debugging related failures, compare effective `useradd` defaults inside the test root, not host defaults.
- If test intent is strictly `userdel invalid user`, verify whether these defaults are truly needed or just inherited boilerplate from shared fixture templates.

