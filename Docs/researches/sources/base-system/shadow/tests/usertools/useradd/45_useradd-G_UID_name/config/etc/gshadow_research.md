# Research: sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/config/etc/gshadow

Source group: `group-007874-07a19ec780bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `useradd` test case; defines existing group namespace and GID allocation before test execution.
- **Important symbols/config**: Standard `name:x:GID:members` format; wide spread of system groups (`0..102`) plus `users:100`, `nogroup:65534`. `crontab` and `Debian-exim` are present at the high end of system IDs.
- **Dependencies**: Must stay consistent with `/etc/gshadow` (same group names) and with `/etc/passwd` primary GIDs for existing users.
- **Integration role**: `useradd` reads this file to resolve `-G` supplementary groups and to detect name/GID collisions; this fixture shapes expected pass/fail behavior in the test.
- **Risks**: Any mismatch with `gshadow` or duplicate/changed GIDs can cause failures unrelated to the intended `useradd -G ...` scenario.
- **Study notes**: Verify whether the tested input includes numeric-looking group names or UID-like tokens, since this fixture likely stresses name-vs-ID interpretation.

### `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to `/etc/group`, providing secure group metadata for the same pre-test group set.
- **Important symbols/config**: `group:passwd:admins:members` format; most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`, indicating a password placeholder convention variation.
- **Dependencies**: One-to-one group name alignment with `/etc/group` is required by shadow tools.
- **Integration role**: Ensures group-management code paths using shadow group data behave realistically while `useradd` manipulates membership context.
- **Risks**: Divergence from `/etc/group` (missing/extra names) can trigger parser or consistency errors and mask the actual test objective.
- **Study notes**: Check whether the test asserts behavior when supplementary groups are locked/non-login groups; current data includes multiple such groups.

### `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/config/etc/passwd`
- **Purpose**: Baseline account database fixture consumed by `useradd` to avoid UID/name conflicts and to map primary group relationships.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`; mostly system/service accounts, `nobody` at `65534`, `Debian-exim` at `102`. Shells are mostly `/bin/sh`, with `/bin/false` for `Debian-exim`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; account names must have corresponding entries in `/etc/shadow`.
- **Integration role**: Defines existing UID/GID occupancy so the test can validate `useradd` behavior when parsing inputs that may resemble IDs or names.
- **Risks**: UID/GID drift relative to group files can produce setup failures; malformed shell/home fields may change side effects if test code validates them.
- **Study notes**: Confirm whether the test checks ambiguity cases (numeric strings) against existing UIDs (`100`, `102`, `65534`) present in this fixture family.

### `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/config/etc/shadow`
- **Purpose**: Password-aging and authentication-shadow fixture matching `/etc/passwd` users for realistic account state during `useradd` tests.
- **Important symbols/config**: `name:passwd:lastchg:min:max:warn:inactive:expire:flag`; service accounts mostly `*` (locked), `Debian-exim` uses `!` (disabled), root has an old-style `$1$...` MD5 hash.
- **Dependencies**: Strict username parity with `/etc/passwd` is required.
- **Integration role**: Supports shadow-aware code paths so account database integrity checks pass while testing `useradd` group/UID handling.
- **Risks**: Missing user parity with `passwd` breaks shadow tool assumptions; aging fields are static and may hide date-related edge cases.
- **Study notes**: If test failures mention account consistency, first diff usernames between `passwd` and `shadow`; password hash strength is fixture-only and not the test focus.

