# Research: sources/base-system/shadow/tests/failures/usermod/13_usermod_-v_open_subuid_failure/config/etc/default/useradd

Source group: `group-005634-087221e99b1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/13_usermod_-v_open_subuid_failure/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` failure testing: it provides a controlled `/etc/default/useradd` used during `usermod` case `13_usermod_-v_open_subuid_failure`. It fixes account-creation defaults so test behavior is reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default shell, likely intentional to make fixture behavior explicit and detect unintended fallback/use.
- `GROUP=10`: fixed default group id for `useradd -n` behavior.
- `HOME=/tmp`: default home base path in test environment.
- `INACTIVE=12`: inactivity disable interval after password expiry.
- `EXPIRE=2007-12-02`: fixed absolute expiration date (historical/past).
- Commented options:
  - `SKEL` (skeleton dir) not set.
  - `CREATE_MAIL_SPOOL` not enabled.

### Dependencies
- Parsed by `useradd(8)` defaults logic from shadow utilities.
- Indirectly relevant to `usermod` test environment through shared account-management config handling in test harness/container/chroot setup.

### Integration role
Lives under test-specific `config/etc/default/`, indicating this file is injected into the test rootfs/config overlay for this failure scenario. It helps isolate behavior from host defaults.

### Risks / edge considerations
- Past `EXPIRE` date can cause account-state side effects if account creation is part of setup.
- Fake shell path (`/bin/foobar`) may trigger secondary failures if any step validates shell existence.
- `HOME=/tmp` and fixed `GROUP=10` may mask bugs that only appear with typical distro defaults.

### Study notes
- For this failure case (`open_subuid_failure`), verify whether assertions target subuid file-open errors only, or whether defaults here can alter setup preconditions.
- Cross-check companion files in the same test case (e.g., passwd/group/subuid fixtures, expected stderr/exit code) to separate intended failure trigger from environmental noise.

