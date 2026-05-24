# Research: sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/gshadow

Source group: `group-006687-36e212eff7db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `newusers` negative-UID error test case.
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - Mostly system groups with low numeric GIDs plus `users:100`, `nogroup:65534`.
  - Includes distro-specific entries like `crontab:101`, `Debian-exim:102`.
- **Dependencies**:
  - Must stay aligned with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/passwd) primary GIDs.
  - Paired with [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/gshadow) for group security metadata.
- **Integration role**:
  - Provides deterministic group namespace so `newusers` behavior is isolated to UID validation (the test target), not missing-group failures.
- **Risks**:
  - Any mismatch with `passwd`/`gshadow` can cause unrelated failures and hide the negative-UID signal.
  - Reordering/removing canonical groups may alter parser or lookup behavior in subtle ways.
- **Study notes**:
  - Check whether test harness requires strict content equality vs functional validity.
  - Verify if supplemental member lists are intentionally empty for all groups.

## FILE: `sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for secure group database consistency in the test environment.
- **Important symbols/config**:
  - `group:password:admins:members` format.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating password data handled elsewhere/conventionally non-direct.
- **Dependencies**:
  - One-to-one name alignment with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/group).
- **Integration role**:
  - Prevents group DB inconsistency errors during `newusers` execution, keeping focus on UID validation path.
- **Risks**:
  - Missing or extra group names vs `group` can trigger integrity checks before UID logic is exercised.
- **Study notes**:
  - Confirm whether the test runner enforces `grpck`-style consistency as part of setup/teardown.

## FILE: `sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining existing accounts before invoking `newusers`.
- **Important symbols/config**:
  - Standard `login:x:UID:GID:gecos:home:shell`.
  - System users with low UIDs, `nobody:65534:65534`, `Debian-exim:102:102`.
  - Service shells mostly `/bin/sh`; disabled service account shell `/bin/false` for `Debian-exim`.
- **Dependencies**:
  - Primary GIDs must exist in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/group).
  - Password placeholders map to actual credential state in [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/shadow).
- **Integration role**:
  - Establishes preexisting UID/GID namespace; negative UID input should fail against parser/policy, not because baseline users are malformed.
- **Risks**:
  - UID/GID collisions or accidental edits can change expected `newusers` conflict/validation path.
  - Field-format mistakes can cause parse failure earlier than the intended negative-UID check.
- **Study notes**:
  - Validate whether test assumes Debian-like defaults (account names/IDs) for golden output matching.

## FILE: `sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture matching passwd users for authentication/aging metadata.
- **Important symbols/config**:
  - `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has empty password field (`root::...`), many system accounts are locked with `*`, `Debian-exim` uses `!`.
  - Aging defaults commonly `0:99999:7`.
- **Dependencies**:
  - Username set must match [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/config/etc/passwd).
- **Integration role**:
  - Ensures `newusers` can read/update account DB in a realistic, internally consistent state while testing rejection of negative UIDs.
- **Risks**:
  - Inconsistency with `passwd` can fail user DB checks and obscure the specific negative-UID assertion.
  - Security-sensitive markers (`*`, `!`, empty) are semantically different; accidental normalization may change behavior.
- **Study notes**:
  - Confirm whether empty `root` password is deliberate fixture minimalism or legacy baseline artifact.
  - If test checks exact file diffs, preserve timestamp-like `lastchg` values as-is.

