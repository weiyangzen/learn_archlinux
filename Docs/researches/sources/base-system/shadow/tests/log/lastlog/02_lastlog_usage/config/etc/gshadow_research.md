# Research: sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/config/etc/gshadow

Source group: `group-006524-748b32accb4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for the `lastlog` test environment; defines canonical system group namespace and GIDs.
- **Important symbols/config**:
  - Format: `name:x:GID:members`.
  - Broad set of Debian-like system groups (`root`, `daemon`, `shadow`, `utmp`, `nogroup`, etc.).
  - Notable test-relevant groups: `users:100`, `nogroup:65534`, `Debian-exim:102`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs.
  - Should remain consistent with `/etc/gshadow` entries.
- **Integration role**:
  - Enables account/group resolution during test runs in isolated config root.
  - Supports realistic NSS-like behavior for tools reading identity metadata.
- **Risks**:
  - Missing/changed GID mappings can break user-group linkage assumptions.
  - Divergence from `gshadow` may introduce auth/group-admin edge cases.
- **Study notes**:
  - Mostly service/system groups; no supplemental members listed.
  - Designed for deterministic, minimal-noise identity resolution.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/config/etc/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata in the same test root.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (locked/no direct group password use).
  - `crontab` and `Debian-exim` use `x` in password field (placeholder style).
- **Dependencies**:
  - One-to-one name correspondence expected with `/etc/group`.
- **Integration role**:
  - Completes group database expected by shadow-suite tools even if `lastlog` itself focuses on login records.
- **Risks**:
  - Inconsistent group lists with `/etc/group` could trigger parser or permission-path differences in broader test harness.
- **Study notes**:
  - Empty admin/member lists keep fixture simple and deterministic.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture defining test users for `lastlog` usage scenarios.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Includes root and standard daemon/service accounts.
  - UID/GID anchors: `root(0)`, service IDs, `nobody(65534)`, `Debian-exim(102)`.
  - Shell variance: `/bin/bash` (root), mostly `/bin/sh`, `/bin/false` for `Debian-exim`.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password placeholders (`x`) depend on `/etc/shadow`.
- **Integration role**:
  - Provides user set that `lastlog` can iterate or query by account/UID in tests.
- **Risks**:
  - UID or username drift can invalidate expected output/order in tests.
  - Shell/home edge values (e.g., `/nonexistent`) may matter if auxiliary tools validate account properties.
- **Study notes**:
  - No regular interactive non-root user is present; fixture emphasizes system-account coverage.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture backing passwd entries with password-aging/auth state.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), others mostly `*` (locked), `Debian-exim:!` (disabled).
  - Aging defaults commonly `0:99999:7`.
- **Dependencies**:
  - Usernames must match `/etc/passwd`.
- **Integration role**:
  - Ensures full shadow stack realism for test harness; prevents lookup failures when shadow-aware paths are exercised.
- **Risks**:
  - Legacy hash scheme in fixture could be misleading if reused outside isolated tests.
  - Any passwd/shadow mismatch can cause account resolution/auth-state inconsistencies.
- **Study notes**:
  - Fixture appears intentionally synthetic: stable dates/aging values prioritize repeatability over modern policy realism.

