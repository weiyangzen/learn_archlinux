# Research: sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/data/shadow

Source group: `group-007513-ebccfb66981e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/data/group`

- **Purpose**: Fixture for `/etc/group` state in a `userdel` test case where the test name indicates no `gshadow` file is present.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) create a realistic baseline.
  - `foo2:x:1001:` is the key test group: same numeric ID/name pattern as a user-private group.
  - Group password field is uniformly `x`, implying shadowed group passwords would normally be in `gshadow` (but intentionally absent in this scenario).
- **Dependencies**: Paired with `data/passwd` and `data/shadow`; consumed by shadow-utils test harness for account/group deletion behavior.
- **Integration role**: Provides group DB input to validate whether `userdel` correctly handles user-group cleanup without relying on `gshadow`.
- **Risks**:
  - Test assumptions depend on exact UID/GID/name alignment (`foo2` user and group).
  - If parser behavior changes for missing `gshadow`, this fixture may expose regressions or produce false negatives.
- **Study notes**:
  - Confirm expected post-delete state removes `foo2` group only when policy allows deleting user-private groups.
  - Check whether any shared membership edge cases are intentionally excluded here (group member list is empty).

### FILE: `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/data/passwd`

- **Purpose**: Fixture for `/etc/passwd` entries used by the same `userdel` scenario.
- **Important symbols/configuration**:
  - Target account: `foo2:x:1001:1001:::/bin/false`.
  - `foo2` has UID/GID `1001`, mapping to group `foo2` in `group` file.
  - Empty GECOS and home directory fields for `foo2` reduce side effects (no real home-path cleanup semantics from this fixture alone).
  - Mix of system/service users models realistic baseline account DB.
- **Dependencies**: Must stay consistent with `group` (GID mapping) and `shadow` (password/lock record).
- **Integration role**: Defines deletion candidate and surrounding users so `userdel` behavior can be tested against nontrivial passwd content.
- **Risks**:
  - Empty home field may exercise less-common parser paths; behavior could differ across implementations.
  - Changing UID/GID or name consistency breaks the user-private-group deletion premise.
- **Study notes**:
  - Verify whether test expects only account removal or both account+group removal.
  - Check if the harness invokes flags like `-f`/`-r`; fixture alone does not reveal that.

### FILE: `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/data/shadow`

- **Purpose**: Fixture for `/etc/shadow` credential/aging metadata corresponding to `passwd`.
- **Important symbols/configuration**:
  - `foo2:!:12977:0:99999:7:::` indicates locked password (`!`) and standard aging fields.
  - Most service accounts use `*`; root has a real hash (`$1$...`), preserving realistic mixed states.
  - Field structure matches classic 9-column shadow format needed by parsers.
- **Dependencies**: Entry names must align with `passwd`; this file is complementary to account deletion checks.
- **Integration role**: Ensures `userdel` updates/removes credential records for deleted users even when `gshadow` is missing.
- **Risks**:
  - Aging field values are static and legacy-like; parser strictness changes could affect test stability.
  - Root hash algorithm (`$1$`, MD5-crypt) is old but likely irrelevant unless auth-policy validation is introduced.
- **Study notes**:
  - Confirm expected result includes removal of `foo2` from shadow.
  - Since `gshadow` is absent by design, validate that shadow updates still succeed independently of group-shadow handling.

