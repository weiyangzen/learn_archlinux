# Research: sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/config/etc/gshadow

Source group: `group-006051-cc2b24375d86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `groupadd` invalid-GID test case. It provides an existing namespace of group names and numeric GIDs before test execution.
- **Important symbols/config**:
  - Standard group-entry format: `name:passwd_field:gid:members`.
  - Wide spread of low/system GIDs (`0..102`) plus `nogroup` at `65534`.
  - Includes `crontab` (`101`) and `Debian-exim` (`102`) to ensure near-100 range is occupied.
- **Dependencies**:
  - Parsed by shadow group-management tools (`groupadd` path under `tests/grouptools`).
  - Must stay consistent with matching entries in `gshadow`; partial overlap with `passwd` primary group IDs.
- **Integration role**: Defines collision/validity context so invalid GID inputs can be validated against realistic existing IDs.
- **Risks**:
  - If this file and `gshadow` diverge, tests may fail for integrity reasons unrelated to invalid-GID logic.
  - Changing occupied GID set can accidentally alter expected behavior of boundary/collision checks.
- **Study notes**: Treat as deterministic state seed, not production policy; note `65534` sentinel (`nogroup`) as a common edge value.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/config/etc/gshadow`

- **Purpose**: Companion secure-group fixture for the same test environment.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/disabled group password); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Must correspond 1:1 by group name with `/etc/group` fixture.
  - Used by shadow tools when group metadata is updated/validated.
- **Integration role**: Ensures group database is internally coherent so `groupadd` invalid-GID checks run in a realistic shadow-enabled setup.
- **Risks**:
  - Non-matching group sets/order vs `/etc/group` may trigger failures unrelated to target scenario.
  - Semantics of `*` vs `x` can matter if tests later expand into password-field behavior.
- **Study notes**: For this specific case, password/admin/member columns are mostly inert; name alignment is the critical invariant.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/config/etc/passwd`

- **Purpose**: User-account fixture providing UID/GID landscape during groupadd testing.
- **Important symbols/config**:
  - Format: `user:passwd:uid:gid:gecos:home:shell`.
  - System users map to many pre-existing groups (e.g., `root` gid `0`, `games` gid `60`, `Debian-exim` gid `102`).
  - `nobody` uses `65534`, matching high-edge identity conventions.
- **Dependencies**:
  - Cross-references `/etc/group` through primary GID values.
  - Consumed with `/etc/shadow` as a pair for account database consistency.
- **Integration role**: Supplies realistic account/group relationships so group DB operations run in a plausible NSS-style local file context.
- **Risks**:
  - Primary GIDs must stay present in `/etc/group`; otherwise tests can fail due to broken fixture integrity.
  - Shell/home values are likely irrelevant here but can still affect unrelated tool behavior if reused.
- **Study notes**: Focus on UID/GID mapping, not authentication fields; this file mainly anchors existing numeric IDs.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/config/etc/shadow`

- **Purpose**: Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash-like value; most system accounts are `*`; `Debian-exim` is `!` (locked).
  - Aging fields are mostly uniform (`0:99999:7`) across system users.
- **Dependencies**:
  - Must remain aligned by username with `/etc/passwd`.
  - Read by shadow-account tooling even if groupadd test doesn’t directly manipulate user passwords.
- **Integration role**: Completes a consistent shadow-enabled account backend for test isolation and reproducibility.
- **Risks**:
  - Username mismatch with `/etc/passwd` introduces fixture corruption noise.
  - If tests unexpectedly assert on account-lock semantics, `*` vs `!` differences may matter.
- **Study notes**: In this work item, shadow aging/auth fields are mostly environmental scaffolding; consistency is the key property.

