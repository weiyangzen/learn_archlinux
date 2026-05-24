# Research: sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/login.defs

Source group: `group-007686-070bda11b50b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for the `chpasswd` multi-user test environment.
- **Important symbols/config:** Canonical system groups with fixed GIDs (`root:0`, `shadow:42`, `users:100`, `nogroup:65534`, etc.); member lists are empty.
- **Dependencies:** Must stay consistent with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/passwd ) primary GIDs and [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/gshadow ) entries.
- **Integration role:** Provides group database context while password updates are applied; validates account metadata remains coherent during `chpasswd` runs.
- **Risks:** Missing/misaligned group entries can cause account lookup failures or unrelated test breakage that looks like a password-update issue.
- **Study notes:** Check 1:1 name/GID alignment against `passwd` and existence parity with `gshadow`.

## `sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for group security metadata.
- **Important symbols/config:** Most groups use `*` in password field (not usable for group-password auth); `crontab` and `Debian-exim` use `x`; admin/member fields are empty.
- **Dependencies:** Mirrors names in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/group ).
- **Integration role:** Keeps NSS/group-shadow state complete so utilities under test run in a realistic account database.
- **Risks:** Any mismatch with `group` may trigger parser/consistency failures unrelated to `chpasswd` logic.
- **Study notes:** Verify every `group` name appears exactly once here; note that this file is mostly inert for `chpasswd` but still required for a clean fixture.

## `sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/login.defs`
- **Purpose:** Global shadow-suite policy fixture controlling password/account behavior during tests.
- **Important symbols/config:** `ENCRYPT_METHOD DES`; aging defaults (`PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`); UID/GID ranges; logging and login defaults.
- **Dependencies:** Read by shadow tools (`chpasswd` and related utilities), with some settings superseded by PAM per comments.
- **Integration role:** Defines deterministic defaults for hash generation/aging when `chpasswd` updates multiple users.
- **Risks:** Crypto-method expectations can drift (e.g., DES vs modern hashes), causing test fragility across build/runtime environments.
- **Study notes:** For password-hash assertions, correlate expected hash prefix/rounds with this file plus CLI flags and PAM behavior.

## `sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/passwd`
- **Purpose:** Base account database fixture containing system users for the test sandbox.
- **Important symbols/config:** Standard 7-field passwd entries; mostly service/system accounts; shells often `/bin/sh` or disabled (`/bin/false` for `Debian-exim`).
- **Dependencies:** Primary group IDs must exist in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/group ); password pointers (`x`) rely on [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/shadow ).
- **Integration role:** Defines which usernames `chpasswd` can target; `chpasswd` updates credentials in `shadow`, not structural identity fields here.
- **Risks:** If test inputs reference users absent from this file, failures may appear as auth/update errors.
- **Study notes:** Validate target usernames for “multiple users” are present here before interpreting `chpasswd` results.

## `sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/shadow`
- **Purpose:** Credential/aging fixture that `chpasswd` is expected to mutate for multiple accounts.
- **Important symbols/config:** Root has a real hash (`$1$...`, MD5-crypt style); most others are locked with `*`; `Debian-exim` uses `!`; aging fields align with `login.defs` defaults.
- **Dependencies:** Username set must match [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/config/etc/passwd ); hashing behavior tied to `login.defs` and runtime crypt backend.
- **Integration role:** Primary verification artifact for the test: after `chpasswd`, changed users should have updated hash/aging fields.
- **Risks:** Hash algorithm differences across environments can change exact outputs; locked-password semantics (`*` vs `!`) can affect expected transitions.
- **Study notes:** Focus assertions on intended field changes (target users only, hash validity/prefix policy, aging updates) rather than unrelated account lines.

