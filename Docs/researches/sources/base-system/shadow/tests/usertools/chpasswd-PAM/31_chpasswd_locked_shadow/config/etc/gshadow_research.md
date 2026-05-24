# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config/etc/gshadow

Source group: `group-007667-e1fb3bc3705c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chpasswd-PAM/31_chpasswd_locked_shadow` test case, defining baseline group database state.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `adm`, `sudo`, etc.) with fixed low GIDs.
  - `foo:x:1000:` matches user primary GID in `passwd`.
  - Supplemental memberships for `foo` appear in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**:
  - Must align with `passwd` GIDs (primary group linkage).
  - Must be interpreted together with `gshadow` for shadow-group metadata.
- **Integration role**:
  - Provides non-password identity/group context while `chpasswd` behavior is exercised against shadow lock states.
- **Risks/edge observations**:
  - `users` group includes `foo` here, but not in `gshadow` membership list (intentional mismatch possible for parser/update-path testing).
- **Study notes**:
  - In shadow-utils tests, these files are often crafted to include mild inconsistencies to validate tool robustness.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config/etc/gshadow`
- **Purpose**: Shadow group fixture (`/etc/gshadow`) paired with `group` for group admin/member and password-lock semantics.
- **Important symbols/config**:
  - Most entries use `*` as group password field (non-usable/locked group password).
  - `crontab:x::` and `Debian-exim:x::` use `x` instead of `*`, standing out from the rest.
  - Some memberships/admins are populated (`sys`, `adm`, `fax`, `cdrom`, `floppy`).
- **Dependencies**:
  - Entry names must correspond to `/etc/group`.
  - Membership/admin fields should logically match `/etc/group` members for consistency checks.
- **Integration role**:
  - Supplies group-shadow side of account DB for PAM/shadow-utils test execution environment.
- **Risks/edge observations**:
  - Divergence from `/etc/group` membership (e.g., `users`) can trigger different behavior depending on which DB a tool trusts.
- **Study notes**:
  - Mixed `*`/`x` values are likely deliberate to validate handling of varied legacy/locked formats.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture defining account identities, UID/GID mapping, homes, and shells.
- **Important symbols/config**:
  - `root` has normal login shell (`/bin/bash`).
  - Most system users use `/bin/sh`; service users like `Debian-exim` and test user `foo` use `/bin/false`.
  - `foo:x:1000:1000::/home/foo:/bin/false` is the focal non-system account.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password hashes/lock states are externalized to `/etc/shadow` (`x` marker).
- **Integration role**:
  - Provides account namespace for `chpasswd` target resolution and PAM account handling.
- **Risks/edge observations**:
  - Non-login shell for `foo` means authentication/password-change behavior is tested without interactive shell assumptions.
- **Study notes**:
  - This is a minimal but realistic Debian-like passwd layout used as a controlled test substrate.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config/etc/shadow`
- **Purpose**: Core fixture for password/lock semantics; central to the “locked shadow” behavior under test.
- **Important symbols/config**:
  - `root` has an actual hash (`$1$...`, MD5-crypt style).
  - Most system accounts use `*` (non-login/no password auth).
  - `Debian-exim:!` and `foo:!` are explicitly locked password entries.
  - Standard aging fields present (`lastchg`, `min`, `max`, `warn`).
- **Dependencies**:
  - Usernames must match `/etc/passwd`.
  - `chpasswd` + PAM stack behavior depends on lock markers (`!`, `*`) and update policy.
- **Integration role**:
  - Primary input to verify whether `chpasswd` can/should update locked entries and how PAM mediates that.
- **Risks/edge observations**:
  - Lock marker interpretation (`!` prefix vs full field) is implementation-sensitive; this fixture is designed to hit that path.
  - Old-style hash algorithm for `root` is test-only and not modern-security representative.
- **Study notes**:
  - This file is the key artifact for understanding expected pass/fail outcomes in `31_chpasswd_locked_shadow`.

