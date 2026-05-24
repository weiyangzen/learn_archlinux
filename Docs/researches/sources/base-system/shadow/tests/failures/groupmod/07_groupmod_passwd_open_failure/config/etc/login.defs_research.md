# Research: sources/base-system/shadow/tests/failures/groupmod/07_groupmod_passwd_open_failure/config/etc/login.defs

Source group: `group-005313-1d47ca3a3651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `groupmod` failure test `07_groupmod_passwd_open_failure`; defines group namespace and GID map.
- **Important symbols/config:**
  - Format is `group:passwd_field:gid:members`.
  - `foo:x:1000:` is the key non-system entry.
  - Mostly Debian-like system groups (`root`, `daemon`, `sudo`, `nogroup`, etc.).
- **Dependencies:** Must stay name/GID-aligned with `gshadow`; GIDs are consumed by `passwd` primary-group references.
- **Integration role:** Provides the group database `groupmod` edits/reads while test infrastructure simulates passwd-open failure elsewhere.
- **Risks:** If `group`/`gshadow` drift, test may fail for sync reasons instead of intended passwd-open path.
- **Study notes:** Numeric GID linkage matters more than names for account-group binding.

## `config/etc/gshadow`
- **Purpose:** Shadowed group-security companion for `/etc/group` in the same test fixture.
- **Important symbols/config:**
  - Format `group:encrypted_passwd:admins:members`.
  - Most entries use `*` (locked group password); `crontab` and `Debian-exim` use `x`.
  - Includes `foo:*::` matching group entry.
- **Dependencies:** One-to-one group-name correspondence with `/etc/group` is required by shadow tools.
- **Integration role:** Lets `groupmod` exercise normal dual-file group update logic while failure condition targets passwd handling.
- **Risks:** Password-field inconsistency (`*` vs `x`) can alter behavior in some tooling if interpreted strictly.
- **Study notes:** For this fixture, admin/member lists are intentionally empty to keep focus on structural behavior.

## `config/etc/login.defs`
- **Purpose:** Global shadow/login defaults loaded by account-management utilities during operations like `groupmod`.
- **Important symbols/config:**
  - `GID_MIN 100`, `GID_MAX 60000`; `UID_MIN 1000`, `UID_MAX 60000`.
  - Logging/auth defaults (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`, `LOGIN_RETRIES`, `LOGIN_TIMEOUT`).
  - Password-aging defaults (`PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`).
- **Dependencies:** Parsed by shadow utilities; interacts with PAM expectations (many options marked obsolete-by-PAM).
- **Integration role:** Supplies deterministic policy context so test outcomes are not host-default dependent.
- **Risks:** Deprecated/ignored keys can mislead debugging if assumed active.
- **Study notes:** In this scenario, file is mostly environmental context, not the direct failure trigger.

## `config/etc/passwd`
- **Purpose:** User account database fixture used alongside group files during `groupmod` behavior checks.
- **Important symbols/config:**
  - Format `user:x:uid:gid:gecos:home:shell`.
  - `baz:x:1000:1000:...` ties primary GID 1000 to group entry `foo` (same GID, different name).
  - Contains standard system/service users plus `Debian-exim`.
- **Dependencies:** UID/user-name set should align with `/etc/shadow`; primary GIDs must exist in `/etc/group`.
- **Integration role:** File `groupmod` may need to read to check impacts on users’ primary groups; this test targets passwd-open failure path.
- **Risks:** Name mismatch (`baz` user vs `foo` group name for GID 1000) can confuse human readers but is valid by numeric binding.
- **Study notes:** Good fixture detail for testing whether code uses GID semantics vs textual assumptions.

## `config/etc/shadow`
- **Purpose:** Shadow password/aging companion to `/etc/passwd` for the same account set.
- **Important symbols/config:**
  - Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has MD5-style hash (`$1$...`); most system users are locked with `*`; `Debian-exim`/`baz` with `!`.
- **Dependencies:** Usernames must mirror `/etc/passwd` entries exactly.
- **Integration role:** Completes realistic account state while `groupmod`-focused test runs with full NSS-like local files present.
- **Risks:** Mixed lock markers (`*` vs `!`) may represent different lock semantics across tools.
- **Study notes:** Presence of full shadow data reduces accidental fallback behavior in tests that probe account metadata paths.

