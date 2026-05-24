# Research: sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config/etc/gshadow

Source group: `group-007710-1d37c76b1dc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config/etc/group`
- **Purpose**: Baseline group database fixture for a `useradd` test scenario (“usage_2_users”), defining pre-existing groups and fixed GIDs before test actions run.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with explicit GIDs.
  - `users:x:100:` is notable as a common default non-system group.
  - `crontab:x:101:` and `Debian-exim:x:102:` indicate distro-specific baseline content.
  - Empty member lists in all entries keep initial membership deterministic.
- **Dependencies**:
  - Must align with `gshadow` group names.
  - Referenced by `useradd`/NSS logic when resolving default or supplementary groups.
- **Integration role**: Provides deterministic pre-state so assertions can isolate how `useradd` mutates group-related files when adding two users.
- **Risks**:
  - Hardcoded distro-era group set may be brittle if test expectations are reused on different baselines.
  - Any divergence from `gshadow` can cause tool warnings/errors and false test failures.
- **Study notes**: Track whether test later expects creation/reuse of group `users` (GID 100) or per-user private groups relative to this seed.

## `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config/etc/gshadow`
- **Purpose**: Shadowed group security fixture matching `group`, controlling admin/member/password metadata for groups.
- **Important symbols/config**:
  - Most entries are `*` (locked/no group password).
  - `crontab:x::` and `Debian-exim:x::` use `x` instead of `*`, a deliberate variation that may mirror expected distro state.
  - No admins/members preset (`::` fields empty), keeping membership evolution test-driven.
- **Dependencies**:
  - One-to-one name alignment with `/etc/group` is required.
  - Parsed/updated by shadow tools (`gpasswd`, `groupadd`, possibly `useradd` when group membership is touched).
- **Integration role**: Companion file ensuring group operations in test run against coherent dual-database state (`group` + `gshadow`).
- **Risks**:
  - Mixed `*` vs `x` semantics can be misunderstood by maintainers if not documented in test expectations.
  - Missing synchronization with `/etc/group` would invalidate test isolation.
- **Study notes**: If assertions involve exact file diffs, confirm whether `useradd` preserves existing `*`/`x` style or normalizes entries.

## `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config/etc/passwd`
- **Purpose**: Baseline account database fixture for user-creation testing, defining existing users, UIDs/GIDs, homes, and shells.
- **Important symbols/config**:
  - Includes core system/service users and `nobody` (UID/GID 65534).
  - Highest regular listed UID appears to be `102` (`Debian-exim`), leaving room for deterministic allocation of new UIDs.
  - Shell diversity (`/bin/sh`, `/bin/false`, `/bin/sync`) models realistic mixed accounts.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password references (`x`) depend on corresponding `/etc/shadow` entries.
- **Integration role**: Primary input for `useradd` UID allocation and duplicate-name/UID checks during the “2 users” workflow.
- **Risks**:
  - UID allocation expectations can break if test harness or defaults (`UID_MIN`) differ from fixture assumptions.
  - Service-user-heavy baseline may hide edge cases for normal interactive-user defaults unless explicitly asserted.
- **Study notes**: For this scenario, verify how next UID is computed from this seed and whether both added users are expected to be sequential.

## `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config/etc/shadow`
- **Purpose**: Baseline secure password-aging fixture paired with `passwd`, used by `useradd` when creating shadow entries for new users.
- **Important symbols/config**:
  - `root` has an MD5-crypt hash (`$1$...`), others mostly locked with `*`; `Debian-exim` uses `!`.
  - Aging fields are populated (`lastchg`, `min=0`, `max=99999`, `warn=7`) consistently across entries.
- **Dependencies**:
  - Entry names must match `/etc/passwd`.
  - Behavior depends on shadow-utils defaults for new entry aging/password lock state.
- **Integration role**: Establishes canonical pre-state so test can validate exact shadow entry creation for each new user.
- **Risks**:
  - Old hash format (`$1$`) signals legacy fixture; portability/security expectations may differ from modern defaults.
  - `*` vs `!` lock markers may produce subtle expectation drift if tooling semantics change.
- **Study notes**: Compare generated new-user shadow lines against this baseline’s aging pattern; key check is whether tool inherits default aging policy consistently for both users.

