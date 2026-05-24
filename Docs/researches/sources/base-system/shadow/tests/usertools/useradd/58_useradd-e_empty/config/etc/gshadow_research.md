# Research: sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config/etc/gshadow

Source group: `group-007926-8691bbe29ea7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `useradd` test case `58_useradd-e_empty`; defines available groups and fixed GIDs before test actions.
- **Important symbols/config**: Standard group format `name:x:GID:members`. Most member lists are empty. Includes system groups (`root`, `daemon`, `sudo`, etc.), regular `users` (GID 100), and `nogroup` (65534).
- **Dependencies**: Must align with `gshadow` group names and with primary GIDs referenced in `passwd`.
- **Integration role**: Provides deterministic group namespace so `useradd` behavior can be validated without host-system contamination.
- **Risks**: Inconsistencies with `passwd`/`gshadow` would cause false test failures unrelated to `-e` logic.
- **Study notes**: Presence of distro-specific entries (`Debian-exim`, `crontab`) suggests Debian-like fixture fidelity is intentional.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config/etc/gshadow`

- **Purpose**: Secure-group companion fixture for `/etc/group`, used by shadow utilities during account/group operations.
- **Important symbols/config**: Format `group:passwd:admins:members`. Most entries use `*` (locked/unusable group password). `crontab` and `Debian-exim` use `x`, which is notable versus the dominant `*`.
- **Dependencies**: Group names must correspond 1:1 with `/etc/group` for tool consistency checks.
- **Integration role**: Ensures `useradd` test runs against environments where both group databases exist and are parseable.
- **Risks**: Any mismatch with `/etc/group` can trigger validation failures and mask the real `useradd -e ""` behavior under test.
- **Study notes**: Empty admin/member fields across entries keep fixture minimal and avoid side effects from group membership rules.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture listing existing accounts, UIDs/GIDs, homes, and shells.
- **Important symbols/config**: Format `user:x:uid:gid:gecos:home:shell`. Password field is `x` (shadow-backed). Includes service/system users and `nobody` (65534). Shells vary (`/bin/sh`, `/bin/false`, `/bin/sync`).
- **Dependencies**: Primary GIDs must exist in `/etc/group`; password state is resolved through `/etc/shadow`.
- **Integration role**: Defines preexisting account space so `useradd` UID/GID allocation and account-field behavior can be checked predictably.
- **Risks**: UID/GID collisions or missing group IDs would break test setup semantics.
- **Study notes**: `Debian-exim` has empty GECOS and `/bin/false`, indicating realistic service-account modeling rather than synthetic-only entries.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config/etc/shadow`

- **Purpose**: Secure password/aging fixture for accounts in `/etc/passwd`; critical for testing expiry-related flags like `-e`.
- **Important symbols/config**: Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`. Most service users use `*`; `Debian-exim` uses `!` (locked). Root has an MD5-style hash (`$1$...`). Expire fields are empty across shown entries.
- **Dependencies**: Usernames must match `/etc/passwd`; aging semantics are consumed directly by shadow tools.
- **Integration role**: Provides known starting aging/expiry state so changes introduced by `useradd -e ""` can be isolated.
- **Risks**: Real-looking root hash is weak/legacy style for modern standards (fine for fixture, risky if reused elsewhere). Date fields are fixed epoch-day values and may be misread without context.
- **Study notes**: Empty `expire` column is likely central to this test variant (`e_empty`), making this file the primary assertion surface.

