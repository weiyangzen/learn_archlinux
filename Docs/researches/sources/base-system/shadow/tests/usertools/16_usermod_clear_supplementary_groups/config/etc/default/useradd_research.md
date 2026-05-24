# Research: sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config/etc/default/useradd

Source group: `group-007372-0af32ef12a38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config/etc/default/useradd`

### Purpose
This is a **test fixture** for `useradd(8)` defaults in the `shadow` test suite. It injects explicit, non-default values so tests can verify behavior deterministically instead of relying on host distro defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: sentinel shell path (likely intentionally unusual) to detect whether default shell assignment is read from config.
- `GROUP=10`: default primary group used when `useradd -n` is used (per inline comment).
- `HOME=/tmp`: default home base path for new users.
- `INACTIVE=12`: inactivity grace period after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented toggles:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd` from `/etc/default/useradd` in the test environment.
- Behavior depends on shadow’s option handling (`-n`, `-g`, default-group creation logic) and date/account policy parsing.

### Integration role
Located under `tests/usertools/16_usermod_clear_supplementary_groups/...`, so it likely supports setup user creation for that scenario. Even though the test target is `usermod` supplementary groups, this file controls baseline account attributes during fixture provisioning.

### Risks / edge cases
- `EXPIRE=2007-12-02` is in the past, which can force immediate expiry behavior and may affect unrelated assertions if not expected.
- `SHELL=/bin/foobar` may be nonexistent; good for config-read detection, but can break flows that require a valid shell.
- `HOME=/tmp` can cause path collisions/shared-state issues across tests if isolation is weak.
- `GROUP=10` assumes a known GID mapping in the test rootfs.

### Study notes
- Inline comments document an important semantic: without `-n`/`-g`, `useradd` creates a user-private primary group by default.
- This file is best read as a **controlled override surface** for low-level account-creation defaults, not production policy guidance.

