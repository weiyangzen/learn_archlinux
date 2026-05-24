# Research: sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/config/etc/login.defs

Source group: `group-004603-a6e84ea73a74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/config/etc/group`
- **Purpose:** Test fixture for `/etc/group`, giving a realistic baseline of system groups plus test group `foo` (GID 1000).
- **Important symbols/config:** Standard Debian-like group list; `foo:x:1000:` aligns with test user in `passwd`.
- **Dependencies:** Must stay consistent with `/etc/passwd` (primary GIDs) and `/etc/gshadow` (same group names).
- **Integration role:** Supports account/group resolution so `chage` test behavior is isolated to shadow-entry handling, not group lookup failures.
- **Risks:** Name/GID drift vs `passwd`/`gshadow` can introduce unrelated failures.
- **Study notes:** Preserve one-to-one group presence with `gshadow`; keep `foo` mapping stable.

### FILE: `sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `group` for the fixture environment.
- **Important symbols/config:** Mostly locked group passwords (`*`); includes `foo:*::`; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Should mirror `/etc/group` group names exactly.
- **Integration role:** Ensures group-shadow consistency checks pass so test focus remains on `chage` and user shadow entries.
- **Risks:** Missing or extra group entries can trigger grp/shadow consistency errors and mask intended test outcome.
- **Study notes:** Keep membership/admin fields empty unless a test explicitly needs group admins/members.

### FILE: `sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/config/etc/login.defs`
- **Purpose:** Global shadow/login defaults used by tools in the fixture environment.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, UID/GID ranges, `USERGROUPS_ENAB yes`, path and tty defaults.
- **Dependencies:** Parsed by shadow utilities; interacts conceptually with per-user aging fields in `/etc/shadow`.
- **Integration role:** Provides deterministic policy defaults so `chage` behavior is reproducible.
- **Risks:** Changing PASS_* values can alter expected warning/aging behavior and break assertions tied to `-W`.
- **Study notes:** Most PAM-obsoleted settings are comments; active keys here are primarily aging and account-creation defaults.

### FILE: `sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/config/etc/passwd`
- **Purpose:** Primary account database fixture used for user lookup by `chage`.
- **Important symbols/config:** Test user `foo:abc:1000:1000::/nonexistent:/bin/sh`; includes system user `bin` (`UID 2`, `GID 2`).
- **Dependencies:** Cross-referenced with `/etc/group` (GIDs) and `/etc/shadow` (shadow password/aging records).
- **Integration role:** Establishes users that exist at passwd layer; key for testing behavior when a passwd user has no shadow entry.
- **Risks:** If account set changes, the “no shadow entry” condition may disappear or target a different user.
- **Study notes:** `foo` has a passwd password field while also present in shadow; this mismatch is intentional fixture realism and can affect precedence assumptions.

### FILE: `sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/config/etc/shadow`
- **Purpose:** Shadow password/aging fixture for `chage` operations.
- **Important symbols/config:** Aging fields mostly `*:12977:0:99999:7:::`; root has hash; `Debian-exim`/`foo` locked with `!`.
- **Dependencies:** Must correspond to `/etc/passwd` usernames for normal operation.
- **Integration role:** Core file for `chage -W`; **notably missing `bin` entry** while `bin` exists in `passwd`, matching the `no_shadow_entry` scenario.
- **Risks:** Adding `bin` to shadow would invalidate this test case; changing aging columns may alter expected output/error text.
- **Study notes:** This fixture likely verifies that `chage` handles “user exists but no shadow record” correctly; preserve that asymmetry explicitly.

