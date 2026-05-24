# Research: sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config/etc/gshadow

Source group: `group-007854-dd8bd691d096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `useradd` regression test (`default INACTIVE invalid2` case). It seeds known group database state before test execution.
- **Important symbols/config**: Classic group format `name:x:GID:members`; mostly Debian-like system groups plus `users` (GID 100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102).
- **Dependencies**: Must stay consistent with primary GIDs referenced in `passwd`; indirectly paired with `gshadow` for secure group metadata.
- **Integration role**: `useradd` reads this to resolve default/new group behavior and to avoid GID/name collisions while the test exercises invalid `INACTIVE` default handling.
- **Risks**: Fixture is distro-shaped (Debian IDs/names), so behavior may differ if code under test assumes other defaults; accidental GID drift vs `passwd` can cause false failures.
- **Study notes**: Compare this file against neighboring `40_useradd_default_INACTIVE_*` cases to isolate what changed for `invalid2` (likely not this file, but another config such as `default/useradd`).

## `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config/etc/gshadow`

- **Purpose**: Baseline `/etc/gshadow` companion to the `group` fixture.
- **Important symbols/config**: Format `group:passwd:admins:members`; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Name order/content should align with `group` entries; tools in shadow suite may validate both files together.
- **Integration role**: Ensures group security metadata exists so `useradd`/related library code runs in realistic conditions.
- **Risks**: Marker differences (`*` vs `x`) can be semantically significant in some paths; mismatch with `group` would test parser error paths instead of `INACTIVE` logic.
- **Study notes**: Verify in upstream shadow docs/tests whether `x` here is intentional for these two groups or legacy fixture residue.

## `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture with system/service accounts only.
- **Important symbols/config**: Standard fields `name:x:UID:GID:GECOS:home:shell`; includes `root`, daemon/service users, `nobody` (65534), and `Debian-exim` (102, shell `/bin/false`).
- **Dependencies**: Primary GIDs must exist in `group`; each account should have a corresponding `shadow` line.
- **Integration role**: Starting account namespace against which `useradd` creates a new user during invalid default INACTIVE scenario.
- **Risks**: UID/GID collisions if test inserts fixed IDs; shell/home defaults here may influence fallback logic if test config is incomplete.
- **Study notes**: Expected assertions likely check newly added passwd/shadow entries rather than existing system users; locate expected-output files for exact pass criteria.

## `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password-aging and lock-state metadata.
- **Important symbols/config**: Format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most service users use `*`, `Debian-exim` uses `!`, root has a real hash.
- **Dependencies**: Must align 1:1 with usernames in `passwd`; `useradd` writes new account aging fields here based on defaults (including tested `INACTIVE` behavior).
- **Integration role**: Critical file for this test theme, since `INACTIVE` maps to the shadow inactive/expiration fields for newly created users.
- **Risks**: If fixture dates/aging fields are interpreted differently across builds, assertions can be brittle; real root hash in fixture is sensitive but acceptable in test-only context.
- **Study notes**: For this specific case, inspect how test validates inactive field when default is invalid (`invalid2`), and whether code should reject, ignore, or fallback.

