# Research: sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/config/etc/gshadow

Source group: `group-007347-be4e401575cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Group database fixture for the `10_userdel_del_homedir_wrong_owner` usertools test; provides baseline system groups plus test-relevant memberships.
- **Important symbols/configuration:** `users:x:100:foo` adds `foo` as a supplementary member of GID 100; `foo:x:1000:` defines a private group for user `foo`; standard low-ID system groups are present to mimic a realistic `/etc/group`.
- **Dependencies:** Must stay consistent with `/etc/passwd` (`foo` has primary GID `1000`) and `/etc/gshadow` (same group names/order expected by many parsers/tools).
- **Integration role:** Consumed by `userdel` test harness when validating account/group cleanup behavior while deleting `foo`.
- **Risks:** If `foo` is removed from `users` or GID mappings drift from passwd/gshadow, test behavior may change from “home-dir ownership/deletion” to unrelated group-consistency failures.
- **Study notes:** This fixture intentionally models both primary group ownership (`foo:1000`) and supplemental membership (`users:100`) to exercise multi-group account state.

## `config/etc/gshadow`
- **Purpose:** Shadow-group counterpart fixture to `/etc/group`, used for consistency checks in account-management tools.
- **Important symbols/configuration:** Most entries use `*` as locked/no group password; `crontab` and `Debian-exim` use `x`; `foo:*::` exists for the test user’s private group.
- **Dependencies:** Name alignment with `/etc/group` is critical; many tools expect 1:1 group presence between `group` and `gshadow`.
- **Integration role:** Lets `userdel` and related utilities run in an environment resembling real systems where gshadow is enabled.
- **Risks:** Divergence from `/etc/group` can cause parser or validation failures unrelated to the intended wrong-owner home-directory scenario.
- **Study notes:** No explicit group admins/members are defined here (last two fields empty), so effective membership is driven by `/etc/group`.

## `config/etc/passwd`
- **Purpose:** User account fixture for the test, including a target account `foo` intended for deletion scenarios.
- **Important symbols/configuration:** `foo:x:1000:1000::/home/foo:/bin/false` defines UID/GID/home/shell; `nobody`/system users provide realistic baseline; many service users use `/bin/sh` or non-login shells.
- **Dependencies:** `foo` must match `/etc/shadow` entry for auth metadata and `/etc/group`/`/etc/gshadow` for primary/supplementary group consistency.
- **Integration role:** Primary identity source used by `userdel` to locate account, UID, primary group, and home directory path (`/home/foo`).
- **Risks:** Changing `foo` home, UID/GID, or shell can alter which code path is tested (especially home-directory deletion logic).
- **Study notes:** Presence of `/home/foo` here is the key linkage to the “delete home dir” behavior; ownership mismatch is likely created outside these files in filesystem setup.

## `config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`, including lock states for service/test users.
- **Important symbols/configuration:** `foo:!:...` and `Debian-exim:!:...` are locked accounts; most system users use `*`; root has a hashed password entry.
- **Dependencies:** Username set must align with `/etc/passwd`; account-management tools often refuse or warn on mismatched passwd/shadow state.
- **Integration role:** Provides realistic shadow presence so `userdel` test runs under normal shadow-enabled semantics.
- **Risks:** Missing or mismatched `foo` shadow record could shift failure mode away from home-directory owner checks to account-database integrity errors.
- **Study notes:** The locked `foo` account indicates this fixture targets lifecycle/deletion behavior rather than login/authentication behavior.

