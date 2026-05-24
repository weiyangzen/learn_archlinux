# Research: sources/base-system/shadow/tests/newusers/29_create_user_error_invalid_username_valid_groupname/config/etc/gshadow

Source group: `group-006705-aca9ab43c966`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for `newusers` test case `29_create_user_error_invalid_username_valid_groupname`.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; includes many system groups plus `users` (GID 100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102).
- **Dependencies:** Must align with `gshadow` group names and GIDs used by `passwd` primary group fields.
- **Integration role:** Provides the “valid groupname exists” side of the test while username is intentionally invalid in test input (not shown here).
- **Risks:** Any typo or missing group entry could make failure mode ambiguous (group lookup failure instead of username validation failure).
- **Study notes:** Member lists are empty across entries, keeping focus on existence/ID mapping, not membership behavior.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries are locked with `*`; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Group names must correspond 1:1 with `/etc/group`; parser behavior may differ for `*` vs `x` in password field.
- **Integration role:** Ensures group security metadata exists so `newusers` runs against a realistic NSS file set.
- **Risks:** Name drift from `/etc/group` can trigger consistency errors unrelated to target invalid-username path.
- **Study notes:** Empty admin/member fields reduce side effects from delegated group administration logic.

### `config/etc/passwd`
- **Purpose:** Baseline account database fixture for system users before test execution.
- **Important symbols/config:** Format `user:x:UID:GID:gecos:home:shell`; includes root/system users plus `Debian-exim`; `nobody` uses UID/GID 65534.
- **Dependencies:** GID values should exist in `/etc/group`; usernames should have matching entries in `/etc/shadow`.
- **Integration role:** Defines pre-existing namespace so test validates creation failure for malformed username without confounding from missing base accounts.
- **Risks:** UID/GID mismatch with group file or absent shadow peer can cause early account-db consistency failures.
- **Study notes:** No regular human users present; fixture is intentionally minimal/system-oriented.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config:** Format `user:hash:lastchg:min:max:warn:inactive:expire:flag`; mostly `*`-locked system accounts; `root` has empty hash; `Debian-exim` uses `!`.
- **Dependencies:** Username set should match `/etc/passwd` exactly for stable auth/account parsing.
- **Integration role:** Makes test environment realistic for tools that require complete passwd/shadow datasets during user-add flows.
- **Risks:** Unexpected hash states (e.g., empty root hash) could affect auth-related checks in broader suites, though likely irrelevant for username syntax validation.
- **Study notes:** Aging fields are uniform (`0:99999:7`) for most non-root entries, minimizing variability in account policy behavior.

