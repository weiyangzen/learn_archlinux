# Research: sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config/etc/gshadow

Source group: `group-006477-a5f1d5d3b679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a `shadow` test scenario (`faillog` case). Defines baseline GID namespace and supplementary group memberships.
- **Important symbols/config**:
  - Format: `group_name:x:GID:user_list`.
  - System groups (`0..102`) plus custom user group `foo:x:1000:`.
  - Notable memberships for test data: `adm` and `lp` include `foo`; `users` (GID 100) includes `foo`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs and usernames.
  - Cross-checked against `/etc/gshadow` for group admins/members.
- **Integration role**:
  - Provides group resolution context while account/auth tooling runs in isolated test config.
  - Likely supports account existence/ownership checks around `faillog` operations, even if `faillog` itself targets login-failure records.
- **Risks**:
  - Intentional test inconsistencies vs `gshadow` can trigger `grpck`-style issues if treated as production data.
  - Reusing this fixture outside tests would create weak/inaccurate access control assumptions.
- **Study notes**:
  - Compare each group’s member list with `gshadow` member/admin fields; mismatches appear deliberate for parser/tool behavior coverage.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config/etc/gshadow`

- **Purpose**: `/etc/gshadow` companion fixture for secure group metadata in the same test.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (no group password login); `crontab` and `Debian-exim` use `x`.
  - Explicit admin/member examples: `adm:*::root,foo`, `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- **Dependencies**:
  - Group names must match `/etc/group`.
  - User references (`root`, `foo`) must exist in `/etc/passwd`.
- **Integration role**:
  - Adds secure-group semantics for tools that read both group databases.
  - Helps validate behavior when `/etc/group` and `/etc/gshadow` are not perfectly symmetric.
- **Risks**:
  - Several entries do not mirror `/etc/group` membership exactly (e.g., `tty`, `users`), which is risky in real systems but useful in tests.
- **Study notes**:
  - Track which tools trust `/etc/group` only vs reconcile both files; this fixture is good for that distinction.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture defining users for the `faillog` test case.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Includes system users plus test-focused regular users: `foo` (1000), `bar` (1001), `baz` (1002).
  - Shell variation: `/bin/false` for `Debian-exim`, `/bin/bash` for `root`, `/bin/sh` for most others.
- **Dependencies**:
  - Primary GIDs should exist in `/etc/group`.
  - Same usernames must appear in `/etc/shadow` for password state.
- **Integration role**:
  - Defines account identities that `faillog` user targeting (`-u user`) can resolve.
  - Supports test coverage of both service and normal accounts.
- **Risks**:
  - If username/UID/GID mappings drift from other files, results may reflect NSS lookup errors rather than `faillog` logic.
- **Study notes**:
  - `bar`, `foo`, `baz` appear intentionally included to exercise user-specific paths and distinct auth states in `/etc/shadow`.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture defining password/lock/aging state for users in this test.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has hashed password (`$1$...`, MD5-crypt style).
  - `bar` and `Debian-exim` use `!` (locked), many system users use `*` (non-login).
  - `foo:a` and `baz:b` are trivial plaintext-like placeholders (test-only).
- **Dependencies**:
  - Username set must match `/etc/passwd`.
  - Password-state semantics may influence auth-related utilities in broader test harness.
- **Integration role**:
  - Supplies controlled credential states while `faillog`/account tools run against this fixture set.
- **Risks**:
  - Extremely weak credentials/hashes are unsafe outside tests.
  - Mixed lock markers (`*`, `!`, real hash) can produce different tool behavior; misinterpretation can skew conclusions.
- **Study notes**:
  - Useful for verifying tool handling of locked vs disabled vs active-password accounts; keep account-state matrix explicit during analysis.

