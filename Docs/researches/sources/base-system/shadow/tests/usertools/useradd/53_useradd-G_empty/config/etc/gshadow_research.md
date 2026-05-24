# Research: sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config/etc/gshadow

Source group: `group-007906-2c8f2b51cb32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `useradd` test case `53_useradd-G_empty`, providing a realistic pre-existing group database.
- **Important symbols/configuration**: Standard `name:x:GID:members` entries; broad Debian-like system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, `crontab`, `Debian-exim`). Member lists are empty for all groups.
- **Dependencies**: Must stay consistent with matching entries in `gshadow`; GIDs should align with primary GIDs referenced from `passwd`.
- **Integration role**: Lets the test isolate behavior of `useradd -G ""` (empty supplementary-group argument) against a non-trivial group namespace.
- **Risks**: Any group/gid mismatch vs `passwd`/`gshadow` can produce failures unrelated to `-G` parsing; adding/removing groups may change expected default-group resolution behavior in tests.
- **Study notes**: Presence of `users:x:100:` and `nogroup:x:65534:` is useful for checking fallback/edge cases; no supplemental members simplifies assertion diffs.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config/etc/gshadow`

- **Purpose**: Shadow-group fixture paired with `group`, used by shadow utilities when validating/updating group security metadata.
- **Important symbols/configuration**: `name:password:admins:members` format; most entries use `*` (locked/no group password), with empty admin/member lists; `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Requires one-to-one name alignment with `/etc/group`; semantic interpretation of `*`/`x` depends on shadow tools.
- **Integration role**: Ensures `useradd` test runs in an environment where both public and shadow group files exist and are parseable.
- **Risks**: Divergence from `/etc/group` can trigger integrity-check errors; `x` vs `*` differences may affect tooling behavior if the test later exercises group password fields.
- **Study notes**: Empty admin/member fields across all groups reduce noise, making it easier to detect unintended supplemental-group side effects.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config/etc/passwd`

- **Purpose**: Baseline account database fixture for `useradd` tests.
- **Important symbols/configuration**: Standard `name:x:UID:GID:gecos:home:shell`; includes core system accounts plus `nobody` and `Debian-exim`; shells vary (`/bin/sh`, `/bin/false`, `/bin/sync`).
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames should map to `/etc/shadow` entries.
- **Integration role**: Defines initial UID/GID namespace so `useradd` behavior (especially group attachment when `-G` is empty) can be evaluated deterministically.
- **Risks**: UID/GID collisions or missing referenced groups/users would confound test intent; changing account set can shift allocator behavior in `useradd`.
- **Study notes**: No regular human user account is pre-seeded, which helps isolate creation logic for the new test user.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config/etc/shadow`

- **Purpose**: Password-aging/security fixture corresponding to `passwd`.
- **Important symbols/configuration**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-style hash (`$1$...`), most system users are `*`-locked, `Debian-exim` is `!`-locked; common aging values (`0:99999:7`).
- **Dependencies**: Requires username parity with `/etc/passwd`; parsed by shadow library/utilities during user operations.
- **Integration role**: Provides a complete shadow-aware environment so user creation tests run under realistic account-security metadata.
- **Risks**: Username mismatches with `passwd` can fail early; hash/lock marker changes may alter auth-related side effects in broader test suites.
- **Study notes**: Mixed lock markers (`*` and `!`) indicate fixture intentionally preserves real-world variance while not depending on login-capable test accounts.

