# Research: sources/base-system/shadow/tests/newusers/50_usage/config/etc/gshadow

Source group: `group-006793-e4aecb6d235b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/50_usage/config/etc/group`
- **Purpose**: Fixture `group` database for `shadow` `newusers` usage test case.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with conventional low GIDs.
  - `nogroup` uses `65534`.
  - Test-specific high-ID group: `myuser:x:424242:`.
  - Member lists are mostly empty, so group membership is expected to be inferred mainly from primary GID in `passwd`.
- **Dependencies**:
  - Must align with `gshadow` group names.
  - GIDs must match primary GIDs referenced in `passwd` (`424242` for `myuser1..7`).
- **Integration role**: Baseline group state used by `newusers` tests to validate account/group handling with existing system-like entries plus a custom group.
- **Risks**:
  - Any name/GID drift vs `passwd`/`gshadow` can cause false test failures.
  - Empty member lists can hide supplemental-group logic unless tested elsewhere.
- **Study notes**: Good fixture for mixed “realistic system groups + custom high GID” behavior.

### `sources/base-system/shadow/tests/newusers/50_usage/config/etc/gshadow`
- **Purpose**: Fixture `gshadow` companion for group security metadata.
- **Important symbols/configuration**:
  - Most groups use `*` in password field (group password disabled/locked).
  - `crontab`, `Debian-exim`, and `myuser` use `x` placeholder.
  - Admin/member fields are empty across entries.
- **Dependencies**:
  - Group names must stay in sync with `etc/group`.
- **Integration role**: Ensures tests run with both public and shadowed group databases present, not just `group`.
- **Risks**:
  - Mixed `*` vs `x` semantics may be parser-sensitive across implementations.
- **Study notes**: Useful for verifying parser behavior around disabled vs placeholder group password markers.

### `sources/base-system/shadow/tests/newusers/50_usage/config/etc/passwd`
- **Purpose**: Fixture `passwd` user database with system users plus test users.
- **Important symbols/configuration**:
  - Standard service/system accounts and shells (`/bin/sh`, `/bin/false`).
  - `myuser1..myuser7` have sequential UIDs `424242..424248`.
  - All test users share primary GID `424242` (group `myuser`).
  - Test users use `/home` and `/bin/bash`.
- **Dependencies**:
  - Usernames must exist in `shadow`.
  - Primary GID `424242` must exist in `group`.
- **Integration role**: Provides account identities for `newusers` behavior and UID/GID mapping validation.
- **Risks**:
  - Shared `/home` path for multiple users is unrealistic; safe for fixture but can mask per-user home handling.
  - Missing per-user private groups may not reflect distro defaults.
- **Study notes**: Designed to stress bulk-user creation/update patterns with a shared group.

### `sources/base-system/shadow/tests/newusers/50_usage/config/etc/shadow`
- **Purpose**: Fixture password-aging/authentication metadata for all `passwd` users.
- **Important symbols/configuration**:
  - Root/test users use `$1$...` hashes (MD5-crypt format).
  - Service accounts mostly `*` (non-login); `Debian-exim` uses `!` (locked).
  - `myuser1..7` vary aging fields (`lastchg`, `min`, `max`, `warn`, `inactive`, `expire`) to cover multiple combinations:
    - Example variants include nonzero `min`, reduced `max/warn`, set `inactive`, and set `expire`.
- **Dependencies**:
  - Username set must match `passwd`.
  - Aging semantics are interpreted by login/password tooling in `shadow` suite.
- **Integration role**: Core fixture for validating parsing and enforcement of diverse shadow aging states in `newusers` usage tests.
- **Risks**:
  - MD5 hashes are weak by modern standards (acceptable in test fixtures, not production guidance).
  - Date fields are day-count based; misinterpretation can cause brittle tests across environments/time assumptions.
- **Study notes**: This file is the main edge-case driver in the set; differences among `myuser1..7` are likely intentional test vectors.

