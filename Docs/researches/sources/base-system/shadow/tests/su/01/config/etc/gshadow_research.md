# Research: sources/base-system/shadow/tests/su/01/config/etc/gshadow

Source group: `group-006941-c764ed6d1c1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/01/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for `shadow` `su` test case `01`; defines group namespace and GID mapping used during account resolution.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with Debian-like GIDs.
  - Test-specific entry: `myuser:x:424242:`.
  - Group password field is `x` (expects shadowed group passwords in `gshadow`).
- **Dependencies**: Must stay aligned with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**: Provides GID/name lookup and supplemental membership baseline when `su`/NSS resolves identities in this test environment.
- **Risks / oddities**:
  - `testsuite` user in `/etc/passwd` has primary GID `424243`, but no matching group is present here.
  - No explicit member lists anywhere; tests relying on supplemental groups would need other setup.
- **Study notes**: Check whether missing `424243` group is intentional for negative-path behavior (group lookup failure/edge case).

### `sources/base-system/shadow/tests/su/01/config/etc/gshadow`
- **Purpose**: Shadowed group-auth fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Nearly all groups use `*` (locked/disabled group password semantics).
  - A few use `x` (`crontab`, `Debian-exim`, `myuser`), indicating differentiated handling in this fixture.
  - Admin/member columns are empty for all groups.
- **Dependencies**: Group names must match `/etc/group` exactly for consistent NSS/group parsing.
- **Integration role**: Supports `su` test behavior where group password/shadow-group state may be parsed even without interactive group-password use.
- **Risks / oddities**:
  - Mixed `*` vs `x` values may be intentional but non-uniform; can hide assumptions in parser behavior.
- **Study notes**: If debugging auth/group parsing, verify how this test harness interprets `x` in gshadow password field.

### `sources/base-system/shadow/tests/su/01/config/etc/passwd`
- **Purpose**: User account fixture for `su` test `01`; defines UID/GID, shell, and home metadata.
- **Important symbols/config**:
  - `root` and common system/service users present.
  - `myuser:x:424242:424242::/home:/bin/bash` (test principal with normal shell).
  - `testsuite::424243:424243::/home:/bin/bash` has **empty passwd field** and no `x`.
  - `Debian-exim` uses `/bin/false` shell (non-login service account pattern).
- **Dependencies**:
  - UID/GID linkage to `/etc/group`.
  - Password/auth source expected in `/etc/shadow` for entries marked `x`.
- **Integration role**: Defines which identities `su` can target/source and what shell/account class they represent.
- **Risks / oddities**:
  - `testsuite` has no corresponding shadow entry in provided `/etc/shadow`.
  - `testsuite` primary GID `424243` missing from `/etc/group`.
- **Study notes**: `testsuite` likely exists to exercise edge behavior (empty passwd field + missing shadow/group consistency).

### `sources/base-system/shadow/tests/su/01/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture for shadow-aware account checks in `su` test `01`.
- **Important symbols/config**:
  - `root` and `myuser` have `$1$...` hashes (MD5-crypt format).
  - Most system users use `*` (disabled password auth).
  - `Debian-exim` uses `!` (locked).
  - Standard aging tuple pattern `:12977/12991:0:99999:7:::`.
- **Dependencies**: Must correspond to `/etc/passwd` accounts that use shadow (`x` marker).
- **Integration role**: Drives authentication outcomes (`valid hash`, `locked`, `disabled`) when `su` attempts credential checks.
- **Risks / oddities**:
  - `testsuite` is absent, despite being in `/etc/passwd`.
  - MD5-crypt hashes are weak by modern standards, but common in deterministic legacy test fixtures.
- **Study notes**: Missing `testsuite` here is likely deliberate for failure-path validation; confirm expected `su` error path in test assertions.

