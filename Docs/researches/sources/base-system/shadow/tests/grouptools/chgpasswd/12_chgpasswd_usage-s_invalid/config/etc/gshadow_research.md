# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/gshadow

Source group: `group-005688-6149d3812028`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/group`
- **Purpose:** Test fixture for group database input used by `chgpasswd` test case `12_chgpasswd_usage-s_invalid`.
- **Important symbols/configuration:** Standard `/etc/group` 4-field records (`name:passwd:GID:members`), mostly `x` in password field, broad Debian-like system group set plus `crontab` (GID 101) and `Debian-exim` (GID 102).
- **Dependencies:** Must stay aligned with `gshadow` by group name; indirectly aligned with `passwd` primary GIDs for account resolution.
- **Integration role:** Provides baseline group namespace and IDs so the test can run in a realistic account database environment while validating argument/usage behavior.
- **Risks:** No group with GID `1000` even though `passwd` contains user `foo` with primary GID `1000`; potential intentional inconsistency, but can confuse failures if tests begin validating account coherence.
- **Study notes:** Good fixture for “system-heavy” environment simulation; member lists are empty, so test focus is metadata/format, not membership mutation.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/gshadow`
- **Purpose:** Secure group metadata companion fixture for `/etc/group`.
- **Important symbols/configuration:** `/etc/gshadow` 4-field format (`name:passwd:admins:members`), mostly `*` (locked/disabled group password); `crontab` and `Debian-exim` use `x`, which differs from the dominant pattern.
- **Dependencies:** Should mirror group names in `/etc/group`; parsers in shadow-utils expect synchronized entries and valid field counts.
- **Integration role:** Ensures `chgpasswd` has shadow-group context present, even in a usage/error-path test.
- **Risks:** Mixed password markers (`*` vs `x`) can produce parser/semantic edge behavior depending on tool expectations; empty admin/member fields everywhere means no coverage for role-specific updates.
- **Study notes:** Useful to check how `chgpasswd` handles or ignores existing gshadow password-state markers during invalid-option handling.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/passwd`
- **Purpose:** Account database fixture providing user identities and primary GID mappings.
- **Important symbols/configuration:** Standard `/etc/passwd` 7-field entries; includes system users, `Debian-exim`, and test user `foo` (`UID/GID 1000`, shell `/bin/sh`).
- **Dependencies:** Primary GIDs should exist in `/etc/group`; password placeholders (`x`) imply real hashes should be in `/etc/shadow`.
- **Integration role:** Supplies full NSS-like context so group tool behavior can execute under realistic user/group mappings.
- **Risks:** `foo` references GID `1000` not present in `/etc/group`; if any code path validates account/group consistency, test outcomes may depend on validation strictness instead of the `-s` usage error path.
- **Study notes:** Presence of `/bin/false` for `Debian-exim` and mostly service shells suggests this is a static fixture snapshot rather than an active login model.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/shadow`
- **Purpose:** Password hash/aging fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** Standard `/etc/shadow` 9-field records (`login:hash:lastchg:min:max:warn:inactive:expire:reserved`); most accounts locked with `*`, `Debian-exim` locked with `!`, root has an MD5-style `$1$...` hash.
- **Dependencies:** Usernames should correspond to `/etc/passwd` users where shadow auth is expected.
- **Integration role:** Completes the account database set so tools run with expected shadow file presence and parsing context.
- **Risks:** No `foo` entry in `shadow` despite `foo` in `passwd`; likely irrelevant for group-password usage testing, but can trigger side effects in stricter account-checking paths.
- **Study notes:** Aging fields are uniform (`0:99999:7` patterns), indicating fixture prioritizes parser compatibility over nuanced password policy scenarios.

