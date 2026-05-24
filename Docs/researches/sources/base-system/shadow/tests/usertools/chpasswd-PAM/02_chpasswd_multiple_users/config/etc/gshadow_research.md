# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/gshadow

Source group: `group-007563-66e8ca6cc73b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/group)
- **Purpose:** Baseline group database for the `chpasswd` PAM test fixture, defining system groups and fixed GIDs.
- **Important symbols/config:** Standard `name:x:GID:members` format; `x` indicates group secrets are delegated to `gshadow`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides group lookup context while `chpasswd` updates account credentials; supports NSS/PAM account resolution during test execution.
- **Risks:** Any group name/GID drift versus `passwd`/`gshadow` can cause lookup or auth-path failures that look like `chpasswd` regressions.
- **Study notes:** Mostly Debian-style system groups plus `crontab` (101) and `Debian-exim` (102), suggesting a distro-like minimal fixture.

## [etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/gshadow)
- **Purpose:** Secure companion to `group`, holding group-admin/password fields for the same group set.
- **Important symbols/config:** `name:*::` for most groups (no usable group password); `crontab` and `Debian-exim` use `x` in password field.
- **Dependencies:** Must mirror group names from `group`; consumed by shadow/group-management tooling.
- **Integration role:** Ensures complete shadow-group state so PAM/shadow utilities run in a realistic environment.
- **Risks:** Name mismatches or malformed entries can break group parsing and indirectly fail account-management tests.
- **Study notes:** Empty admin/member lists across the board keep fixture deterministic and avoid side effects from supplemental memberships.

## [etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/passwd)
- **Purpose:** Baseline account database for system users in the test environment.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`; `x` means password hashes live in `shadow`.
- **Dependencies:** Primary GIDs must exist in `group`; usernames must align with `shadow`.
- **Integration role:** Supplies identity metadata (`UID/GID`, shell, home) while `chpasswd` modifies authentication data.
- **Risks:** UID/GID or username inconsistencies with `shadow`/`group` can produce misleading PAM/auth failures.
- **Study notes:** No obvious regular interactive users besides `root`; mostly service/system accounts (`daemon`, `www-data`, `Debian-exim`, etc.), which fits a controlled test fixture.

## [etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/shadow)
- **Purpose:** Password/aging backend for accounts in `passwd`, central to validating `chpasswd` behavior.
- **Important symbols/config:**  
  - `root` has an MD5-crypt hash (`$1$...`).  
  - Most service users have `*` (login disabled).  
  - `Debian-exim` has `!` (locked).  
  - Aging fields follow `lastchg:min:max:warn` pattern (commonly `12977:0:99999:7`).
- **Dependencies:** One-to-one username mapping with `passwd`; interpreted by PAM (`pam_unix`) and shadow utilities.
- **Integration role:** This is the file `chpasswd` is expected to update for multiple users under PAM-mediated policy.
- **Risks:** Weak/legacy hash format in fixture (`$1$`) is acceptable for tests but not modern security posture; malformed aging fields can alter test outcomes unrelated to password-update logic.
- **Study notes:** Locked service accounts reduce noise; root’s pre-set hash likely acts as a control value for update/verification behavior.

