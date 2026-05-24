# Research: sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/login.defs

Source group: `group-005475-79ca9b185fda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `useradd` failure test case (inferred from directory name `04_useradd_open_gshadow_failure`).
- **Important symbols/config**: Standard Debian-like system groups; key IDs include `shadow` (GID 42), `users` (100), `nogroup` (65534), plus `crontab`/`Debian-exim`.
- **Dependencies**: Must stay consistent with `/etc/gshadow` group names and with `/etc/passwd` primary GIDs.
- **Integration role**: Input data for shadow-utils file parsing and group resolution during `useradd`.
- **Risks**: Name/GID drift versus `gshadow` or `passwd` can change failure mode and make the test fail for the wrong reason.
- **Study notes**: Treat as a controlled compatibility fixture, not a canonical modern host group database.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/gshadow`

- **Purpose**: Companion secure group file fixture used when `useradd` interacts with shadow group metadata.
- **Important symbols/config**: All groups mirrored from `/etc/group`; mostly `*` in password field (locked), with `crontab` and `Debian-exim` using `x`.
- **Dependencies**: Requires 1:1 group-name alignment with `/etc/group`.
- **Integration role**: Central to this scenario: test target is inability to open `gshadow`, so this file’s presence/handling is part of expected failure path.
- **Risks**: Any mismatch in group membership format or missing entries may produce parsing errors instead of the intended “open gshadow” failure.
- **Study notes**: Verify test harness manipulates access/FD conditions, not file contents, when reproducing this failure class.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/login.defs`

- **Purpose**: Policy/config fixture for shadow tools behavior (`useradd`, `userdel`, login-related defaults).
- **Important symbols/config**: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, `MAIL_DIR /var/mail`, password aging defaults.
- **Dependencies**: Consumed by shadow-utils binaries; interacts with passwd/group generation semantics.
- **Integration role**: Stabilizes account-creation defaults so the test isolates gshadow-open failure rather than unrelated default-policy differences.
- **Risks**: Distro-era defaults (Debian-oriented, PAM-obsoleted comments) can differ from newer systems; updating values may alter expected generated IDs/groups.
- **Study notes**: For debugging `useradd` behavior, prioritize `UID/GID_*` and `USERGROUPS_ENAB`; most commented sections are informational legacy context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/passwd`

- **Purpose**: Baseline account database fixture with only system/service users.
- **Important symbols/config**: No regular UID>=1000 users present; service accounts map to groups defined in `/etc/group`; shells mostly `/bin/sh` or `/bin/false`.
- **Dependencies**: Must align with `/etc/shadow` usernames and `/etc/group` GIDs.
- **Integration role**: Provides starting namespace and UID/GID occupancy for `useradd` tests.
- **Risks**: Adding/removing users here can shift UID allocation behavior and mask the intended gshadow failure condition.
- **Study notes**: `nobody` at 65534 and `Debian-exim` entries are useful sentinels for boundary and service-account handling.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/shadow`

- **Purpose**: Secure password/aging fixture paired with `/etc/passwd`.
- **Important symbols/config**: Locked passwords (`*`) for most system users, `!` for `Debian-exim`, aging fields set (`99999:7` pattern), legacy hashed root entry.
- **Dependencies**: Strict username parity with `/etc/passwd`.
- **Integration role**: Ensures account-security metadata exists so `useradd` flow reaches the intended `gshadow`-open failure path with otherwise valid auth databases.
- **Risks**: Username drift from `/etc/passwd` causes unrelated account DB consistency failures; root hash is test data and not suitable for real systems.
- **Study notes**: Focus on structural validity (field count/order), not credential realism; this is a deterministic test fixture.

