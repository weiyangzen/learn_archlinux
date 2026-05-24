# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/01_chpasswd/gshadow

Source group: `group-005130-242ebe0b031c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/01_chpasswd/group`
- **Purpose**: Baseline `/etc/group` fixture for the `chpasswd` DES-crypt test case.
- **Important symbols/config**:
  - Standard group entries in `name:x:GID:members` format.
  - Mostly empty member lists; focuses on stable system-group topology, not membership behavior.
  - Includes distro-specific groups (for example `crontab`, `Debian-exim`) to mirror realistic Debian-like defaults.
- **Dependencies**:
  - Must stay coherent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**:
  - Provides group database state while `chpasswd` mutates password data; helps ensure unrelated NSS/account data is present.
- **Risks**:
  - GID/name drift versus `passwd`/`gshadow` can create false failures unrelated to crypt method.
  - Test fragility if assumptions about distro-default groups change.
- **Study notes**:
  - This file is mostly structural context; password algorithm behavior is validated elsewhere (`shadow`, `login.defs` logic).

### `sources/base-system/shadow/tests/crypt/login.defs_DES/01_chpasswd/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture aligned to the `group` file.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`.
  - Most groups are locked with `*`; a couple (`crontab`, `Debian-exim`) use `x`, indicating shadowed group passwords convention.
- **Dependencies**:
  - One-to-one group name alignment with `group`.
  - Parsed by shadow-utils group-handling codepaths during account database operations.
- **Integration role**:
  - Ensures test environment has complete group + gshadow state while testing `chpasswd`.
- **Risks**:
  - Any missing/misaligned entry relative to `group` may trigger side effects or validation errors outside the DES password objective.
- **Study notes**:
  - Not the primary assertion target; acts as realism and consistency scaffolding.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/01_chpasswd/passwd`
- **Purpose**: `/etc/passwd` fixture defining users and UID/GID/home/shell metadata for the DES test.
- **Important symbols/config**:
  - Uses `x` in password field (shadowed passwords).
  - Contains typical system accounts plus `nobody` and `Debian-exim`.
  - Primary GIDs correspond to entries in `group`.
- **Dependencies**:
  - Names must match `shadow` entries.
  - UID/GID mapping relies on `group` fixture consistency.
- **Integration role**:
  - Supplies account identities; `chpasswd` updates passwords in `shadow` while this file remains mostly static.
- **Risks**:
  - User mismatch with `shadow` can invalidate test setup.
  - Shell/home oddities are likely irrelevant here but could matter if test harness performs broader account checks.
- **Study notes**:
  - Focus is identity mapping and completeness, not authentication secret storage.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/01_chpasswd/shadow`
- **Purpose**: Core `/etc/shadow` fixture where password-hash behavior is exercised for `chpasswd` under DES-oriented config.
- **Important symbols/config**:
  - `root` has a fixed `$1$...` hash (MD5-crypt style), showing preexisting mixed-hash state can exist.
  - `nobody:@PASS_DES test@:@TODAY@:0:99999:7:::` uses template tokens:
    - `@PASS_DES test@` likely replaced by harness with DES hash of `test`.
    - `@TODAY@` likely replaced with current day count for last-change field.
  - `*` and `!` indicate locked/non-login states for system users.
  - Aging fields (`0:99999:7`) are set across entries.
- **Dependencies**:
  - Tightly coupled with test harness token substitution engine.
  - Consumes `login.defs_DES` settings (outside provided files) that govern encryption method for `chpasswd`.
- **Integration role**:
  - Primary assertion surface for whether generated/expected DES hashes and shadow metadata match.
- **Risks**:
  - If token replacement fails, test may compare literal placeholders instead of hashes/dates.
  - Coexistence of non-DES fixed hash (`root`) can confuse interpretation unless assertions are scoped to targeted account(s).
  - Date-sensitive placeholder (`@TODAY@`) can cause nondeterminism if timezone/day rollover handling is weak.
- **Study notes**:
  - For debugging failures, check substitution output first, then confirm `login.defs` encryption method and per-user assertion scope.

