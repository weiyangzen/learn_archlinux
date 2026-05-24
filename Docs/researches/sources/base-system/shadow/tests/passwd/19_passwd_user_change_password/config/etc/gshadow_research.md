# Research: sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/gshadow

Source group: `group-006892-4ce176c22f95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/group)
- **Purpose:** Test fixture for group database during `passwd` behavior testing; provides a realistic Debian-like baseline plus test user group.
- **Important symbols/configuration:** Colon format `name:passwd_placeholder:gid:members`; most entries use `x` placeholder; `foo:x:1000:` defines the primary group for user `foo`.
- **Dependencies:** Must align with [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/passwd) GIDs and [gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/gshadow) group names.
- **Integration role:** Ensures account/group resolution works while `passwd` updates credentials, and avoids unrelated failures from missing group entries.
- **Risks:** Any name/GID mismatch with `passwd` or missing peer entry in `gshadow` can cause validation/tooling failures (`grpck`-style checks) that mask password-change logic.
- **Study notes:** Presence of many system groups indicates fixture realism; no supplementary members are listed, keeping test scope focused.

### [sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/gshadow)
- **Purpose:** Shadowed group security file paired with `/etc/group`, used to keep group-password/admin/member metadata consistent in tests.
- **Important symbols/configuration:** Format `group:passwd:admins:members`; mostly `*` (locked/disabled group password), with `x` used in a few entries (`crontab`, `Debian-exim`); `foo:*::`.
- **Dependencies:** One-to-one group-name parity with [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/group).
- **Integration role:** Supports integrity expectations of shadow tools so passwd-focused tests run in a coherent account database environment.
- **Risks:** If `group`/`gshadow` drift, account management utilities may error before reaching the target assertion; unusual placeholder variants (`*` vs `x`) may behave differently across strict validators.
- **Study notes:** No group admins/members configured, which reduces side effects from group authorization paths.

### [sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/passwd)
- **Purpose:** Primary account identity map for the test, including target user `foo`.
- **Important symbols/configuration:** Format `user:pw_placeholder:uid:gid:gecos:home:shell`; all accounts use `x` placeholder; `foo:x:1000:1000:::/bin/bash` has empty GECOS and empty home.
- **Dependencies:** UID/GID references must exist in [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/group); password material is externalized to [shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/shadow).
- **Integration role:** Provides identity and login-shell context while `passwd` mutates only secret data in `shadow`.
- **Risks:** Empty home field for `foo` can be problematic for some login/session flows, though likely irrelevant to direct `passwd` change tests.
- **Study notes:** Fixture keeps many standard system users to resemble production `/etc/passwd` shape and reduce parser edge-case noise.

### [sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/shadow)
- **Purpose:** Stores credential hashes and password-aging policy; this is the file `passwd` should modify in the scenario.
- **Important symbols/configuration:** Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` and `foo` have `$1$...` hashes (MD5-crypt style), most service users are `*` (no password login), `Debian-exim:!` (locked); aging fields mostly `0:99999:7`.
- **Dependencies:** Usernames must match [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/passwd) exactly.
- **Integration role:** Core artifact for `19_passwd_user_change_password`; expected mutation target when user `foo` changes password.
- **Risks:** Static password hashes in repo are sensitive test secrets; MD5-crypt is obsolete/weak by modern standards (acceptable for legacy fixture realism, risky if reused elsewhere).
- **Study notes:** `lastchg` values are fixed historical day counts, useful for deterministic assertions but not suitable for tests that expect “current date” semantics.

