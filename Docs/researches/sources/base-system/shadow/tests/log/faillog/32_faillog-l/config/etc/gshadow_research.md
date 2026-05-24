# Research: sources/base-system/shadow/tests/log/faillog/32_faillog-l/config/etc/gshadow

Source group: `group-006418-259327c090b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/32_faillog-l/config/etc/group`

- **Purpose**: Test fixture for `/etc/group` during `faillog -l` logging tests; provides a realistic mix of system and regular groups.
- **Important symbols/configuration**:
  - Standard format: `name:x:GID:members`.
  - Includes core system groups (`root`, `daemon`, `adm`, `shadow`, `nogroup`) and custom user group `foo:x:1000:`.
  - Membership examples used for edge coverage: `adm` includes `foo`; `lp` includes `foo,root`; `users` includes `foo`.
- **Dependencies**:
  - Must align with `passwd` (usernames/GIDs) and `gshadow` (group admin/member metadata).
  - Parsed by libc/NSS-compatible group readers and shadow-utils behavior in tests.
- **Integration role**:
  - Supplies group namespace and memberships that may affect account reporting context around login/failure tooling.
- **Risks / notable inconsistencies**:
  - Intentional cross-file mismatch likely present: `tty` has no members here but `gshadow` lists `foo`.
  - Some groups have no matching passwd primary user (normal for system groups), but tests relying on strict consistency could fail if assumptions change.
- **Study notes**:
  - Track this as fixture data, not production policy; anomalies are likely deliberate for parser/consistency edge cases.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/32_faillog-l/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) for the same `faillog` test scenario.
- **Important symbols/configuration**:
  - Format: `group:password:admins:members`.
  - Mostly locked group passwords (`*`), with `crontab`/`Debian-exim` using `x`.
  - Explicit admin/member cases: `adm:*::root,foo`, `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- **Dependencies**:
  - Expected to correspond to `/etc/group` names and membership semantics.
  - Used by shadow-aware group tools even if `faillog` itself is user/login-focused.
- **Integration role**:
  - Provides “secure side” of group metadata for end-to-end account database realism in test environment.
- **Risks / notable inconsistencies**:
  - Mismatched membership vs `/etc/group` (`tty` shows `foo` here, empty in `/etc/group`).
  - If tests assume strict `group`/`gshadow` parity, this fixture stresses that assumption.
- **Study notes**:
  - Presence of mixed `*` and `x` password markers is useful for compatibility checks across parsers/tools.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/32_faillog-l/config/etc/passwd`

- **Purpose**: User account fixture (`/etc/passwd`) for faillog listing tests.
- **Important symbols/configuration**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Includes privileged/system accounts and regular accounts:
    - Regular/test users: `foo` (UID/GID 1000), `bar` (1001), `baz` (1002).
    - Service/system users: `daemon`, `www-data`, `Debian-exim`, etc.
  - Shell variety: `/bin/bash`, `/bin/sh`, `/bin/false`, `/bin/sync`.
- **Dependencies**:
  - Must map to `/etc/shadow` for password state and to `/etc/group` for supplementary groups.
- **Integration role**:
  - Defines account universe that `faillog -l` can enumerate/filter.
- **Risks / notable inconsistencies**:
  - `bar` exists in passwd but has no corresponding group entry named `bar` in provided `/etc/group` (primary GID exists numerically but named group absent).
  - Such mismatches may be intentional to validate robustness of account lookup/reporting.
- **Study notes**:
  - Focus on how tools behave with mixed account types and incomplete name/GID symmetry.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/32_faillog-l/config/etc/shadow`

- **Purpose**: Secure password-aging fixture (`/etc/shadow`) paired with passwd entries for faillog tests.
- **Important symbols/configuration**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Password state variety:
    - Valid hash: `root:$1$...` (MD5-style hash string).
    - Locked/no-login markers: many `*`; `bar` and `Debian-exim` use `!`.
    - Simple test passwords: `foo:a`, `baz:b` (clearly fixture-only).
  - Aging values mostly uniform (`12977:0:99999:7`), with root at `12991`.
- **Dependencies**:
  - Must align with passwd usernames; login/auth/faillog ecosystem consumes this state.
- **Integration role**:
  - Provides authentication and aging states that can influence how login failure records are interpreted/reported.
- **Risks / notable inconsistencies**:
  - Weak/plain test password tokens (`a`, `b`) are unsafe in real systems but acceptable in isolated tests.
  - Mixed lock markers (`*` vs `!`) can expose differences in tool interpretation.
- **Study notes**:
  - Useful fixture for verifying behavior across enabled, locked, and system-only accounts under a shared aging policy.

