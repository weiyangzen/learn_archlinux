# Research: sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/data/gshadow

Source group: `group-006936-6c14b61fae8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/data/group`

- **Purpose**: Fixture for Shadow test(s) around `groupdel` behavior in a split-groups scenario. This file models `/etc/group` input state.
- **Important symbols/configuration**:
  - Standard 4-field `group` format: `name:passwd:GID:members`.
  - Mostly system groups (`root`, `daemon`, `sudo`, etc.) plus test users/groups `foo1`/`foo2`/`foo3` with GIDs `1000..1002`.
  - Password field is uniformly `x`, implying shadowed group secrets via `gshadow`.
  - No explicit duplicate group-name entries are visible in this snapshot (so any “already split” condition is likely exercised via test flow, not obvious static duplication here).
- **Dependencies**:
  - Parsed by Shadow’s group database readers/writers used by `groupdel`.
  - Coupled to matching `gshadow` entries for consistency checks.
- **Integration role**:
  - Acts as canonical pre-operation group map for the test case.
  - Provides both low GID system entries and higher GID custom groups to validate deletion logic across realistic mixed data.
- **Risks**:
  - `group`/`gshadow` drift can cause false positives/negatives in tests.
  - If split-group handling assumes duplicate-name fragments, this fixture’s lack of visible fragments may hide edge coverage unless other test artifacts drive it.
- **Study notes**:
  - Verify which target group is deleted in the test harness and whether expected output introduces/removes split fragments.
  - Check parser behavior when no member lists are populated (all trailing fields empty).

## FILE: `sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/data/gshadow`

- **Purpose**: Companion fixture modeling `/etc/gshadow` for the same `groupdel` split-group test case.
- **Important symbols/configuration**:
  - Standard 4-field `gshadow` format: `name:passwd:admins:members`.
  - Most groups use `*` (non-usable password), while `crontab` and `Debian-exim` use `x`, and `foo3` uses `!` (locked).
  - Admin/member fields are empty for all entries, simplifying focus to deletion/synchronization paths.
- **Dependencies**:
  - Must remain aligned with `group` names and ordering expectations in Shadow tooling.
  - Consumed by `groupdel` and low-level shadow-group update routines.
- **Integration role**:
  - Validates that deletion/update logic touches both group databases consistently.
  - Helps catch bugs where split-group or existing-lock-state handling differs between `group` and `gshadow`.
- **Risks**:
  - Mixed password markers (`*`, `x`, `!`) may trigger branch-specific behavior; tests can become brittle if semantics change.
  - Missing or extra entries relative to `group` would break invariants and may mask the intended split-group assertion.
- **Study notes**:
  - Confirm expected post-`groupdel` state removes the same logical group from both files.
  - Inspect whether “already split” logic in code path is keyed by duplicate-name lines, config flags, or prior metadata not shown in this fixture.

