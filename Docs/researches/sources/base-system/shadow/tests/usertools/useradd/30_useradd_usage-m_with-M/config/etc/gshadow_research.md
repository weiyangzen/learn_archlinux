# Research: sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config/etc/gshadow

Source group: `group-007814-6194cf077f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` test case (`-m` with `-M` usage scenario).
- **Important symbols/configuration:** Standard group format `name:passwd:GID:members`; mostly system groups with fixed low GIDs plus `users` (100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102).
- **Dependencies:** Must stay consistent with `/etc/gshadow` by group name; GIDs should align with primary GIDs used in `/etc/passwd`.
- **Integration role:** Provides deterministic group namespace so test assertions can focus on `useradd` option behavior instead of environment drift.
- **Risks:** Distro-specific group set (Debian-flavored names) may hide portability issues; changing GIDs/names can break expected test outputs.
- **Study notes:** No explicit member lists are pre-populated, so membership-related side effects should be easy to detect after test actions.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config/etc/gshadow`
- **Purpose:** Secure group metadata companion fixture for `/etc/group`.
- **Important symbols/configuration:** Format `group:password:admins:members`; most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** One-to-one name alignment with `/etc/group`; tooling like `grpck`/`gpasswd` expects consistency across both files.
- **Integration role:** Ensures `useradd` tests run with both public and shadow group databases present, matching realistic shadow-utils behavior.
- **Risks:** `x` in gshadow password field is atypical and may be fixture-specific; if tools validate strictly, this can affect behavior.
- **Study notes:** Admin/member columns are empty for all groups, simplifying detection of any unintended modifications by test operations.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config/etc/passwd`
- **Purpose:** Baseline account database fixture for the test sandbox.
- **Important symbols/configuration:** Standard `name:x:UID:GID:gecos:home:shell`; includes system accounts and one regular user `foo:x:1000:1000::/nonexistent:/bin/sh`.
- **Dependencies:** Primary GIDs should exist in `/etc/group`; password placeholder `x` implies credentials should be in `/etc/shadow`.
- **Integration role:** Defines pre-test UID/GID allocation state and existing usernames for collision/allocation behavior in `useradd`.
- **Risks:** `foo` uses `/nonexistent` home and has no corresponding shadow entry in provided fixture, which is intentionally non-production-like and could fail strict integrity checks.
- **Study notes:** Presence of a preexisting UID 1000 account is likely relevant to test expectations around new user creation defaults.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config/etc/shadow`
- **Purpose:** Baseline secure password/aging fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** Format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5 hash (`$1$...`), many service accounts are locked with `*`, `Debian-exim` locked with `!`.
- **Dependencies:** Should map to `/etc/passwd` account names; aging fields drive policy behavior during account operations.
- **Integration role:** Provides realistic shadow state so `useradd` side effects on account security metadata can be validated.
- **Risks:** Missing `foo` shadow entry creates an intentional inconsistency; acceptable for focused tests but risky if reused as a generic system fixture. Legacy MD5 root hash is weak (test-only acceptable).
- **Study notes:** Compare post-test shadow changes carefully, since lock markers (`*` vs `!`) and entry creation are often assertion targets in shadow-utils tests.

