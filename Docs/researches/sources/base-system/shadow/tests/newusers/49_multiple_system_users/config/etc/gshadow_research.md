# Research: sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/gshadow

Source group: `group-006789-f37795fc731a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/group`

- **Purpose**: Seed group database for `newusers` test case `49_multiple_system_users`, including normal system groups plus boundary/test groups.
- **Important symbols/config**:
  - Standard static groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with expected low GIDs.
  - `foo:x:65535:foo` tests high-end GID and explicit member list.
  - `fooo:x:997:` adds near-system-range custom group.
- **Dependencies**:
  - Must align with `gshadow` group-name set and GIDs used by `passwd` users’ primary groups.
- **Integration role**:
  - Acts as pre-state for account/group creation logic; `newusers` behavior is validated against this fixture.
- **Risks**:
  - Boundary IDs (`65535`) can expose parser/range/unsigned handling bugs.
  - Inconsistency with `gshadow` or `passwd` would invalidate test assumptions.
- **Study notes**:
  - Check whether test asserts preservation vs mutation of existing high-GID groups.
  - Verify handling of member field (`foo` in `foo` group).

---

## `sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture for `/etc/group`.
- **Important symbols/config**:
  - One entry per group from `group`.
  - Most passwords locked (`*`), while some custom groups (`crontab`, `Debian-exim`, `foo`, `fooo`) use `x`.
  - Empty admin/member lists (`::`) throughout.
- **Dependencies**:
  - Name-level 1:1 correspondence with `/etc/group` is required.
- **Integration role**:
  - Ensures test environment reflects realistic split between public group DB and protected group credentials.
- **Risks**:
  - Mismatch in names/order between `group` and `gshadow` can cause tool sync failures.
  - Mixed lock markers (`*` vs `x`) may change semantics across implementations.
- **Study notes**:
  - Confirm whether test cares about exact lock token values or only presence of entry.
  - Validate that `newusers` does not unintentionally rewrite unaffected `gshadow` entries.

---

## `sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/passwd`

- **Purpose**: Base user database fixture with standard system accounts and custom boundary users.
- **Important symbols/config**:
  - Standard daemon/service accounts with non-login shells.
  - `Debian-exim:x:998:998::...:/bin/false` as system-style service user.
  - `foo:x:65535:65535:...::/bin/sh` tests max UID/GID boundary.
  - `fooo:x:997:997:...::/bin/sh` tests near-system UID/GID.
  - `nobody:x:65534:65534` keeps conventional high unprivileged account.
- **Dependencies**:
  - Primary GIDs should exist in `/etc/group`.
  - Usernames must match `/etc/shadow` entries.
- **Integration role**:
  - Primary identity source consumed with `/etc/shadow` during account update/create flow.
- **Risks**:
  - UID/GID edge values (`65534`, `65535`) can trigger overflow/range-policy regressions.
  - Empty home field for custom users (`::/bin/sh`) may expose defaulting behavior differences.
- **Study notes**:
  - Check how `newusers` handles existing boundary users when adding multiple system users.
  - Inspect expected allocation policy interaction with reserved/system UID ranges.

---

## `sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - Locked system accounts mostly use `*`; `Debian-exim` uses `!`.
  - `foo` and `fooo` have identical hashed passwords (`eKzSSVkXDoVUM`) and same last-change day (`13906`).
  - Common aging policy pattern: `0:99999:7`.
- **Dependencies**:
  - Entry names must match `/etc/passwd` exactly.
- **Integration role**:
  - Provides secure auth state so `newusers` test can validate account creation/update without missing shadow records.
- **Risks**:
  - Different lock markers (`*` vs `!`) may be interpreted differently by tooling.
  - Reused hash across test users may mask per-user password update bugs if assertions are weak.
- **Study notes**:
  - Verify whether test checks untouched legacy shadow metadata vs only presence of new users.
  - Track if `newusers` rewrites aging fields when creating multiple system users in one run.

