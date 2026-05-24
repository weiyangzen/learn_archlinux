# Research: sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config/etc/gshadow

Source group: `group-007806-8cc285739352`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config/etc/group`
- Purpose: Baseline `/etc/group` fixture for `shadow` `useradd` test case `28_useradd_usage-U_with-g`; defines existing groups/GIDs before `useradd` runs.
- Important symbols/config:
  - System groups `0..102` plus `users:x:100:` and `nogroup:x:65534:`.
  - No `foo` group with GID `1000` appears, even though `foo` user exists in `passwd`.
  - `crontab` and `Debian-exim` are explicitly present, likely for Debian-like realism.
- Dependencies: Must stay consistent with `gshadow` entries (same group names) and with `passwd` primary GIDs expected to exist.
- Integration role: `useradd` reads this file to resolve `-g <group>` and to decide whether `-U` needs/creates a user-private group.
- Risks:
  - Cross-file inconsistency risk (`foo` has GID 1000 in `passwd`, but no matching group here).
  - Any accidental group rename/removal can change test semantics for `-g`.
- Study notes: For this case, focus on how `useradd` handles explicit `-g` when `-U` is also passed.

## `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config/etc/gshadow`
- Purpose: Secure-group companion fixture for `/etc/group`.
- Important symbols/config:
  - Nearly all groups use `*` (no group password login).
  - `crontab` and `Debian-exim` use `x` in password field (distinct from `*` pattern used elsewhere).
- Dependencies: Should mirror `/etc/group` one-to-one by group name; shadow tools update both files together.
- Integration role: Validates that group database operations in test flow keep regular and shadow group files coherent.
- Risks:
  - Divergence from `/etc/group` can produce test failures unrelated to `-U/-g` logic.
  - Password-field style differences (`*` vs `x`) may affect strict comparators in tests.
- Study notes: Treat this as structural integrity data, not user-facing auth behavior.

## `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config/etc/passwd`
- Purpose: Baseline account database for the test environment.
- Important symbols/config:
  - Standard system/service accounts plus `Debian-exim`.
  - `foo:x:1000:1000::/nonexistent:/bin/sh` is pre-existing.
- Dependencies:
  - Primary GIDs should typically map into `/etc/group`.
  - Account names should typically map into `/etc/shadow`.
- Integration role: `useradd` checks this file for username/UID conflicts and writes new account records here.
- Risks:
  - `foo` appears without matching group (`gid 1000`) and without shadow entry; if intentional, this can probe edge behavior, but it is also a fragility point.
  - `/nonexistent` homes and `/bin/sh` shells are test-friendly but not production-like defaults.
- Study notes: Verify whether `foo` is a deliberate precondition for collision/path testing in this case.

## `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config/etc/shadow`
- Purpose: Baseline password-aging/auth metadata corresponding to `/etc/passwd`.
- Important symbols/config:
  - `root` has an MD5-style hash (`$1$...`), most others are locked with `*`.
  - `Debian-exim` is locked with `!`.
  - No `foo` shadow entry exists.
- Dependencies: Must align with `/etc/passwd` usernames for account-management tools to behave predictably.
- Integration role: `useradd`/`passwd`/shadow-utils use this for password state and aging fields when creating/updating users.
- Risks:
  - Missing `foo` entry is a consistency gap that may trigger repair paths or undefined assumptions in some tooling.
  - Legacy hash style for `root` is fine for fixture realism, but should not be read as security guidance.
- Study notes: For `useradd` behavior analysis, track whether test assertions care about shadow row creation timing and lock state defaults.

