# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/config/etc/login.defs

Source group: `group-005663-a7e29f138163`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/config/etc/group`
- **Purpose:** Seed `/etc/group` fixture for a `chgpasswd` grouptools test case.
- **Important symbols/configuration:** Standard `name:x:GID:members` entries; mostly empty member lists. Includes system groups (`root`, `daemon`, `shadow`, `nogroup`) plus Debian-specific groups (`crontab`, `Debian-exim`).
- **Dependencies:** Consumed with `passwd`, `shadow`, `gshadow`, and `login.defs` fixtures by shadow test harness and group-management binaries.
- **Integration role:** Authoritative group-name↔GID map used when `chgpasswd` updates group credentials/membership metadata.
- **Risks:** Empty member columns reduce coverage of member-list mutation paths; any mismatch with `passwd` GIDs can cause test behavior drift.
- **Study notes:** Verify `passwd` primary GIDs map here (they do for listed users). Presence of `x` implies shadowed group passwords expected via `gshadow`.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/config/etc/gshadow`
- **Purpose:** Group-shadow fixture (`group:passwd:admins:members`) paired with `group`.
- **Important symbols/configuration:** Most entries use `*` (locked/no direct group password). `crontab` and `Debian-exim` use `x`, which is atypical vs the rest and intentionally notable for test data variance.
- **Dependencies:** Parsed by shadow/gshadow-aware group tools (`chgpasswd`, `gpasswd`, library helpers).
- **Integration role:** Supplies privileged/secret group-password state separate from `/etc/group`.
- **Risks:** Directory name suggests a “no gshadow file” scenario; this file may be removed at runtime by the test harness. If not removed correctly, the test may not exercise the intended fallback path.
- **Study notes:** Track harness steps to confirm whether this fixture is copied then deleted/withheld for the actual test execution path.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/config/etc/login.defs`
- **Purpose:** Global shadow/login policy fixture influencing tool defaults and parsing behavior.
- **Important symbols/configuration:**  
  - `ENCRYPT_METHOD DES` (legacy hash method setting).  
  - `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`.  
  - Password aging defaults (`PASS_MAX_DAYS 99999`, etc.).  
  - Logging and login behavior toggles (`SYSLOG_SU_ENAB`, `FAILLOG_ENAB`, etc.).
- **Dependencies:** Read by multiple shadow utilities; effective behavior may be partially overridden by PAM (explicitly documented in-file).
- **Integration role:** Stabilizes environment-level defaults so test runs are deterministic.
- **Risks:** Legacy/obsolete settings could differ from modern distro runtime expectations; test may validate parser compatibility more than real-world security defaults.
- **Study notes:** For `chgpasswd`-focused analysis, prioritize options affecting hash/aging and group/user ID bounds; ignore PAM-obsoleted knobs unless test asserts warning behavior.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/config/etc/passwd`
- **Purpose:** User-account fixture defining UID/GID/home/shell records.
- **Important symbols/configuration:** Mostly system users with locked/non-login shells; includes `Debian-exim` with `/bin/false`, `nobody` with `65534`.
- **Dependencies:** Must align with `group` for primary GIDs and with `shadow` for password/aging state.
- **Integration role:** Provides identity context needed when group tools validate account/group relationships.
- **Risks:** Sparse non-system users means weaker coverage of normal interactive-user scenarios.
- **Study notes:** Cross-check primary GIDs against `/etc/group` to ensure fixture consistency before interpreting test failures.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/config/etc/shadow`
- **Purpose:** Password-shadow fixture for users (`login:hash:lastchg:min:max:warn:...`).
- **Important symbols/configuration:**  
  - `root` has an MD5-crypt hash (`$1$...`).  
  - Most system accounts use `*` (locked).  
  - `Debian-exim` uses `!` (explicitly disabled login).
- **Dependencies:** Coupled to `passwd` usernames; interpreted by shadow utilities and PAM stack behavior in tests.
- **Integration role:** Supplies secure credential state while `passwd` keeps only `x` placeholders.
- **Risks:** Contains real-looking hash material; accidental reuse outside tests would be unsafe. Old hash format may affect portability expectations.
- **Study notes:** Distinguish `*` vs `!` semantics during failure triage; both disable password auth but can be treated differently by tools/policies.

