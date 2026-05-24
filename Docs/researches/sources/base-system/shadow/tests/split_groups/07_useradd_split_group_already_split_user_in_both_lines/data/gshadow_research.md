# Research: sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/data/gshadow

Source group: `group-006930-7a8b28baa54e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/data/group`

- **Purpose**: Test fixture for `/etc/group` in a split-group scenario (`MAX_MEMBERS_PER_GROUP`-style behavior), centered on group `foo`.
- **Important symbols/config**:
  - Repeated group name and GID: `foo:x:999:foo1,foo2` and `foo:x:999:foo3,foo4`.
  - Standard system groups plus test users/groups `foo1..foo4`.
- **Dependencies**: Must stay consistent with matching `gshadow`, `passwd`, and `shadow` fixtures; parsed by shadow-suite group handling code (likely `useradd` path for this case).
- **Integration role**: Provides the primary split-membership input that exercises logic for duplicate-name group lines with shared GID.
- **Risks**:
  - Tools that assume one line per group name may mis-handle `foo`.
  - Membership updates can accidentally duplicate or drop members across split lines.
- **Study notes**: Key invariant is that both `foo` lines represent one logical group (same name/GID), not two independent groups.

### `sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/data/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for the same scenario.
- **Important symbols/config**:
  - `foo:*::foo1,foo2,foo3,foo4` is **not split** even though `group` is split.
  - Locked/disabled markers present (`*`, `!`) across entries, including `foo3`/`foo4`.
- **Dependencies**: Must semantically match logical group membership in `group` for `foo`; consumed by shadow-group update routines.
- **Integration role**: Verifies behavior when `group` has split lines but `gshadow` keeps consolidated membership.
- **Risks**:
  - Drift between `group` split lines and `gshadow` combined member list.
  - Update code may rewrite one file but not the other consistently.
- **Study notes**: This asymmetry (split `group`, unsplit `gshadow`) is likely intentional and central to regression coverage.

### `sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/data/passwd`

- **Purpose**: `/etc/passwd` fixture defining account identities referenced by group membership.
- **Important symbols/config**:
  - Test accounts `foo1..foo4` with UIDs/GIDs `1000..1003`.
  - Shell/homedir differences: `foo1`/`foo2` use `/bin/false`; `foo3`/`foo4` use `/bin/sh` with home dirs.
- **Dependencies**: Group member names in `group`/`gshadow` must exist here for coherent NSS-style resolution.
- **Integration role**: Supplies account records so membership operations in test are valid and resolvable.
- **Risks**:
  - If usernames diverge from group member lists, test may fail for wrong reason.
  - Mixed shell states may introduce side effects if tests execute login-like flows (unclear from provided context).
- **Study notes**: Main relevance is identity presence and UID/GID mapping, not login behavior.

### `sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/data/shadow`

- **Purpose**: `/etc/shadow` fixture for password-aging/lock state of accounts in this test environment.
- **Important symbols/config**:
  - Most service/test accounts are locked (`*` or `!`).
  - `foo4` uses `@TODAY@` token in last-change field: `foo4:!:@TODAY@:0:99999:7:::`.
- **Dependencies**: Must align with `passwd` account set; `@TODAY@` implies test harness pre-processing/substitution.
- **Integration role**: Ensures user entries are complete for user-management operations, including date-sensitive handling.
- **Risks**:
  - If `@TODAY@` substitution fails, date parsing/assertions can break nondeterministically.
  - Inconsistent lock markers may alter command behavior under stricter validation paths.
- **Study notes**: `@TODAY@` is the key dynamic fixture element; treat it as harness-resolved, not literal file content at runtime.

