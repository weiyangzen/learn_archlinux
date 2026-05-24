# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/30_chpasswd_locked_passwd/config/etc/gshadow

Source group: `group-007663-18f8013d4f9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chpasswd-PAM/30_chpasswd_locked_passwd` test case; defines baseline group database before test actions.
- **Important symbols/config**: Standard `name:x:GID:members` entries; notable test user/group is `foo` (`gid 1000`) with memberships across `adm`, `lp`, `fax`, `floppy`, `users`, etc.
- **Dependencies**: Must stay consistent with `passwd` (primary GIDs) and `gshadow` (same group names, aligned admin/member intent).
- **Integration role**: Supplies NSS/group resolution context when PAM/chpasswd logic is exercised; affects supplementary-group related behavior for `foo`.
- **Risks**: Drift from `gshadow` membership/admin fields can create ambiguous expectations; duplicated or mismatched GIDs/names would invalidate fixture assumptions.
- **Study notes**: This file appears intentionally Debian-like to mimic realistic system state rather than minimal synthetic data.

### `config/etc/gshadow`
- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) for the same locked-password test scenario.
- **Important symbols/config**: Format `group:passwd:admins:members`; most entries use `*` (locked/no direct group password). `crontab` and `Debian-exim` use `x`, and several groups explicitly list `foo` in admin/member slots.
- **Dependencies**: Must align one-to-one with `group` entries; mismatches can alter group administration semantics during account-management operations.
- **Integration role**: Provides shadow-group metadata consumed by shadow tools/PAM stack when evaluating group-related account state.
- **Risks**: Inconsistencies versus `group` (e.g., admins/members not mirrored where expected) may cause test fragility or false positives.
- **Study notes**: Presence of `*`/`x` variants is useful for coverage of different group-password states in one fixture.

### `config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture defining users, UIDs/GIDs, homes, and shells for the test environment.
- **Important symbols/config**: `foo:x:1000:1000::/home/foo:/bin/false` is the target non-system account; many service users use `/bin/sh` or `/bin/false`; `nobody` and `Debian-exim` included.
- **Dependencies**: Primary GIDs must exist in `group`; corresponding password entries must exist in `shadow`.
- **Integration role**: Base identity map used by usermod/chpasswd/PAM paths to locate account records and account class (system vs regular-like user).
- **Risks**: If `foo` entry diverges from `shadow` (missing user or UID/GID mismatch), locked-password test behavior becomes non-diagnostic.
- **Study notes**: `foo` has login shell `/bin/false`, isolating password-state testing from interactive-shell behavior.

### `config/etc/shadow`
- **Purpose**: `/etc/shadow` fixture carrying password hashes/locks and aging metadata for chpasswd+PAM locked-password behavior.
- **Important symbols/config**: `foo:!:` and `Debian-exim:!:` indicate locked passwords; most system users use `*`; `root` has an actual hash (`$1$...`, MD5-crypt style). Aging fields mostly `12977:0:99999:7`.
- **Dependencies**: Usernames must match `passwd`; PAM/chpasswd behavior depends on interpretation of `!` vs `*` and aging columns.
- **Integration role**: Core state under test: whether `chpasswd` via PAM can/should update entries that begin as locked.
- **Risks**: Small sentinel changes (`!` to `*`, hash insertion, aging edits) can flip expected outcomes; hash algorithm choice may vary by build/runtime policy.
- **Study notes**: For this case name (`locked_passwd`), `foo:!:` is likely the decisive fixture detail; preserve it exactly when updating tests.

