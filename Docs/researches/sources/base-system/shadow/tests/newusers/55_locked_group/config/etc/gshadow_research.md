# Research: sources/base-system/shadow/tests/newusers/55_locked_group/config/etc/gshadow

Source group: `group-006808-95f3fc2774fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/55_locked_group/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for `newusers` test case `55_locked_group`; defines system groups plus test group `myuser` (`GID 424242`).
- **Important symbols/config**:
  - Standard group schema: `name:passwd:GID:members`.
  - Most entries use `x` in passwd field (delegates real group auth data to `gshadow`).
  - Test-relevant entry: `myuser:x:424242:` with no explicit member list.
- **Dependencies**:
  - Must align with `/etc/gshadow` entries by group name.
  - `GID 424242` must match primary GID for `myuser1..myuser7` in `/etc/passwd`.
- **Integration role**:
  - Provides canonical group database consumed by `newusers`, `grpck`, and related shadow-utils checks.
- **Risks/edge cases**:
  - Empty member lists can hide membership if only primary GID linkage is used (expected Unix behavior, but easy to misread in tests).
- **Study notes**:
  - In this fixture, effective group membership for test users is driven primarily by `passwd` primary GID, not `/etc/group` member column.

### `sources/base-system/shadow/tests/newusers/55_locked_group/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test; models locked vs non-`*` group password states.
- **Important symbols/config**:
  - Schema: `group:passwd:admins:members`.
  - Most groups use `*` (commonly treated as non-login/locked group password).
  - `crontab`, `Debian-exim`, and `myuser` use `x` instead of `*`, likely intentional for behavior differentiation in test logic.
- **Dependencies**:
  - One-to-one name correspondence with `/etc/group`.
  - Parsed by shadow-utils group-management path invoked during `newusers` operations.
- **Integration role**:
  - Supplies secure group auth state that `/etc/group` delegates to via `x` marker.
- **Risks/edge cases**:
  - Mixed markers (`*` vs `x`) can trigger different code paths; good for coverage but easy to misinterpret without test driver context.
- **Study notes**:
  - This file is likely the core of the “locked_group” scenario; verify expected semantics of literal `x` in this project’s parser/tests.

### `sources/base-system/shadow/tests/newusers/55_locked_group/config/etc/passwd`
- **Purpose**: User account fixture with normal system users plus a focused test cohort `myuser1..myuser7`.
- **Important symbols/config**:
  - Schema: `name:passwd:UID:GID:GECOS:home:shell`.
  - `myuser1..myuser7` have `UID 424242..424248`, all with primary `GID 424242` (`myuser` group).
  - `Debian-exim` uses `/bin/false` (service account style).
- **Dependencies**:
  - Usernames must exist in `/etc/shadow`.
  - Primary GID `424242` must exist in `/etc/group` and `/etc/gshadow`.
- **Integration role**:
  - Drives which accounts `newusers` updates/creates and how group linkage is resolved.
- **Risks/edge cases**:
  - No supplementary members listed in `/etc/group`; tools that only inspect group member column may miss intended membership.
- **Study notes**:
  - This fixture intentionally concentrates many users into one group to stress group-state handling in batch account operations.

### `sources/base-system/shadow/tests/newusers/55_locked_group/config/etc/shadow`
- **Purpose**: Password-aging and lock-state fixture for accounts in the same test case.
- **Important symbols/config**:
  - Schema: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Uses mixed account states:
    - `*` for many system accounts (disabled login).
    - `!` for `Debian-exim` (locked password).
    - `myuser1..myuser7` share MD5-style hash prefix `$1$...` but vary aging fields.
  - Edge-aging variants:
    - `myuser2` uses non-default min/max/warn (`1:99996:5`).
    - `myuser3/4` set account expire field (`0`, `1`).
    - `myuser5/6/7` set inactive days (`0`, `1`, `1`).
- **Dependencies**:
  - Username parity with `/etc/passwd`.
  - Interpreted by shadow-utils password/account expiry logic during `newusers` flows.
- **Integration role**:
  - Expands coverage beyond group lock state to include account-aging interactions in the same fixture set.
- **Risks/edge cases**:
  - Contains legacy MD5 password hashes (fine for test fixtures, unsafe in production).
  - Subtle differences in trailing fields can cause parser/normalization regressions.
- **Study notes**:
  - Useful matrix for validating how `newusers` preserves or rewrites aging/expiry metadata while processing grouped user updates.

