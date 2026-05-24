# Research: sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/gshadow

Source group: `group-006734-110df5acff02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for a `shadow` `newusers` test scenario focused on MD5+PAM user creation behavior.
- **Important symbols/configuration:** Standard Debian-like system groups with fixed GIDs; notable service groups (`shadow`, `sudo`, `www-data`, `Debian-exim`), plus `users` (100) and `nogroup` (65534).
- **Dependencies:** Parsed together with `/etc/gshadow`; consumed by `newusers`/`group` handling in shadow-utils and libc/NSS account lookups.
- **Integration role:** Provides deterministic pre-state so test logic can verify whether `newusers` adds/updates user/group membership without unexpected GID drift.
- **Risks:** Any mismatch with `gshadow` names or GIDs can cause false negatives in account-management tests; distro-specific default groups may make fixture portability fragile.
- **Study notes:** Group list is intentionally broad enough to emulate a real base system, not a minimal synthetic set.

### [sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/gshadow)
- **Purpose:** Secure-group companion fixture to `/etc/group`.
- **Important symbols/configuration:** Most groups have `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`; admin/member fields are empty throughout.
- **Dependencies:** Must stay name-aligned with `/etc/group`; interpreted by shadow group-management utilities.
- **Integration role:** Ensures tests run against a realistic secure-group state while validating `newusers` behavior in PAM-mediated flows.
- **Risks:** Inconsistent handling of `*` vs `x` across tools/configs can surface parser or policy edge cases; missing entries for groups present in `/etc/group` would break consistency.
- **Study notes:** The mixed password-field markers likely exercise compatibility behavior rather than granting group-password access.

### [sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/passwd)
- **Purpose:** Baseline account database fixture prior to executing `newusers`.
- **Important symbols/configuration:** System accounts only; no test-created user present yet. `root` shell `/bin/bash`; service accounts mostly `/bin/sh`; `Debian-exim` shell `/bin/false`; `nobody` UID/GID 65534.
- **Dependencies:** UID/GID linkage to `/etc/group`; password placeholder `x` expects secret material in `/etc/shadow`.
- **Integration role:** Acts as authoritative pre-change user table so tests can assert exact additions and field formatting after `newusers`.
- **Risks:** UID/GID collisions with inserted test users can invalidate expectations; shell/home defaults influence whether account creation outcomes match fixture assumptions.
- **Study notes:** This is a conservative, distro-like seed file suitable for deterministic account-management regression tests.

### [sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/shadow)
- **Purpose:** Secret/password-aging fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** Most non-root accounts use `*` (locked), `Debian-exim` uses `!` (disabled), root has empty password field; aging tuple commonly `lastchg:0:99999:7`.
- **Dependencies:** Must align 1:1 with `/etc/passwd` usernames; used by PAM and shadow-utils (`newusers`, `chpasswd`, login stack).
- **Integration role:** Provides pre-PAM-auth state so the test can verify how MD5 password encryption is applied when creating a new user via `newusers`.
- **Risks:** Empty root password is acceptable in isolated fixtures but dangerous if reused outside test sandboxes; inconsistent aging/prefix semantics (`*` vs `!`) can alter lock-state interpretations.
- **Study notes:** The fixture emphasizes lock-state realism and aging defaults more than security hardening, which is appropriate for controlled regression tests.

