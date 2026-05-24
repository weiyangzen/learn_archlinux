# Research: sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config/etc/gshadow

Source group: `group-007818-158cd797db6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `shadow` `useradd` test case (`31_useradd_usage_user_with-D`), giving deterministic group database state.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:GID:member_list`.
  - Most entries use `x` in password field (expects shadowed group passwords in `gshadow`).
  - Includes standard low-numbered system groups (`root` 0, `daemon` 1, etc.), regular groups (`users` 100), and special high GID (`nogroup` 65534).
  - `crontab` and `Debian-exim` appear with explicit GIDs (101, 102), matching distro-like layout.
- **Dependencies**: Must align with `gshadow` (same group names) and with users’ primary GIDs in `passwd`.
- **Integration role**: Input database used by `useradd`/`group` resolution during test execution.
- **Risks**:
  - Any mismatch with `gshadow` or `passwd` can cause test behavior to diverge from intent.
  - Sparse member lists mean tests here validate default existence/mapping more than membership semantics.
- **Study notes**: Good file to inspect when validating GID assignment behavior and system/non-system group boundaries.

### `sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config/etc/gshadow`
- **Purpose**: Shadowed group security fixture paired with `group` for the same test scenario.
- **Important symbols/config**:
  - Format: `group_name:encrypted_or_status:admins:members`.
  - Most groups use `*` (logins/group-password usage effectively disabled).
  - `crontab` and `Debian-exim` use `x` instead of `*`, which is a notable variation in this fixture.
- **Dependencies**: Must stay name-synchronized with `group`; tooling may assume one-to-one entries.
- **Integration role**: Lets shadow-suite tools operate with realistic group-shadow presence while testing `useradd` behavior.
- **Risks**:
  - `*` vs `x` semantics can subtly affect tools that check lock/password state.
  - Drift from `group` list can trigger parse or lookup failures.
- **Study notes**: Compare directly against `group` when debugging group-password or group lookup related test failures.

### `sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config/etc/passwd`
- **Purpose**: Baseline account database fixture used by the `useradd` test.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Contains only pre-existing system/service users (no normal interactive user besides `root`).
  - Uses common service shells (`/bin/sh`, `/bin/false`) and non-login/system homes.
  - Primary GIDs map into `group` entries (e.g., `www-data` 33, `Debian-exim` 102).
- **Dependencies**: Coupled with `group` (GID targets) and `shadow` (password/aging for same usernames).
- **Integration role**: Starting state for user existence checks, UID/GID allocation behavior, and default-account handling under `useradd`.
- **Risks**:
  - Fixture is distro-flavored (Debian-like); assumptions may not generalize across all environments.
  - Missing/incorrect GID targets would break account resolution during test.
- **Study notes**: Useful baseline to reason about whether `useradd -D`-related behavior should mutate defaults only vs account tables.

### `sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config/etc/shadow`
- **Purpose**: Secure password/aging fixture corresponding to `passwd` entries for the test.
- **Important symbols/config**:
  - Format: `user:hash_or_status:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash; most service accounts use `*` (disabled), `Debian-exim` uses `!` (locked).
  - Aging defaults are mostly `0:99999:7`, with historical day counters (`12977`, `12991`).
- **Dependencies**: Must match usernames in `passwd`; shadow tools rely on field count and ordering.
- **Integration role**: Ensures `useradd` and related utilities run against realistic locked/system-account password states.
- **Risks**:
  - Old hash format (`$1$` MD5-style for root) is weak by modern standards; acceptable for fixture realism but not production guidance.
  - Status marker differences (`*` vs `!`) can influence lock-state-sensitive code paths.
- **Study notes**: Key for understanding how tests distinguish “no valid password” vs “explicitly locked” accounts.

