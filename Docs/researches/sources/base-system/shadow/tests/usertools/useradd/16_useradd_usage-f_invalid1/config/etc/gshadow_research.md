# Research: sources/base-system/shadow/tests/usertools/useradd/16_useradd_usage-f_invalid1/config/etc/gshadow

Source group: `group-007758-3b16d3ed1e52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for this `useradd` test case (`16_useradd_usage-f_invalid1`), giving deterministic GID/name state before command execution.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed GIDs; includes distro-specific entries like `crontab` (101) and `Debian-exim` (102).
- **Dependencies:** Must stay consistent with `gshadow` group names and with `passwd` primary GIDs used by accounts.
- **Integration role:** `useradd`/shadow test harness will read this file as `/etc/group` in isolated test config; used for group existence/collision checks and default group assignment logic.
- **Risks:** Any mismatch with `gshadow` or missing expected system groups can cause failures unrelated to `-f` usage parsing; duplicate/moved GIDs would change behavior in side paths.
- **Study notes:** This fixture appears intentionally Debian-like and minimal-member (empty member lists) to isolate option-validation behavior from membership complexity.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for group security metadata.
- **Important symbols/config:** Most groups use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`; all entries are `group:passwd:admins:members` with empty admin/member fields.
- **Dependencies:** One-to-one name alignment with `group` is required; group tools often assume both files are synchronized.
- **Integration role:** Provides a complete `/etc/gshadow` so `useradd` and related helper routines can run without missing-file edge behavior.
- **Risks:** `group`/`gshadow` divergence can trigger validation/repair paths and mask the targeted invalid-usage test intent.
- **Study notes:** Password-field variation (`*` vs `x`) suggests fixture realism rather than strict uniformity; no explicit group admins/members keeps parsing straightforward.

### `config/etc/passwd`
- **Purpose:** Base account database fixture supplying existing users, UIDs, primary GIDs, homes, and shells.
- **Important symbols/config:** Includes canonical system accounts plus `nobody` (65534) and `Debian-exim` (102); shells largely `/bin/sh`, with `root` `/bin/bash`, `sync` `/bin/sync`, `Debian-exim` `/bin/false`.
- **Dependencies:** Primary GIDs must exist in `group`; usernames should match entries in `shadow`.
- **Integration role:** `useradd` consults this file for username/UID collisions, UID allocation starting context, and account metadata defaults/validation.
- **Risks:** Inconsistent UID/GID landscape or missing correlated `shadow` rows can produce failures unrelated to command-line usage validation.
- **Study notes:** Dataset is system-account heavy and contains no regular human user account, likely to keep UID-selection and naming space predictable in tests.

### `config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `passwd`.
- **Important symbols/config:** `root` has a concrete hash; most system users have `*` (login disabled); `Debian-exim` has `!`; aging fields mostly `12977/12991:0:99999:7`.
- **Dependencies:** Username one-to-one consistency with `passwd` is essential.
- **Integration role:** Ensures account creation/modification code paths that touch shadow data can execute in a realistic environment, even if this case focuses on invalid option usage.
- **Risks:** Real hash material in fixture may be sensitive from a policy standpoint (even if historical/test-only); aging-field drift can alter unrelated account-policy checks.
- **Study notes:** Mix of `*` and `!` reflects different lock semantics and is useful for broader shadow-suite realism, though likely not central to this specific `usage -f invalid` case.

