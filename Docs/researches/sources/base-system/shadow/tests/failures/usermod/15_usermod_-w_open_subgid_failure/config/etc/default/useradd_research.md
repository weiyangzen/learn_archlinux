# Research: sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/default/useradd

Source group: `group-005642-53bb2f3279bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-case test (`usermod -w` subgid open failure).
- Provides a deterministic `/etc/default/useradd` so account defaults are controlled during the scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to avoid host-environment assumptions.
- `GROUP=10`: fixed default group ID (comment notes Debian-style mapping context).
- `HOME=/tmp`: fixed default home base.
- `INACTIVE=12`: default password-expiry inactivity window.
- `EXPIRE=2007-12-02`: explicit default account expiry date (very old, deterministic).
- `SKEL` and `CREATE_MAIL_SPOOL` left commented, so those defaults remain unset/implicit.

**Dependencies**
- Parsed by Shadow utilities (`useradd` directly; possibly relevant indirectly when `usermod` test setup creates/modifies users).
- Depends on test harness placing this file at `etc/default/useradd` inside the test root/chroot.

**Integration role**
- Part of per-test config bundle under `tests/failures/.../config`.
- Ensures user/account creation behavior in this failure test is reproducible and isolated from system `/etc/default/useradd`.

**Risks / gotchas**
- Hardcoded historical `EXPIRE` could cause surprising account state if test logic assumes non-expired defaults.
- `GROUP=10` may encode distro-specific assumptions if reused outside this fixture.
- Nonexistent shell path can break flows that validate shells, if such validation is part of adjacent setup.

**Study notes**
- For root-cause analysis of this test, treat this file as environment control, not the primary fault trigger.
- Next files to inspect for failure mechanics: test driver script, subgid/subuid fixture files, and any mocked/open-failure hooks around `usermod -w`.

