# Research: sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/data/gshadow

Source group: `group-007908-59480a55654c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/data/group`
- **Purpose**: Fixture for `/etc/group` in test `53_useradd-G_empty`; defines baseline groups before running `useradd`.
- **Important symbols/config**:
  - `foo:x:1000:` creates a normal group with no members.
  - `nogroup:x:65534:` and many low-ID system groups model a Debian-like baseline.
  - Format is `name:passwd:GID:user_list`.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - `foo` GID aligns with `passwd` primary GID for user `foo` (1000).
- **Integration role**: Used by the test harness as the group database state; likely validates that `useradd -G ""` does not incorrectly alter supplementary memberships.
- **Risks**:
  - Name/GID drift vs `gshadow` or `passwd` can cause setup failures unrelated to `-G` behavior.
  - Extra members added to `foo` would change test assumptions.
- **Study notes**: This file is about group topology, not authentication; most password fields are placeholder `x`.

## `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/data/gshadow`
- **Purpose**: Companion fixture for `/etc/gshadow`.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (no direct group password usage); `foo:!::` is locked.
  - `crontab` and `Debian-exim` use `x`, intentionally mixed with `*`/`!`.
- **Dependencies**:
  - Group names must match `group` exactly.
- **Integration role**: Ensures `useradd` path touching supplementary groups is tested with real `gshadow` semantics.
- **Risks**:
  - Any missing/mismatched entry vs `group` can trigger parser/update errors and mask the `-G` empty-argument behavior.
- **Study notes**: Mixed password markers are useful coverage for parser robustness.

## `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/data/passwd`
- **Purpose**: Fixture for `/etc/passwd` user account baseline.
- **Important symbols/config**:
  - `foo:x:1000:1000::/tmp/foo:/bin/foobar` is a preexisting regular user.
  - Includes standard system/service users and `nobody`.
  - Format: `name:passwd:UID:GID:GECOS:home:shell`.
- **Dependencies**:
  - `foo` GID `1000` must exist in `group`.
  - Usernames should align with `shadow`.
- **Integration role**: Establishes account namespace before invoking `useradd`; may test behavior when adding/changing users with an empty supplementary group option.
- **Risks**:
  - Unusual shell (`/bin/foobar`) is likely intentional; changing it could reduce edge-case coverage.
  - UID/GID inconsistencies can fail account operations before `-G` handling is exercised.
- **Study notes**: `passwd` alone doesn’t encode password aging/lock state; that is in `shadow`.

## `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/data/shadow`
- **Purpose**: Fixture for `/etc/shadow` password and aging metadata.
- **Important symbols/config**:
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!:@TODAY@:0:99999:7:12:13849:` uses `!` (locked) plus `@TODAY@` placeholder token.
  - Most system users have `*` and fixed `lastchg` values; root has an actual hash.
- **Dependencies**:
  - Usernames must match `passwd`.
  - `@TODAY@` implies harness-side token substitution or dynamic compare logic.
- **Integration role**: Lets test verify `useradd` effects without real host shadow state, including date-sensitive fields.
- **Risks**:
  - If `@TODAY@` replacement is broken, test can fail nondeterministically by date.
  - Shadow/passwd mismatch causes account DB integrity errors, obscuring target behavior.
- **Study notes**: Distinguish lock markers: `!` typically locked account; `*` commonly non-login/system placeholder.

