# Research: sources/base-system/shadow/tests/usertools/01/24_usermod_new_groups_remove_old_groups/gshadow

Source group: `group-007303-7695a94c4c93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group`
- **Purpose**: Fixture for `/etc/group` in test case `24_usermod_new_groups_remove_old_groups`; encodes pre-test supplementary group memberships.
- **Important symbols/config**:
  - Format: `group_name:passwd:GID:members`.
  - `test1` appears as a member of `daemon`, `src`, and `nogroup` (key setup for “remove old groups” behavior).
  - Primary group entry exists: `test1:x:1000:`.
- **Dependencies**: Must stay consistent with `gshadow` membership lists and with `passwd` (`test1` UID/GID 1000).
- **Integration role**: Input state consumed by shadow’s usermod test harness; likely compared against post-usermod expected state after replacing supplementary groups.
- **Risks**:
  - Drift between `group` and `gshadow` can produce false failures.
  - Hardcoded distro-style system groups may reduce portability if parser assumptions change.
- **Study notes**: Focus on how usermod `-G` semantics are validated when old memberships (`daemon/src/nogroup`) should be dropped.

### `gshadow`
- **Purpose**: Fixture for `/etc/gshadow`, mirroring secure group metadata for the same scenario.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - `test1` is a member in `daemon`, `src`, `nogroup`; aligns with `group`.
  - Most group passwords are `*`; `test1:!::` indicates locked group password.
- **Dependencies**: Coupled tightly to `group`; membership fields must match for deterministic test behavior.
- **Integration role**: Lets test verify usermod updates both public and shadow group databases consistently.
- **Risks**:
  - Inconsistent membership between `group` and `gshadow` may test parser/update edge cases unintentionally.
  - Different libc/shadow tool behaviors around missing/locked group passwords could affect reproducibility.
- **Study notes**: Track whether usermod edits both files atomically in this test family.

### `passwd`
- **Purpose**: Fixture for `/etc/passwd`; defines account identities and primary GIDs before usermod runs.
- **Important symbols/config**:
  - `test1:x:1000:1000::/home/test1:/bin/sh`.
  - Confirms `test1` primary group is `1000` (matches `group` entry `test1`).
- **Dependencies**: Must align with `group` (primary GID) and `shadow` (same username set).
- **Integration role**: Baseline identity database ensuring usermod group operations are tested without UID/GID ambiguity.
- **Risks**:
  - If `test1` GID or username diverges from other fixtures, group-removal assertions become invalid.
- **Study notes**: This file is mostly stable scaffolding; core behavior under test is supplementary-group mutation, not passwd field changes.

### `shadow`
- **Purpose**: Fixture for `/etc/shadow`; password-aging/auth metadata for accounts in this scenario.
- **Important symbols/config**:
  - `test1:!:@TODAY@:0:99999:7:::` uses `@TODAY@` placeholder for last-change date.
  - `!` indicates locked password for `test1`.
- **Dependencies**:
  - Requires test harness token substitution for `@TODAY@` (date-normalized fixture generation).
  - Username set must match `passwd`.
- **Integration role**: Prevents auth-aging fields from being accidental test variables while usermod group logic is exercised.
- **Risks**:
  - Placeholder substitution issues (`@TODAY@`) can cause nondeterminism or parse failures.
  - Date/time handling differences across environments may affect expected output if not normalized.
- **Study notes**: Treat `@TODAY@` as a harness-templating signal; verify where and when replacement occurs in the surrounding test runner.

