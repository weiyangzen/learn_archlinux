# Research: sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/login.defs

Source group: `group-007695-f184daf70501`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `chpasswd` negative test (`error_no_password`), providing canonical system groups and GID mapping.
- **Important symbols/config:** Standard Debian-like groups (`root`, `sudo`, `users`, `nogroup`, `crontab`, `Debian-exim`) with fixed numeric GIDs; no explicit group members listed.
- **Dependencies:** Must stay consistent with [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/passwd) primary GIDs and with [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/gshadow) group-name set.
- **Integration role:** Gives the test environment realistic NSS-local group resolution so `chpasswd` runs in a normal account database context.
- **Risks:** Any accidental GID/name drift versus `passwd` can cause unrelated failures; adding/removing groups may change expected diagnostics in tests that inspect full account state.
- **Study notes:** `nogroup:x:65534:` aligns with `nobody` user in `passwd` (gid 65534), which is a useful integrity check for fixture coherence.

### `sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`, enabling tools that expect both files to exist and be parseable.
- **Important symbols/config:** Most groups use `*` (effectively no usable group password); `crontab` and `Debian-exim` use `x`; admin/member lists are empty.
- **Dependencies:** Name/order should mirror [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/group) entries; parsed by shadow suite utilities when touching group metadata.
- **Integration role:** Prevents fixture incompleteness from polluting a password-change error-path test with unrelated group-shadow parse errors.
- **Risks:** Divergence from `group` (missing/extra entries) can trigger consistency-check behavior and mask the intended `chpasswd` error case.
- **Study notes:** The file appears intentionally minimal: no administrators/members, keeping test focus on user password input handling.

### `sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/login.defs`
- **Purpose:** Test-local login/shadow policy file used by utilities for defaults and behavior toggles during account/password operations.
- **Important symbols/config:**  
  - `ENCRYPT_METHOD DES`  
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - UID/GID ranges: `UID_MIN 1000`, `GID_MIN 100`  
  - Paths: `ENV_SUPATH`, `ENV_PATH`; mail spool via `MAIL_DIR /var/mail`.
- **Dependencies:** Consumed by shadow tools (including `chpasswd` paths that consult defaults), and conceptually tied to `/etc/shadow` aging fields.
- **Integration role:** Supplies deterministic policy context so the negative test isolates “missing password input” rather than host-specific defaults.
- **Risks:** Legacy/weak crypto setting (`DES`) can be surprising if hashing path is exercised; modern PAM-obsoleted knobs are present but comments indicate many are ignored.
- **Study notes:** This is a broad Debian-style template, not a minimal file; for this specific test, only a subset is likely relevant, but full realism improves cross-tool compatibility.

### `sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/passwd`
- **Purpose:** Baseline account database for the test sandbox, defining system users and UID/GID/home/shell metadata.
- **Important symbols/config:** System-only users plus `root`; no regular UID>=1000 user; `Debian-exim` uses `/bin/false`; password field is `x` (shadowed).
- **Dependencies:** Must align with [`shadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/shadow) for same user set and with [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/group) for primary GIDs.
- **Integration role:** Provides valid target principals so `chpasswd` can parse username entries while the test injects malformed password input.
- **Risks:** If test data references a user absent here, failures become “unknown user” instead of “no password provided,” changing the assertion target.
- **Study notes:** Presence of many service accounts increases realism but also increases maintenance burden for cross-file consistency.

### `sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/shadow`
- **Purpose:** Password/aging backend paired with `passwd`, giving `chpasswd` real shadow entries to update or validate against.
- **Important symbols/config:**  
  - `root` has an MD5-style hash (`$1$...`).  
  - Most service accounts use `*` (non-login/locked).  
  - `Debian-exim` uses `!` (explicitly locked).  
  - Aging fields mostly `12977/12991:0:99999:7`.
- **Dependencies:** Strict one-to-one name mapping with [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/passwd); influenced by policy defaults in [`login.defs`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/config/etc/login.defs).
- **Integration role:** Enables the test to exercise `chpasswd` error handling in the same code paths that would normally touch shadow records.
- **Risks:** Hash-format/policy mismatches (e.g., MD5 root hash vs `ENCRYPT_METHOD DES`) can confuse expectations if tests expand beyond pure input-validation paths.
- **Study notes:** For `error_no_password`, the key value is structural validity of entries; actual hash strength is likely incidental unless assertions include rewrite behavior.

