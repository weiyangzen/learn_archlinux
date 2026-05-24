# Research: sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/config/etc/login.defs

Source group: `group-004624-dd21c1a4bd3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `shadow` test scenario; supplies canonical group database state during `chage` interactive behavior testing.
- **Important symbols/config:** Standard system groups plus test-relevant entries like `foo:x:1000:` and service groups (`crontab`, `Debian-exim`). GID ranges align with Debian-like defaults.
- **Dependencies:** Must stay consistent with `/etc/gshadow` (same group names) and `/etc/passwd` primary GIDs. Here, users `myuser1..7` use GID `424242`, which is **not present** in this group file.
- **Integration role:** Read by libc/NSS and shadow utilities when resolving group metadata; helps isolate account-aging tests from group-management behavior.
- **Risks:** Missing `424242` group can trigger fallback/edge behavior in tools that resolve primary group names, potentially adding noise to tests not meant to cover group lookup.
- **Study notes:** Treat this as intentionally minimal/controlled; verify whether absent `424242` is deliberate for negative-path coverage.

## `sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for `/etc/group`.
- **Important symbols/config:** Mostly locked entries (`*`), with `crontab:x::` and `Debian-exim:x::` using `x` placeholder password fields; no explicit admins/members listed.
- **Dependencies:** One-to-one name alignment with `/etc/group` is maintained, including `foo`.
- **Integration role:** Ensures shadow-aware group operations can run with realistic dual-file setup even if test focus is `chage`.
- **Risks:** Any divergence from `/etc/group` would cause parsing or consistency failures unrelated to password-aging logic.
- **Study notes:** Presence of this file suggests test harness models full account DB layout, not just minimum `passwd/shadow`.

## `sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/config/etc/login.defs`
- **Purpose:** Policy baseline for shadow/login tools in the test environment.
- **Important symbols/config:**  
  - `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - `UID_MIN 1000`, `GID_MIN 100`  
  - `CHFN_RESTRICT rwh`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`  
  - PAM-obsoleted options documented/commented, indicating expected modern behavior.
- **Dependencies:** Used by shadow utilities (including `chage`) as defaults when account-specific fields are missing or modified.
- **Integration role:** Stabilizes default aging and account policy so test assertions target interactive date handling rather than distro-specific defaults.
- **Risks:** If harness/tool version interprets `login.defs` differently, expected aging calculations may drift.
- **Study notes:** For this test family, compare per-user shadow fields against these defaults to identify which outcomes come from explicit user data vs inherited policy.

## `sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/config/etc/passwd`
- **Purpose:** User identity fixture, including system users and seven dedicated test users.
- **Important symbols/config:**  
  - Test users: `myuser1..myuser7` with UIDs `424242..424248`, shared primary GID `424242`, shell `/bin/bash`.  
  - Service/system accounts mostly `/bin/sh`, with `Debian-exim` using `/bin/false`.
- **Dependencies:** Must match `/etc/shadow` usernames exactly; primary GID references `/etc/group` (but `424242` missing there).
- **Integration role:** Supplies account roster that `chage` can target interactively, enabling per-user aging edge-case coverage.
- **Risks:** Nonexistent primary group `424242` may affect ancillary tooling or warnings.
- **Study notes:** Homogeneous shells/home for `myuser*` reduce confounders; differences are expected to be driven from shadow aging fields.

## `sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/config/etc/shadow`
- **Purpose:** Core aging/password-state fixture for the interactive `chage` test case.
- **Important symbols/config:**  
  - Field format: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.  
  - `myuser1` baseline: `12991:0:99999:7:::` (default-like).  
  - `myuser2` custom min/max/warn: `12992:1:99996:5:::`.  
  - Edge variants for absolute date/inactivity handling:  
    - `myuser3 ... ::0:` (`expire=0`)  
    - `myuser4 ... ::1:` (`expire=1`)  
    - `myuser5 ... :0::` (`inactive=0`)  
    - `myuser6/7 ... :1::` (`inactive=1`)
- **Dependencies:** Interacts with `login.defs` defaults and `passwd` identities; parsed directly by `chage`.
- **Integration role:** Provides targeted boundary values likely intended to exercise interactive date input semantics around `0` vs `1` and empty fields.
- **Risks:** `0` can be sentinel-like/epoch-like depending on utility path; behavior may vary across shadow versions if parsing rules changed.
- **Study notes:** For `26_chage_interactive_date_0`, prioritize observing how interactive input maps to `inactive` and `expire` fields, especially transitions among empty, `0`, and `1`.

