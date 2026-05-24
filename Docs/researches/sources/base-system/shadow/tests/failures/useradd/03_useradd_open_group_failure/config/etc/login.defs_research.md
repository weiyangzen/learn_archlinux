# Research: sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/login.defs

Source group: `group-005471-1547f751ca35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/group`
- **Purpose:** Fixture for `/etc/group` in a `useradd` failure test (`open_group_failure`), providing a realistic baseline group database.
- **Important symbols/config:** Standard Debian-like system groups (`root` GID 0 through service groups), `users` (GID 100), `nogroup` (65534), and service groups like `crontab` (101), `Debian-exim` (102). Password field is mostly `x`.
- **Dependencies:** Must stay consistent with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/gshadow ) group names and [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/passwd ) primary GIDs.
- **Integration role:** `useradd` reads this for group existence/assignment; in this test, failure likely comes from inability to open/write this DB, not from missing group content.
- **Risks:** Name/GID drift against `gshadow`/`passwd` can change failure mode from I/O failure to semantic failure.
- **Study notes:** No regular user groups in UID/GID 1000+ range; keeps allocation behavior deterministic with `login.defs`.

### `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/gshadow`
- **Purpose:** Secure group database companion fixture to `group`.
- **Important symbols/config:** Same group set as `group`; password field mostly `*` (locked), with `crontab` and `Debian-exim` using `x`; admin/member lists empty.
- **Dependencies:** Must mirror group names from [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/group ).
- **Integration role:** `useradd`/group utilities may update both `group` and `gshadow`; this file supports testing dual-database handling.
- **Risks:** Any missing or extra entry versus `group` can cause different error paths than intended open/write failure.
- **Study notes:** Mixed `*`/`x` values are useful for parser-path coverage.

### `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/login.defs`
- **Purpose:** Global shadow-tools config fixture controlling defaults for account/group creation and auth-related behavior.
- **Important symbols/config:**  
  - `UID_MIN 1000`, `UID_MAX 60000`  
  - `GID_MIN 100`, `GID_MAX 60000`  
  - `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`  
  - `MAIL_DIR /var/mail`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`
- **Dependencies:** Parsed by `useradd` and related shadow utilities; interacts with current contents of `passwd/group`.
- **Integration role:** Defines deterministic ID allocation policy during test execution.
- **Risks:** Contains many PAM-obsoleted comments/options; parser/warning behavior may vary by shadow version and affect noisy test output.
- **Study notes:** For this failure scenario, UID/GID range and `USERGROUPS_ENAB` are the most behavior-relevant settings.

### `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture with only system/service users.
- **Important symbols/config:** Users `root`..`gnats`, plus `nobody` (UID/GID 65534) and `Debian-exim` (UID/GID 102). Root uses `/bin/bash`; many services use `/bin/sh`; exim uses `/bin/false`.
- **Dependencies:** Primary GIDs must exist in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/group ); usernames must align with [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/shadow ).
- **Integration role:** Existing account namespace for `useradd` collision checks and next-UID computation.
- **Risks:** Inconsistencies with `shadow` or group IDs can redirect test outcomes away from intended group-file-open failure.
- **Study notes:** No normal user accounts (UID >= 1000), so new-user allocation path is cleanly isolated.

### `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/shadow`
- **Purpose:** Secure password-aging companion fixture to `passwd`.
- **Important symbols/config:** `root` has an MD5-style hash (`$1$...`), most accounts are locked with `*`, `Debian-exim` uses `!`; common aging fields (`...:0:99999:7:::`).
- **Dependencies:** Must match usernames in [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config/etc/passwd ).
- **Integration role:** Ensures full account database consistency while testing `useradd` failure behavior focused on group DB access.
- **Risks:** Legacy hash format and lock markers may behave differently across strict policy builds, potentially adding unrelated warnings.
- **Study notes:** The file is mostly inert for group-open failure, but necessary to keep the fixture realistic and internally coherent.

