# Research: sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config_chroot/etc/login.defs

Source group: `group-004775-f8ecad0d094f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `etc/group` (`sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config_chroot/etc/group`)
- **Purpose**: Seed group database for a chrooted `userdel --root` test fixture.
- **Important symbols/config**: Standard system groups plus test-relevant custom entries: `myuser:x:424242:` and matching high GID namespace; also `nogroup` at `65534`.
- **Dependencies**: Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**: `userdel` and related shadow tools read this file under alternate root to validate account/group cleanup behavior without touching host `/etc/group`.
- **Risks**: Inconsistency with `passwd`/`gshadow` can produce false test failures unrelated to `userdel` logic.
- **Study notes**: `myuser` group exists; useful for testing `USERGROUPS_ENAB` behavior when deleting users.

### `etc/gshadow` (`sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config_chroot/etc/gshadow`)
- **Purpose**: Shadow group database counterpart for chroot fixture.
- **Important symbols/config**: Most entries use `*` (locked/no group password); `crontab`, `Debian-exim`, `myuser` use `x` placeholder format with empty admin/member lists.
- **Dependencies**: Group name parity with `group` is critical; tools may expect synchronized entries.
- **Integration role**: Exercises `userdel` path that updates both visible and shadowed group metadata inside `--root`.
- **Risks**: Missing `gshadow` entries for existing groups can trigger tool warnings/errors and skew test intent.
- **Study notes**: Empty member/admin columns indicate tests focus on presence/removal mechanics, not complex membership migration.

### `etc/login.defs` (`sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config_chroot/etc/login.defs`)
- **Purpose**: Defines shadow-suite policy defaults consumed by account-management tools during test execution.
- **Important symbols/config**:
  - `MAIL_DIR /var/mail` (relevant to mailbox handling on user deletion).
  - `UID_MIN/GID_MIN 1000`, but fixture uses high explicit IDs (`424242+`) to avoid allocator overlap.
  - `USERGROUPS_ENAB yes` can affect user-private-group cleanup semantics.
  - `UMASK 022`, password aging defaults, login logging flags.
- **Dependencies**: Read by `useradd/usermod/userdel`; some settings are PAM-obsoleted and mostly inert for authentication behavior.
- **Integration role**: Stabilizes deterministic policy in chroot so test behavior does not depend on host `/etc/login.defs`.
- **Risks**: Assuming PAM-obsoleted keys are active could misinterpret results; behavior may differ by build/runtime config.
- **Study notes**: Presence of many comments mirrors Debian-like baseline; in this test, only a subset likely influences `userdel`.

### `etc/passwd` (`sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config_chroot/etc/passwd`)
- **Purpose**: Primary account database for chroot test environment.
- **Important symbols/config**:
  - Target account: `myuser:x:424242:424242::/home/:/bin/sh`.
  - Control/neighbor account: `testsuite::424243:424243::/home:/bin/bash` (empty password field in `passwd`).
  - Mix of system users and service accounts (`Debian-exim`, `nobody`, etc.).
- **Dependencies**: UID/GID mappings must align with `group` and password state in `shadow`.
- **Integration role**: Main record `userdel` should remove/update under `--root`; fixture likely checks selective deletion while preserving other users.
- **Risks**: Trailing slash in `myuser` home (`/home/`) may matter if tests include home/mail cleanup paths.
- **Study notes**: High UIDs reduce collision with system ranges and make assertions clearer in regression tests.

### `etc/shadow` (`sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config_chroot/etc/shadow`)
- **Purpose**: Secure password/aging data corresponding to `passwd` users in fixture root.
- **Important symbols/config**:
  - `myuser` has MD5-hash-style entry (`$1$...`) and aging fields (`:12991:0:99999:7:::`).
  - `Debian-exim:!` indicates locked account.
  - System users mostly `*` (non-login).
- **Dependencies**: Username parity with `passwd`; login/aging behavior also influenced by `login.defs`.
- **Integration role**: `userdel` must remove shadow entry for deleted user in chroot; verifies secure-db consistency after deletion.
- **Risks**: If user exists in `passwd` but not `shadow` (or vice versa), tests may fail for integrity reasons instead of deletion logic.
- **Study notes**: MD5 hash format reflects legacy fixture data; test focus is record lifecycle, not cryptographic policy.

