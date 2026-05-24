# Research: sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/config/etc/login.defs

Source group: `group-006130-06427b787dc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Group database fixture for `groupdel` test case `04_groupdel_delete_group_error_busy_group`.
- **Important symbols/config**:
  - `foo:x:1000:` is the target group likely being deleted in this case.
  - Broad set of standard system groups provides realistic baseline parsing conditions.
- **Dependencies**:
  - Must align with `passwd` GIDs and `gshadow` group entries.
  - Critical linkage: user `bar` in `passwd` has primary GID `1000`, matching `foo`.
- **Integration role**:
  - Drives the “busy group” condition: deletion should fail if group is in use as a primary group.
- **Risks**:
  - If `foo` GID or `bar` primary GID drifts, test no longer validates busy-group failure path.
  - Missing synchronization with `gshadow` could shift failure mode to consistency errors.
- **Study notes**:
  - Core assertion to verify in surrounding test logic: `groupdel foo` returns error and keeps `foo` entry intact.

### `config/etc/gshadow`
- **Purpose**: Shadow group fixture paired with `group` for consistency checks during group operations.
- **Important symbols/config**:
  - `foo:*::` mirrors `group` entry for `foo`.
  - Most groups use locked passwords (`*`), with some `x` entries (`crontab`, `Debian-exim`) as fixture variation.
- **Dependencies**:
  - One-to-one name alignment with `/etc/group` is expected by shadow tools.
- **Integration role**:
  - Ensures `groupdel` path is exercised under normal dual-file (`group` + `gshadow`) conditions, not degraded fallback behavior.
- **Risks**:
  - Name mismatch between `group`/`gshadow` can cause different error paths and invalidate test intent.
- **Study notes**:
  - For this case, `foo` has no listed admins/members in `gshadow`; “busy” status should come from `passwd` primary GID usage.

### `config/etc/login.defs`
- **Purpose**: Baseline shadow suite configuration fixture loaded by account/group tools.
- **Important symbols/config**:
  - `GID_MIN 100` / `GID_MAX 60000` define default group allocation range.
  - `USERGROUPS_ENAB yes` influences user/group lifecycle behavior in related tools.
  - Many legacy/PAM comments retained; file is largely stock Debian-style config.
- **Dependencies**:
  - Parsed by shadow utilities at runtime; not the primary determinant of this specific busy-group error.
- **Integration role**:
  - Stabilizes tool behavior by providing expected config presence during tests.
- **Risks**:
  - Overly broad default config can hide which settings actually matter for a given test.
  - Future parser/behavior changes in shadow could make currently “irrelevant” keys impactful.
- **Study notes**:
  - In this scenario, failure condition should remain tied to group usage in `passwd`, not `login.defs` policy knobs.

### `config/etc/passwd`
- **Purpose**: User account fixture; key source for primary-group occupancy.
- **Important symbols/config**:
  - `bar:x:1000:1000::/nonexistent:/bin/sh` is decisive: UID 1000, primary GID 1000.
  - Group `foo` in `group` also has GID 1000.
- **Dependencies**:
  - Must stay consistent with `group` (`foo` exists with GID 1000) and `shadow` (`bar` entry exists).
- **Integration role**:
  - Creates the “group is busy” precondition for `groupdel foo` by assigning it as a user’s primary group.
- **Risks**:
  - If `bar` is removed/changed to another GID, deletion may succeed and break expected negative test.
- **Study notes**:
  - This is the highest-signal file for understanding why deletion should fail in this fixture set.

### `config/etc/shadow`
- **Purpose**: Shadow password fixture corresponding to `passwd` users.
- **Important symbols/config**:
  - Includes `bar:*:...` entry matching `passwd`.
  - Uses locked/disabled markers (`*`, `!`) for non-login test accounts.
- **Dependencies**:
  - Username alignment with `passwd` is required for account DB consistency during tool execution.
- **Integration role**:
  - Supports a realistic account database so failure originates from group-busy logic, not broken auth metadata.
- **Risks**:
  - Inconsistent user lists with `passwd` can trigger unrelated validation errors.
  - Contains a real-looking hash for `root`; acceptable in fixture context but worth tracking for policy/compliance scans.
- **Study notes**:
  - Not the driver of busy-group semantics directly, but necessary to keep fixture environment coherent for shadow tools.

