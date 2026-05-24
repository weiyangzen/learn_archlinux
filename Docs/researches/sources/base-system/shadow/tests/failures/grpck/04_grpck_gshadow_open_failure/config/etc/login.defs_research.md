# Research: sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/login.defs

Source group: `group-005336-e8a8dcdcc361`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/group`
- **Purpose**: Primary group database fixture for a `grpck` failure-case test (`gshadow` open failure scenario).
- **Important symbols/config**:
  - Standard Debian-like system groups (`root`, `daemon`, `sudo`, `nogroup`, etc.).
  - Test-specific-looking entry: `foo:x:1000:`.
  - GID ranges reflect `login.defs` policy (`GID_MIN 100`, with `foo` at 1000).
- **Dependencies**: Must be cross-checked against `gshadow` for group-name parity; may be validated against `passwd` for member/user consistency.
- **Integration role**: Acts as the canonical group list that `grpck` parses before/while handling `gshadow`.
- **Risks / study notes**:
  - This file alone does not trigger the named failure; failure is likely induced by `gshadow` accessibility in the harness (not shown here).
  - Good reference for group-file format: `name:passwd_placeholder:gid:members`.

### `sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/gshadow`
- **Purpose**: Shadow group database fixture paired with `group` for `grpck` validation.
- **Important symbols/config**:
  - Mostly locked group passwords (`*`), with some `x` placeholders (`crontab`, `Debian-exim`).
  - Entries mirror `group`, including `foo`.
- **Dependencies**: Directly coupled to `/etc/group`; `grpck` expects structural/name alignment.
- **Integration role**: Central object in this failure test; test name indicates `grpck` should handle inability to open this file.
- **Risks / study notes**:
  - Contents appear internally consistent; failure condition likely permission/path/open syscall failure injected externally.
  - Format reminder: `group:password:admins:members`.

### `sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login utility defaults fixture, providing deterministic policy context.
- **Important symbols/config**:
  - `GID_MIN 100`, `GID_MAX 60000`; `UID_MIN 1000`, `UID_MAX 60000`.
  - Password aging defaults (`PASS_MAX_DAYS 99999`, etc.).
  - Logging and environment path defaults (`ENV_PATH`, `ENV_SUPATH`).
- **Dependencies**: Read by multiple shadow tools; `grpck` may consult selected defaults/warnings behavior depending on implementation.
- **Integration role**: Stabilizes surrounding tool behavior so failure outcome is attributable to `gshadow` open handling.
- **Risks / study notes**:
  - Large file includes many PAM-obsoleted keys/comments; useful for compatibility-path testing.
  - Mostly policy context, not direct group/shadow data integrity input.

### `sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/passwd`
- **Purpose**: User account database fixture for consistency checks around group ownership/membership.
- **Important symbols/config**:
  - System users plus `Debian-exim`; no regular UID 1000 user.
  - Primary GIDs align with many system groups.
- **Dependencies**: Cross-reference target for `grpck` when validating referenced users/groups.
- **Integration role**: Provides account-side context while testing group database failure handling.
- **Risks / study notes**:
  - `group` includes `foo` group, but `passwd` has no matching `foo` user; may be acceptable as an empty standalone group.
  - Good for studying passwd format: `user:x:uid:gid:gecos:home:shell`.

### `sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/shadow`
- **Purpose**: Password shadow fixture accompanying `passwd`.
- **Important symbols/config**:
  - Locked/service accounts (`*`, `!`), legacy-style hash for `root`.
  - Aging fields are populated consistently.
- **Dependencies**: Primarily coupled with `passwd`; indirect to `grpck` test but part of full `/etc` fixture realism.
- **Integration role**: Completes expected account database set for shadow-tool test environment.
- **Risks / study notes**:
  - Contains hash-like test credentials; ensure fixtures are never treated as production secrets.
  - Not the direct failure vector for this work item; likely included for environment completeness.

