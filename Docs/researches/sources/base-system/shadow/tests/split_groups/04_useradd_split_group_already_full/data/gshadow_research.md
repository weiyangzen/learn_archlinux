# Research: sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/data/gshadow

Source group: `group-006920-bb163f8d8c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/data/group`
- **Purpose**: Test fixture for `/etc/group` in a split-group scenario where group `foo` is already split across multiple lines with the same GID (`999`).
- **Important symbols/config**:
  - Repeated `foo:x:999:` entries:
    - `foo1,foo2`
    - `foo3,foo4`
  - This models NSS “split group” representation in `group` (same name/GID, partitioned member list).
- **Dependencies**:
  - Must align with `gshadow` group names and membership intent.
  - Usernames must exist in `passwd` (`foo1`..`foo4`).
- **Integration role**: Primary input for `useradd`/group update logic under split-group limits; validates whether tooling appends/splits correctly when existing entries are “full.”
- **Risks/edge cases**:
  - Duplicate group-name records can be mishandled by parsers expecting uniqueness.
  - Divergence from `gshadow` format (split vs unsplit) can expose sync bugs.
- **Study notes**: Compare resulting post-test `group` ordering and whether a new `foo` segment is created vs existing segments modified.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for the same split-group test.
- **Important symbols/config**:
  - `foo:*::foo1,foo2,foo3,foo4` is **not split** (single record), unlike `group`.
  - Password/admin/member fields are present in canonical gshadow format.
  - `foo3:!::` and `foo4:!::` indicate locked group passwords for those group entries.
- **Dependencies**:
  - Must remain semantically consistent with `group` membership.
  - Group names should match `group` file exactly for shadow utilities.
- **Integration role**: Exercises reconciliation behavior when `group` is split but `gshadow` is consolidated.
- **Risks/edge cases**:
  - Tooling may update `group` but forget synchronized `gshadow` member changes.
  - Non-split `gshadow` may hide split-capacity assumptions in code paths.
- **Study notes**: Verify whether test expects `gshadow` to stay consolidated or be rewritten after `useradd`.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/data/passwd`
- **Purpose**: Baseline `/etc/passwd` accounts used by the split-group test.
- **Important symbols/config**:
  - Contains `foo1`..`foo4` accounts with UIDs/GIDs `1000`..`1003`.
  - Mixed shells/homes (`/bin/false` for `foo1`,`foo2`; `/bin/sh` with homes for `foo3`,`foo4`) broadens realism.
  - System accounts are included to resemble real distro passwd state.
- **Dependencies**:
  - Usernames referenced in `group`/`gshadow` must exist here.
  - Corresponding password state should exist in `shadow`.
- **Integration role**: Identity source for membership validation; ensures group-member names are resolvable principals.
- **Risks/edge cases**:
  - If test mutates users, inconsistent UID/GID or missing rows can cause false negatives unrelated to split logic.
- **Study notes**: Focus on whether test adds a new user and then updates `foo` membership without breaking existing entries.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/data/shadow`
- **Purpose**: `/etc/shadow` fixture matching passwd accounts and password-aging metadata.
- **Important symbols/config**:
  - Locked passwords (`!`) for `foo1`..`foo4`.
  - `foo4` uses `@TODAY@` token in last-change field, indicating templated/date-substituted test data.
  - Standard aging fields (`0:99999:7`) retained across entries.
- **Dependencies**:
  - Must map 1:1 with usernames in `passwd`.
  - `@TODAY@` requires test harness preprocessing/substitution.
- **Integration role**: Supports account creation/update flows where shadow state is validated alongside group updates.
- **Risks/edge cases**:
  - Unexpanded `@TODAY@` can break parsers or make tests flaky.
  - Date-sensitive substitutions can cause nondeterminism if harness behavior changes.
- **Study notes**: Confirm harness token expansion order and whether split-group test assertions are isolated from shadow date-field variance.

