# Research: sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/config/etc/gshadow

Source group: `group-007978-8c6f708ca525`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for `userdel` usage tests; supplies baseline group database content.
- **Important symbols/config**:
  - Standard group entry format: `name:x:GID:members`.
  - Mostly system groups with fixed low GIDs plus `users` (100), `crontab` (101), `Debian-exim` (102), `nogroup` (65534).
  - Member lists are empty across entries.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - GIDs should align with primary GIDs referenced in `passwd`.
- **Integration role**: Input state for tools that read/update groups during `userdel` behavior checks (especially “usage” path where no real deletions may happen).
- **Risks**:
  - Drift versus `gshadow` or `passwd` can cause false test failures.
  - Empty member fields limit coverage of supplemental-group cleanup behavior.
- **Study notes**: Good for argument/usage tests and baseline parsing; not sufficient alone for membership-removal edge cases.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture for `/etc/group` in the same `userdel` test scenario.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, indicating password lookup indirection semantics.
- **Dependencies**:
  - Group names must mirror `/etc/group` exactly.
  - Parsed by shadow-utils group management paths alongside `group`.
- **Integration role**: Ensures `userdel` test environment includes both visible and shadow group DBs, matching real systems.
- **Risks**:
  - `x` vs `*` differences may trigger behavior differences if tests unexpectedly touch group-password logic.
  - No admins/members entries reduces coverage for privileged group-maintenance paths.
- **Study notes**: Primarily structural realism; likely not central to a pure usage/help-path test, but critical for consistency checks.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining existing users before `userdel` invocation tests.
- **Important symbols/config**:
  - Format: `login:x:UID:GID:gecos:home:shell`.
  - Contains root and typical Debian-style system/service accounts.
  - Includes high-UID sentinel `nobody` (65534) and non-login service account `Debian-exim` (`/bin/false`).
- **Dependencies**:
  - Primary GIDs should exist in `/etc/group`.
  - Usernames should map to `/etc/shadow` entries.
- **Integration role**: Core user database input for `userdel`; used to validate argument handling and potential target resolution.
- **Risks**:
  - Missing regular human users limits deletion-path coverage for home/mail cleanup.
  - If any UID/GID pairing mismatches group DB, tests may fail for the wrong reason.
- **Study notes**: Fixture is system-account heavy, suggesting this case focuses on command usage semantics, not complex account lifecycle.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/config/etc/shadow`

- **Purpose**: Password-aging/authentication companion fixture for users in `passwd`.
- **Important symbols/config**:
  - Format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; most accounts use `*` (disabled login); `Debian-exim` uses `!` (locked).
  - Aging defaults mostly `0:99999:7`.
- **Dependencies**:
  - Usernames must match `/etc/passwd` exactly.
  - Interpreted by shadow-utils authentication/account routines during user operations.
- **Integration role**: Provides complete account metadata so `userdel` tests run against realistic passwd+shadow state.
- **Risks**:
  - Real-looking root hash in test data can be sensitive if reused outside isolated fixtures.
  - Uniform aging fields reduce coverage of expiration-related edge behavior.
- **Study notes**: This file mainly supports structural completeness; likely secondary in a `usage`-focused `userdel` test, but required for parser and consistency paths.

