# Research: sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config/etc/gshadow

Source group: `group-007551-f4c796e12c16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config/etc/group`
- **Purpose:** Static group database fixture for the `userdel` symlink/home deletion test environment.
- **Important symbols/configuration:** Defines many system groups plus `foo:x:1000:`; `foo` has its own primary GID (`1000`), matching the target test user.
- **Dependencies:** Must stay consistent with `passwd` (`foo` primary GID), and logically paired with `gshadow` entries for the same group names.
- **Integration role:** Provides deterministic `/etc/group` state so test behavior is isolated from host group configuration.
- **Risks:** If `foo` GID/name mismatches `passwd`/`gshadow`, test may fail for identity-resolution reasons instead of symlink/home-deletion logic.
- **Study notes:** No supplemental memberships are assigned; this keeps account-removal assertions focused on primary identity and home handling.

### `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config/etc/gshadow`
- **Purpose:** Shadow-group fixture complementing `/etc/group` for the same test sandbox.
- **Important symbols/configuration:** One entry per group; most passwords are `*` (locked), with `crontab` and `Debian-exim` using `x`; `foo:*::`.
- **Dependencies:** Must mirror group names from `/etc/group`; group tooling may expect synchronized records.
- **Integration role:** Ensures group-admin/password metadata exists so account/group operations run under realistic shadow-utils expectations.
- **Risks:** Divergence from `/etc/group` can cause parser or management-path errors that mask the intended `userdel` test objective.
- **Study notes:** Fixture is minimal (no admins/members lists populated), reducing side effects during deletion checks.

### `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config/etc/passwd`
- **Purpose:** Primary user account fixture for the `userdel` test case.
- **Important symbols/configuration:** Target account is `foo:x:1000:1000::/home/foo:/bin/false`; includes typical system users for realistic baseline.
- **Dependencies:** `foo` UID/GID must align with `/etc/group`; `foo` password state is defined in `/etc/shadow`.
- **Integration role:** Gives `userdel` a concrete account/home path (`/home/foo`) used by the symlink-deletion scenario.
- **Risks:** Changing `foo` home/shell/IDs can invalidate assumptions in test setup scripts and cause false negatives/positives.
- **Study notes:** `/bin/false` indicates non-login service-style account; test focus is lifecycle/deletion behavior, not authentication.

### `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** `foo:!` and `Debian-exim:!` are locked; system users mostly `*`; standard aging fields (`0:99999:7`) are present.
- **Dependencies:** Entry names must match `/etc/passwd`; shadow-utils reads this for account state during deletion workflows.
- **Integration role:** Completes required account metadata so `userdel` runs in a coherent passwd+shadow environment.
- **Risks:** Missing or mismatched `foo` shadow entry can shift failure mode to account-database integrity rather than home/symlink deletion semantics.
- **Study notes:** Locked-password state avoids auth-path variability; fixture emphasizes account record management consistency.

