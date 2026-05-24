# Research: sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/gshadow

Source group: `group-007055-a3ac1a101501`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/group`
- **Purpose**: Baseline group database fixture for a Shadow test scenario (`20_useradd_locked_subgid`) before `useradd` runs.
- **Important symbols/config**: Standard Debian-like system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`). Mostly empty member lists; a few explicit memberships (for example `sys`, `adm`, `lp` include `root`).
- **Dependencies**: Parsed with `/etc/gshadow` as companion metadata; consumed by `useradd`/`group` tooling and libc NSS parsers.
- **Integration role**: Provides deterministic pre-state so tests can detect exactly what `useradd` changes.
- **Risks**: Any test assertion that depends on exact GID layout is distro-profile sensitive; membership assumptions can break if fixture is edited inconsistently with `gshadow`.
- **Study notes**: Verify this file stays synchronized with `gshadow` names and group count.

### `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/gshadow`
- **Purpose**: Secure-group companion fixture to `/etc/group`.
- **Important symbols/config**: Most groups use `*` in password field (effectively non-usable group passwords). `crontab` and `Debian-exim` use `x`, which is atypical versus the rest and may intentionally exercise parser/compat behavior.
- **Dependencies**: Must align 1:1 with group names in `/etc/group`; interpreted by shadow group-management tools.
- **Integration role**: Ensures test exercises `useradd` in an environment where group security metadata exists and may have mixed password markers.
- **Risks**: Mismatch with `/etc/group` or unexpected semantics of `x` could cause flaky behavior across shadow versions.
- **Study notes**: Check test expectations around group password field handling (`*` vs `x`) if failures appear.

### `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/passwd`
- **Purpose**: Account database fixture for system users only (no regular human user entries).
- **Important symbols/config**: Fixed UID/GID mappings, service accounts, `nobody:65534`, and `Debian-exim` with `/bin/false`. `root` uses `/bin/bash`; most others `/bin/sh`.
- **Dependencies**: Paired with `/etc/shadow` for authentication state and with `/etc/group` for primary GIDs.
- **Integration role**: Stable initial account set lets the test isolate behavior of adding a new user and any subid/subgid side effects.
- **Risks**: Editing UID/GID values can invalidate expected allocation/collision behavior in tests.
- **Study notes**: Ensure any user created by test does not collide with listed UIDs/GIDs and follows fixture’s numbering expectations.

### `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture for accounts in `/etc/passwd`.
- **Important symbols/config**: `root` has a hash (`$1$...`, MD5-crypt format), most service accounts use `*` (locked), `Debian-exim` uses `!` (also locked, but distinct marker). Common aging tuple pattern `:12977/12991:0:99999:7:::`.
- **Dependencies**: Must stay aligned with `/etc/passwd` usernames; interpreted by shadow authentication/account tools.
- **Integration role**: Gives realistic locked-service-account state while still having a valid root entry.
- **Risks**: Marker differences (`*` vs `!`) may trigger different code paths; stale/inconsistent dates could affect edge-case logic if tests inspect aging fields.
- **Study notes**: If debugging auth-related failures, confirm whether code distinguishes lock markers rather than treating both as equivalent.

### `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/subgid`
- **Purpose**: Initial subordinate GID mapping file for the subid test.
- **Important symbols/config**: Empty file (no pre-existing subordinate GID ranges).
- **Dependencies**: Consumed by `useradd`/subid allocation logic; behavior also depends on `/etc/subuid` and login.defs defaults (not shown here).
- **Integration role**: Establishes clean baseline so the test can attribute any new mapping or lock behavior to the operation under test.
- **Risks**: Empty-state handling is often an edge case; lock/create/write paths are common failure points.
- **Study notes**: In this test name (`locked_subgid`), the lock/error condition likely targets this file specifically.

### `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/subuid`
- **Purpose**: Initial subordinate UID mapping file companion to `subgid`.
- **Important symbols/config**: Empty file (no subordinate UID ranges).
- **Dependencies**: Parsed by same subid framework as `subgid`; may be updated during `useradd` depending on config.
- **Integration role**: Keeps subid state minimal and controlled for reproducible test outcomes.
- **Risks**: If test logic assumes both files evolve together, divergence in update/lock behavior can expose partial-write bugs.
- **Study notes**: Compare post-test deltas between `subuid` and `subgid` to detect asymmetric handling.

