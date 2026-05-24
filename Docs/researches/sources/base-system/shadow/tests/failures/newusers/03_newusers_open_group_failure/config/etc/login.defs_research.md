# Research: sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/login.defs

Source group: `group-005380-d7be1e3f7f12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `newusers` failure test case (`open_group` path), providing canonical system groups and GIDs.
- **Important symbols/config**: Standard Debian-style groups (`root`, `daemon`, `users`, `nogroup`, service groups like `www-data`, `Debian-exim`), with `x` in password field and mostly empty member lists.
- **Dependencies**: Must align with [`/etc/gshadow`](#sourcesbase-systemshadowtestsfailuresnewusers03_newusers_open_group_failureconfigetcgshadow) and GID references in [`/etc/passwd`](#sourcesbase-systemshadowtestsfailuresnewusers03_newusers_open_group_failureconfigetcpasswd).
- **Integration role**: Input database that `newusers`/shadow utilities open and parse when applying account/group updates; central to exercising group-file open/error handling.
- **Risks**: Any mismatch with `gshadow` or `passwd` can create side-effects unrelated to the intended open failure path.
- **Study notes**: Includes low/system GIDs and legacy service accounts to resemble a real system state rather than minimal synthetic data.

### `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same failure scenario.
- **Important symbols/config**: Entries mirror `/etc/group`; most passwords locked as `*`, while `crontab` and `Debian-exim` use `x` placeholders; admin/member lists empty.
- **Dependencies**: Must stay 1:1 with `/etc/group` names for shadow tools’ consistency checks.
- **Integration role**: Used when shadow-aware group operations read/update both public and secure group stores.
- **Risks**: Divergence from `/etc/group` can trigger validation failures that mask the target `open_group` behavior.
- **Study notes**: Format is `group:passwd:admins:members`; this fixture appears intentionally clean/regular.

### `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/login.defs`
- **Purpose**: Policy/config fixture for shadow utilities, supplying defaults during `newusers` execution.
- **Important symbols/config**:
  - Identity ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_WARN_AGE 7`.
  - Environment: `ENV_SUPATH`, `ENV_PATH`.
  - Behavior toggles: `USERGROUPS_ENAB yes`, logging flags, `DEFAULT_HOME yes`.
- **Dependencies**: Consumed by shadow tools (`newusers`, `useradd`, related utilities) at runtime; interacts indirectly with passwd/group fixtures.
- **Integration role**: Provides deterministic policy context so failure behavior is attributable to file-open logic, not missing defaults.
- **Risks**: If parsing differs across shadow versions, policy-dependent branches may vary; however this file is mostly standard Debian template.
- **Study notes**: Large sections are comments/obsolete PAM-era knobs; active keys are relatively few and should be the focus during debugging.

### `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/passwd`
- **Purpose**: Baseline account database fixture paired with group/shadow data.
- **Important symbols/config**: System/service users only (no regular UID>=1000 users shown), with shells like `/bin/sh`, `/bin/false`, and expected home/spool paths.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames should match `/etc/shadow`.
- **Integration role**: Provides existing-user state that `newusers` reads before attempting modifications.
- **Risks**: Inconsistent UID/GID or missing shadow counterparts could cause failures unrelated to group-file open handling.
- **Study notes**: Includes `nobody` and `Debian-exim`, reflecting realistic distro defaults for compatibility-focused testing.

### `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/shadow`
- **Purpose**: Secure password/aging fixture corresponding to `/etc/passwd`.
- **Important symbols/config**: `root` has a legacy MD5-style hash (`$1$...`), most system accounts locked with `*`, `Debian-exim` locked with `!`; consistent aging fields.
- **Dependencies**: Username parity with `/etc/passwd`; interpreted alongside `login.defs` aging policy.
- **Integration role**: Completes NSS/shadow account state so `newusers` test runs in a full realistic auth dataset.
- **Risks**: Hash format/lock marker handling can vary by tooling, but this fixture mainly serves presence/consistency rather than authentication success.
- **Study notes**: The dates/aging integers are old but typical for static fixtures; relevance is structural consistency, not credential validity.

