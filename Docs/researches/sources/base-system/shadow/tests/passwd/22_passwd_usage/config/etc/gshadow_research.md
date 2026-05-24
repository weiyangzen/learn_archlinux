# Research: sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/gshadow

Source group: `group-006903-f246a73a009d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/group`

- **Purpose**: Fixture group database for `shadow` test `passwd/22_passwd_usage`; provides deterministic GID/name mapping in the test environment.
- **Important symbols/configuration**:
  - Format: `group_name:passwd_field:gid:members`.
  - Mostly `x` in password field (expects secure group data in `gshadow`).
  - Includes classic system groups (`root`, `daemon`, `sudo`, `shadow`, `nogroup`) and Debian-specific entries (`crontab`, `Debian-exim`).
  - `nogroup` at GID `65534` aligns with common Debian conventions.
- **Dependencies**:
  - Must stay consistent with [`/etc/gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/gshadow ) for group names.
  - Indirectly coupled to [`/etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/passwd ) primary GIDs.
- **Integration role**: Used by passwd/account tooling during lookup and validation in the test harness.
- **Risks**:
  - Group present here but missing in `gshadow` can trigger tool warnings/errors in strict paths.
  - Static numeric IDs may not match non-Debian assumptions if reused outside this test fixture.
- **Study notes**:
  - Good reference for baseline system-group topology expected by Debian-style shadow tests.

## `sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `group` for the same passwd usage test.
- **Important symbols/configuration**:
  - Format: `group_name:passwd:admins:members`.
  - Most entries use `*` (no valid group password login path).
  - `crontab` and `Debian-exim` use `x`, indicating delegated/placeholder password handling semantics.
- **Dependencies**:
  - Name parity expected with [`/etc/group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/group ).
  - Consumed by shadow utilities (group management/validation code paths).
- **Integration role**: Enables tests to exercise behavior when `group` password field is shadowed and when secure group metadata exists.
- **Risks**:
  - Any name mismatch with `group` can break consistency checks.
  - `*`/`x` semantics are implementation-sensitive; tests relying on exact interpretation can be brittle across tool versions.
- **Study notes**:
  - Fixture appears intentionally minimal (empty admin/member lists) to isolate passwd-usage behavior from membership complexity.

## `sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/passwd`

- **Purpose**: Account database fixture defining users, UID/GID, homes, and shells for passwd command behavior tests.
- **Important symbols/configuration**:
  - Format: `user:passwd_field:uid:gid:gecos:home:shell`.
  - Password field is `x` for shadowed auth.
  - Mix of system/service users and special accounts (`nobody` UID/GID `65534`, `Debian-exim` shell `/bin/false`).
  - `root` uses `/bin/bash`; most service users use `/bin/sh`; `sync` uses `/bin/sync`.
- **Dependencies**:
  - Primary GIDs must exist in [`/etc/group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/group ).
  - Usernames must match [`/etc/shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/shadow ) for password-aging/auth metadata.
- **Integration role**: Core identity source for passwd utility test flows (user lookup, account eligibility, shell/home metadata side effects).
- **Risks**:
  - Missing passwd↔shadow entries can cause authentication/update failures.
  - Service-account shells (`/bin/false`, `/bin/sync`) may affect test assumptions if commands attempt interactive login behavior.
- **Study notes**:
  - Dataset is Debian-like and intentionally excludes many real-world interactive users to keep behavior deterministic.

## `sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/shadow`

- **Purpose**: Secure password/aging fixture corresponding to passwd users in test `22_passwd_usage`.
- **Important symbols/configuration**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt style hash (`$1$...`), others mostly `*` (locked/non-usable), and `Debian-exim` uses `!` (explicitly disabled).
  - Aging defaults commonly set to `min=0`, `max=99999`, `warn=7`.
  - `lastchg` values (`12977`, `12991`) are fixed numeric day counts for reproducibility.
- **Dependencies**:
  - Must align one-to-one by username with [`/etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/22_passwd_usage/config/etc/passwd ).
  - Parsed by shadow-suite passwd/auth code for lock and expiry behavior.
- **Integration role**: Drives password usability and expiry-state branches under test, especially root vs locked service users.
- **Risks**:
  - Legacy hash type (`$1$` MD5-crypt) is weak by modern standards; fine for fixture, risky if copied to real systems.
  - `*` vs `!` distinctions can produce subtle behavior differences across tools/pam configs.
- **Study notes**:
  - This fixture is good for testing command usage/validation paths, not modern password-policy defaults.

