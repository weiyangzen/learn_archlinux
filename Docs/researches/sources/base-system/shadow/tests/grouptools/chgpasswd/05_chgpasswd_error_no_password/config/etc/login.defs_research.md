# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/config/etc/login.defs

Source group: `group-005669-b57027e62e4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/config/etc/group)
- **Purpose:** Group database fixture for the `chgpasswd` negative test (`error_no_password`), providing a realistic baseline of system groups.
- **Important symbols/configuration:** `name:x:GID:members` format; all member lists empty; includes key IDs like `root` (`0`), `users` (`100`), `nogroup` (`65534`), `crontab` (`101`), `Debian-exim` (`102`).
- **Dependencies:** Must stay coherent with `passwd`/`shadow` user and GID mappings (notably `Debian-exim` and service accounts).
- **Integration role:** Used by test harness when `chgpasswd` runs against isolated `/etc` fixtures.
- **Risks:** Any GID/name mismatch across fixture files can cause unrelated failures, masking the intended “missing password” error path.
- **Study notes:** This file mainly supports environment realism; it is not the direct trigger for the no-password parse error.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/config/etc/gshadow)
- **Purpose:** Secure group database fixture paired with `group`.
- **Important symbols/configuration:** `group:passwd:admins:members` format; mostly `*` (locked/no usable group password), with `crontab:x::` and `Debian-exim:x::` as notable variants.
- **Dependencies:** Group names must match `group` entries one-to-one.
- **Integration role:** Ensures grouptools run with both public and secure group metadata present.
- **Risks:** Divergence from `group` can trigger consistency errors unrelated to the target `chgpasswd` input-validation behavior.
- **Study notes:** Presence of mixed password markers (`*` vs `x`) may intentionally mirror real distributions and broaden parser coverage.

### [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/config/etc/login.defs)
- **Purpose:** Global shadow-utils defaults for authentication/account tooling in the fixture environment.
- **Important symbols/configuration:** `ENCRYPT_METHOD DES`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, UID/GID ranges, logging and PATH defaults.
- **Dependencies:** Read by shadow utilities (including password/group tools) for default behavior.
- **Integration role:** Provides deterministic policy baseline so test outcomes are stable across hosts.
- **Risks:** Changing crypto/policy defaults can alter output or warnings and unintentionally affect expected stderr/exit behavior.
- **Study notes:** For a “no password provided” case, parsing should fail before hashing policy matters, but this file still guards against environment drift.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/config/etc/passwd)
- **Purpose:** User account fixture with canonical system/service users.
- **Important symbols/configuration:** Standard `user:x:UID:GID:gecos:home:shell`; includes `root`, service users, `nobody`, `Debian-exim`.
- **Dependencies:** UID/GID values should align with `group`; usernames should align with `shadow`.
- **Integration role:** Required identity database backing for tools under test.
- **Risks:** Missing or inconsistent users can cause lookup failures unrelated to the intended malformed `chgpasswd` input.
- **Study notes:** Mostly static scaffold; emphasis is consistency with `shadow` and `group`.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/config/etc/shadow)
- **Purpose:** Secure password-aging fixture for users in `passwd`.
- **Important symbols/configuration:** `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an actual hash (`$1$...`), most others `*` (locked), `Debian-exim:!` (disabled).
- **Dependencies:** Username parity with `passwd`; policy defaults influenced by `login.defs`.
- **Integration role:** Enables `chgpasswd`/related tools to operate in a realistic shadow-backed setup.
- **Risks:** Hash marker changes (`*`, `!`, real hash) can change account-state semantics and side effects in tests.
- **Study notes:** This file is context for account state; the target test likely validates that missing password input is rejected before state mutation.

