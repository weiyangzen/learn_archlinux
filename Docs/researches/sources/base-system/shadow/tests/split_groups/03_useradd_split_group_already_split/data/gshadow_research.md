# Research: sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/data/gshadow

Source group: `group-006916-a321b02379b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/data/group`

- **Purpose**: Baseline `/etc/group` fixture for a split-group test case where group `foo` (GID `999`) is already split across multiple lines.
- **Important symbols/configuration**:
  - `foo:x:999:foo1,foo2`
  - `foo:x:999:foo3,foo4`
  - Duplicate group name + GID across lines is the core split-group condition under test.
  - Users `foo1`..`foo4` exist as standalone groups (`GID 1000..1003`), matching common user-private-group layouts.
- **Dependencies**:
  - Must align with `passwd` user names (`foo1`..`foo4`).
  - Expected to be reconciled with `gshadow` logical membership for `foo`.
- **Integration role**: Drives `useradd` behavior validation when target group is pre-split, ensuring tools don’t incorrectly re-merge, duplicate, or corrupt membership.
- **Risks/edge cases**:
  - Parsers that assume unique group names per file line may mishandle this.
  - Membership ordering/placement across split lines can be unstable if tooling rewrites file.
- **Study notes**: This fixture specifically stresses split-group compatibility rather than generic account creation.

---

### FILE: `sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/data/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for the same split-group scenario.
- **Important symbols/configuration**:
  - `foo:*::foo1,foo2,foo3,foo4` keeps all `foo` members on one gshadow line, unlike split `/etc/group`.
  - Password/admin fields mostly empty or locked (`*`, `!`, `x`) to reflect system-style test data.
  - `foo3:!::` and `foo4:!::` show locked per-group passwords for those private groups.
- **Dependencies**:
  - Must stay semantically consistent with `group` membership for `foo`.
  - User names must exist in `passwd`.
- **Integration role**: Validates whether account/group-management logic keeps `group` and `gshadow` coherent when only `/etc/group` is physically split.
- **Risks/edge cases**:
  - Drift risk: tools may update `group` but forget synchronized `gshadow` adjustments.
  - Mixed lock markers (`*`, `!`, `x`) can expose normalization assumptions in test code.
- **Study notes**: Useful for checking whether split representation is treated as storage detail, while effective membership remains unified.

---

### FILE: `sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/data/passwd`

- **Purpose**: `/etc/passwd` fixture defining accounts referenced by group fixtures.
- **Important symbols/configuration**:
  - Accounts `foo1`..`foo4` with UIDs/GIDs `1000..1003`.
  - `foo1`/`foo2` use `/bin/false` and empty home fields; `foo3`/`foo4` use `/bin/sh` with `/home/foo3`, `/home/foo4`.
  - Includes typical system users plus `Debian-exim`.
- **Dependencies**:
  - Names must match members listed in `group`/`gshadow`.
  - Primary GIDs correspond to same-number private groups defined in `group`.
- **Integration role**: Provides identity backbone so group-splitting tests operate on valid referenced principals.
- **Risks/edge cases**:
  - Heterogeneous shells/home fields may accidentally affect tests if logic filters “login-capable” users.
  - Missing `foo` primary-group assignment confirms `foo` is supplementary membership only.
- **Study notes**: Confirms test focus is group file semantics, not UID/GID creation path.

---

### FILE: `sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/data/shadow`

- **Purpose**: `/etc/shadow` fixture aligned to passwd users, including date-sensitive tokenization.
- **Important symbols/configuration**:
  - Locked passwords for test users (`foo1`..`foo4` use `!`).
  - `foo4:!:@TODAY@:0:99999:7:::` uses `@TODAY@` placeholder, likely substituted at runtime to make assertions deterministic around creation/change date.
  - Mixed historical day counts (e.g., `12977`, `13946`) simulate realistic aging values.
- **Dependencies**:
  - Must map 1:1 to `passwd` usernames.
  - Date token handling depends on surrounding test harness preprocessing.
- **Integration role**: Ensures useradd/group operations are exercised with realistic shadow aging/lock states and dynamic “today” behavior.
- **Risks/edge cases**:
  - If `@TODAY@` substitution fails, tests may fail nondeterministically or compare raw token strings.
  - Timezone/date-boundary behavior can affect “today” expectations.
- **Study notes**: This file indicates the suite likely validates both structural edits and date-field correctness during user operations.

