# Research: sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/config/etc/gshadow

Source group: `group-005755-4e6528004a61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database for the `gpasswd` test case that changes a group member list.
- **Important symbols/config**:
  - Standard system groups plus test-relevant entries: `users:x:100:` and `foo:x:1000:`.
  - Group format is `name:passwd:GID:members`; all member lists are initially empty (trailing `:`).
- **Dependencies**:
  - Must stay consistent with `gshadow` entries by group name.
  - Numeric IDs should align with primary GIDs referenced in `passwd` (for users like `foo`, `Debian-exim`, etc.).
- **Integration role**:
  - Primary target file `gpasswd` modifies when adding/removing members.
  - Used with this fixture’s `gshadow` to validate member-list synchronization behavior.
- **Risks**:
  - Name/GID mismatch with `passwd`/`gshadow` can produce false failures unrelated to `gpasswd` logic.
  - Empty member lists mean test assertions must explicitly check post-change state.
- **Study notes**:
  - `foo` appears as both a group and a user (GID/UID 1000), typical for user-private-group setups and useful for membership-change scenarios.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group` for testing member list updates via `gpasswd`.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`.
  - Most entries use `*` (locked/no direct group password use); `crontab` and `Debian-exim` show `x`.
  - `foo:*::` starts with no admins and no members.
- **Dependencies**:
  - One-to-one group-name correspondence with `group`.
  - `gpasswd` behavior depends on both `group` and `gshadow` being writable/consistent in test sandbox.
- **Integration role**:
  - Source of truth for protected group metadata during `gpasswd` operations.
  - Lets tests verify whether member changes propagate correctly in shadow group storage.
- **Risks**:
  - Divergence from `group` (missing group, stale member list) can break tooling behavior or mask real defects.
  - Mixed password markers (`*` vs `x`) may affect edge-case expectations if tests assume uniform locking semantics.
- **Study notes**:
  - Empty `admins`/`members` fields provide a clean baseline for deterministic before/after diffing.

### `config/etc/passwd`
- **Purpose**: User account fixture supplying identities that can be referenced as group members in `gpasswd` tests.
- **Important symbols/config**:
  - Includes system users plus test-relevant `foo:x:1000:1000:::/bin/false`.
  - Shells are mostly non-interactive/service-safe (`/bin/sh`, `/bin/false`).
- **Dependencies**:
  - Usernames referenced by `gpasswd` member operations should exist here.
  - Primary GIDs should map to entries in `group` (e.g., `foo` -> GID 1000).
- **Integration role**:
  - Provides valid account namespace so membership edits are semantically valid.
  - Combined with `group`/`gshadow` to simulate realistic NSS-style local files backend.
- **Risks**:
  - Missing user entries for tested membership operations can cause expected command failures.
  - If UID/GID mappings drift from `group`, tests may fail for fixture integrity rather than feature behavior.
- **Study notes**:
  - Presence of `foo` user strongly suggests this test edits membership involving `foo` (or tests self-group patterns).

### `config/etc/shadow`
- **Purpose**: Password-aging/auth fixture completing the account database set for isolated `gpasswd` integration tests.
- **Important symbols/config**:
  - Root has a hashed password; many system accounts use `*`; `Debian-exim` and `foo` use `!` (locked).
  - Standard aging fields are populated (`lastchg:min:max:warn` pattern).
- **Dependencies**:
  - Must align by username with `passwd`.
  - Needed by account-management tooling paths that expect a complete shadow-enabled environment.
- **Integration role**:
  - Not the direct target of group-member edits, but stabilizes test environment realism and account validity checks.
  - Prevents unrelated auth/account lookup failures while running `gpasswd` operations.
- **Risks**:
  - Username mismatch with `passwd` can break utilities before group logic is exercised.
  - Real hash material in fixtures can be sensitive in broader contexts (even if test-only).
- **Study notes**:
  - Locked `foo` login does not prevent using `foo` as a group member identity; membership tests are orthogonal to interactive login capability.

