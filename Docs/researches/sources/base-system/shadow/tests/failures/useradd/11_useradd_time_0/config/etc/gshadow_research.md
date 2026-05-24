# Research: sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/gshadow

Source group: `group-005503-6fc97887a2b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `shadow` `useradd` failure test case (`11_useradd_time_0`), defining group IDs and supplementary memberships before test actions.
- **Important symbols/config**:
  - Standard 4-field format: `name:passwd_placeholder:gid:members`.
  - Mix of system groups (`root`, `daemon`, `mail`, etc.) and regular groups (`users` gid `100`).
  - Explicit member seeds for `foo` in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**:
  - Must align with `passwd` primary GIDs and with `gshadow` group names.
  - Parsed by shadow-utils/group database readers during `useradd` test execution.
- **Integration role**: Provides deterministic pre-state for membership and GID resolution during failure-path validation.
- **Risks**:
  - Deliberate or accidental desync with `gshadow` can change behavior across tool versions.
  - Debian-like static IDs may not match assumptions if test harness injects distro-specific policy.
- **Study notes**: Compare member lists against `gshadow`; mismatches likely intentional to stress reconciliation/error paths.

## `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture paired with `group`, used to test `useradd` behavior when shadow-group state exists.
- **Important symbols/config**:
  - 4-field format: `name:passwd:admins:members`.
  - Most groups locked with `*`; `crontab`/`Debian-exim` use `x`.
  - Contains admin/member assignments not always mirrored in `group` (e.g., `tty`, `disk`, `users`).
- **Dependencies**:
  - Name-level coupling to `/etc/group`.
  - Read by tools managing group admins/members (`gpasswd`/shadow library paths indirectly touched by account creation logic).
- **Integration role**: Exercises how account-management code behaves with separate secure group database present, including inconsistent entries.
- **Risks**:
  - Inconsistent `group` vs `gshadow` state can trigger version-dependent warnings/errors.
  - Non-empty admin fields with empty member fields may expose parser/merge edge cases.
- **Study notes**: Track which inconsistencies are required by expected failure output versus incidental fixture drift.

## `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/passwd`
- **Purpose**: Baseline account database fixture for the failure scenario, defining existing users/Uids/Gids/shells/homes.
- **Important symbols/config**:
  - 7-field format: `name:pw:uid:gid:gecos:home:shell`.
  - System-centric account set; no `foo` user present despite `foo` being referenced in group membership.
  - Includes `nobody` (`65534`) and service user `Debian-exim` (`/bin/false`).
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password status/details delegated to `/etc/shadow`.
- **Integration role**: Establishes UID/GID namespace and existing-account collision space for `useradd` execution.
- **Risks**:
  - Membership references to non-existent user (`foo`) may intentionally simulate broken NSS state but can alter behavior by implementation.
  - Historical UID/GID choices may conflict with modern defaults if test is run outside isolated fixture context.
- **Study notes**: For this case, absence of target users is as important as presence; verify expected failure is tied to time handling, not preexisting-name collisions.

## `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/shadow`
- **Purpose**: Password-aging/authentication shadow fixture paired with `passwd`, used to control account aging state during test.
- **Important symbols/config**:
  - 9-field format with aging data; `root` has hashed password, many system users use `*`, `Debian-exim` uses `!`.
  - Common aging tuple pattern `lastchg:0:99999:7`.
  - `root` `lastchg` differs (`12991`) from most others (`12977`).
- **Dependencies**:
  - One-to-one account name alignment with `/etc/passwd`.
  - Consumed by shadow-utils when creating/modifying users and applying date/aging logic.
- **Integration role**: Provides deterministic aging/password lock state so failure behavior can be attributed to test trigger (`time_0`) rather than auth DB variance.
- **Risks**:
  - Date fields are day-count based; tooling differences around epoch/day conversion are relevant to “time 0” edge testing.
  - Locked vs disabled markers (`*` vs `!`) may affect branch coverage across utilities.
- **Study notes**: Focus on how `lastchg`/aging defaults interact with timestamp boundary conditions; this fixture appears designed to keep non-time variables stable.

