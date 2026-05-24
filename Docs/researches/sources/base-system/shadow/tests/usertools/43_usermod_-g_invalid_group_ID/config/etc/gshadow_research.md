# Research: sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config/etc/gshadow

Source group: `group-007479-a99a47826030`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `usermod -g` negative test (invalid group ID input). Defines valid group namespace and memberships before the command under test.
- **Important symbols/config**:
  - Standard system groups (`root:0` … many low IDs), plus `users:100`, `nogroup:65534`.
  - Test principals: `foo:x:1000:` and `foo2:x:1001:`.
  - Membership examples for `foo`/`root` in secondary groups (`adm`, `lp`, `fax`, `floppy`, `users`), useful for checking non-target data is preserved.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by shadow test harness as NSS-like local account DB input.
- **Integration role**: Provides authoritative numeric GIDs for validating whether `usermod -g <value>` is accepted/rejected.
- **Risks**:
  - Drift vs `gshadow` memberships can create ambiguous failures unrelated to invalid-GID logic.
  - Accidental ID edits (1000/1001/65534) can change test semantics.
- **Study notes**: Focus on whether the attempted invalid `-g` leaves this file unchanged (or no partial mutation).

---

## `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config/etc/gshadow`

- **Purpose**: Secure group metadata fixture paired with `group`; used to verify consistent handling during user/group operations.
- **Important symbols/config**:
  - Same group name set as `group`.
  - Password/admin/member fields populated variably (`*`, `x`, empty fields), giving realistic mixed states.
  - Includes `foo`/`foo2` group stubs.
- **Dependencies**:
  - Name-level alignment with `/etc/group` is required.
  - Shadow tools may update/check both files together for group operations.
- **Integration role**: Acts as companion integrity source when test harness checks side effects of `usermod`.
- **Risks**:
  - Membership mismatches vs `/etc/group` (e.g., some groups differ) may mask root cause if assertions are coarse.
  - Format sensitivity (`field count`, empty admin/member lists) can break parser-dependent tests.
- **Study notes**: In this invalid-input test, expected behavior is typically no mutation; confirm both `group` and `gshadow` stability.

---

## `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config/etc/passwd`

- **Purpose**: User account fixture with UID/GID mapping used by `usermod` during primary-group changes.
- **Important symbols/config**:
  - System users with canonical low UID/GID pairs.
  - `foo:x:1000:1000` and `foo2:x:1001:1001` are likely test targets/controls.
  - Shells mostly non-interactive for test safety (`/bin/false` for test users).
- **Dependencies**:
  - Primary GID values must map to existing group entries in `/etc/group`.
  - Usernames must match `/etc/shadow` rows.
- **Integration role**: Primary record expected to change on successful `usermod -g`; in this case (invalid GID), should remain unchanged.
- **Risks**:
  - If a “invalid” GID accidentally exists in `group`, test becomes false-negative.
  - Editing home/shell fields shouldn’t matter here but can affect unrelated test helpers.
- **Study notes**: Track `foo`/`foo2` GID fields before/after run; this is the key assertion surface for `-g`.

---

## `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config/etc/shadow`

- **Purpose**: Authentication-aging fixture paired with `passwd`; ensures complete account DB is present during usermod tests.
- **Important symbols/config**:
  - Locked/non-login entries common (`*` or `!`) for service/test users.
  - Uniform aging policy fields across accounts (`0:99999:7` pattern).
  - Matching rows for `foo` and `foo2`.
- **Dependencies**:
  - Username one-to-one with `passwd`.
  - Typically not directly changed by `usermod -g`, but required for account DB consistency.
- **Integration role**: Supports full shadow suite environment so usermod can run against realistic local files.
- **Risks**:
  - Missing/misaligned usernames can cause command failure unrelated to group-ID validation.
  - Hash/lock marker changes may create noisy diffs in negative tests.
- **Study notes**: For this scenario, verify `shadow` remains untouched; any change is likely unintended side effect.

