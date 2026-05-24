# Research: sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config/etc/gshadow

Source group: `group-007507-61e6ef21864a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group` (`sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config/etc/group`)
- **Purpose**: Test fixture for group database state during a `userdel` scenario where group/shadow-group consistency is intentionally imperfect.
- **Important symbols/config**:
  - Standard system groups plus test principals: `foo:x:1000:` and `foo2:x:1001:`.
  - `users:x:100:foo` makes `foo` a supplementary member.
  - `foo` user has a same-name primary group (GID 1000) present here.
- **Dependencies**:
  - Must align with `/etc/passwd` GIDs (`foo`→1000, `foo2`→1001).
  - Compared against `/etc/gshadow` to validate missing/extra shadow-group behavior.
- **Integration role**: Input file consumed by shadow-utils test harness for account/group deletion behavior.
- **Risks**:
  - Deliberate mismatch with `gshadow` can trigger edge-path logic; if parser assumptions are strict, test may fail for wrong reason.
- **Study notes**: This file encodes the “real group exists” side of the mismatch for `foo`.

### `config/etc/gshadow` (`sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config/etc/gshadow`)
- **Purpose**: Shadow-group fixture paired with `group`, crafted to omit some corresponding entries.
- **Important symbols/config**:
  - Contains `foo2:*::` and `foo3:*::`.
  - **No `foo` entry**, despite `foo` existing in `/etc/group` and `/etc/passwd`.
  - Most system groups use `*`; some use `x` (`crontab`, `Debian-exim`), showing mixed but valid test data.
- **Dependencies**:
  - Cross-file consistency checks with `/etc/group`; this file is the intentional inconsistency point.
- **Integration role**: Drives code paths where `userdel`/group cleanup must handle absent gshadow record gracefully.
- **Risks**:
  - Extra `foo3` (without matching `/etc/group` or `/etc/passwd`) can expose orphan-handling paths.
- **Study notes**: Key condition is “group exists in `/etc/group` but missing in `/etc/gshadow`” for `foo`.

### `config/etc/passwd` (`sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config/etc/passwd`)
- **Purpose**: User account fixture providing users targeted by deletion logic.
- **Important symbols/config**:
  - Test users: `foo:x:1000:1000:::/bin/false`, `foo2:x:1001:1001:::/bin/false`.
  - Primary GIDs map to same-name groups in `/etc/group`.
  - Mostly system/service accounts provide realistic baseline.
- **Dependencies**:
  - UID/GID linkage with `/etc/group`.
  - Login/auth metadata paired with `/etc/shadow`.
- **Integration role**: Source of account identity for `userdel`; determines which primary/supplementary groups are affected.
- **Risks**:
  - If fixtures drift (UID/GID mismatch), failures may reflect fixture corruption rather than `userdel` behavior.
- **Study notes**: `foo` is the likely deletion target, with both primary and supplementary group implications.

### `config/etc/shadow` (`sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config/etc/shadow`)
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/config**:
  - Entries exist for `foo` and `foo2` with locked passwords (`!`).
  - Includes standard aging fields (`lastchg:min:max:warn...`) for realistic structure.
- **Dependencies**:
  - Must contain accounts from `/etc/passwd` for clean account deletion flows.
- **Integration role**: Ensures `userdel` exercises full account cleanup, not just passwd/group files.
- **Risks**:
  - Missing shadow entries would shift behavior into “incomplete account DB” handling, altering test intent.
- **Study notes**: Unlike `group`/`gshadow`, `passwd`/`shadow` are consistent for `foo` and `foo2`; mismatch focus is specifically group shadowing.

