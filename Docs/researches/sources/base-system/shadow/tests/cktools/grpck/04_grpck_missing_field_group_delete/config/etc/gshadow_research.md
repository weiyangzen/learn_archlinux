# Research: sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/config/etc/gshadow

Source group: `group-004849-d4892cb8e3c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/config/etc/group`

- **Purpose**: Primary malformed-input fixture for `grpck`; all standard groups are valid except the last entry `foo:x`, which is missing required trailing fields.
- **Important symbols/config**:
  - Normal format should be `name:passwd:gid:members`.
  - `foo:x` has only 2 fields (missing at least `gid`, and effectively member list).
  - Most other entries look like baseline Debian-style system groups.
- **Dependencies**:
  - Must be checked against `etc/gshadow` for group-name parity.
  - Impacts `etc/passwd` because users reference groups by numeric GID.
- **Integration role**:
  - This file is the trigger condition for the test case named `missing_field_group_delete`; it likely validates that `grpck` detects/removes invalid group records.
- **Risks**:
  - Deleting/fixing `foo` can leave unresolved user primary GID mappings if no valid replacement group exists.
- **Study notes**:
  - Focus on parser behavior for under-fielded lines and whether repair mode deletes or prompts.
  - Verify whether final colon omission vs missing numeric GID is treated identically.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/config/etc/gshadow`

- **Purpose**: Companion shadow-group database used to validate cross-file consistency during `grpck`.
- **Important symbols/config**:
  - Includes `foo:*::` (syntactically complete for gshadow format).
  - Uses `*` for most locked group passwords; some entries (`crontab`, `Debian-exim`) use `x`.
- **Dependencies**:
  - Name alignment with `etc/group` is required.
  - If `foo` is removed from `group`, corresponding `gshadow` entry should also be reconciled.
- **Integration role**:
  - Lets the test verify whether `grpck` cleanup handles both `group` and `gshadow`, not just one file.
- **Risks**:
  - Partial repair (only one file edited) would create post-check inconsistency.
- **Study notes**:
  - Confirm expected behavior for stale gshadow entries after group deletion.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/config/etc/passwd`

- **Purpose**: User account fixture providing GID references that may conflict with malformed group data.
- **Important symbols/config**:
  - User `foo:x:1000:1000:::/bin/false` references primary GID `1000`.
  - No valid `gid=1000` entry exists in provided `group` (because `foo` line is malformed and lacks GID).
- **Dependencies**:
  - Depends on `group` for numeric GID resolution.
  - `shadow` must contain matching account names.
- **Integration role**:
  - Introduces a realistic downstream impact of deleting/breaking a group entry.
- **Risks**:
  - After cleanup, `foo` user may have unresolved primary group mapping (numeric-only fallback or warning paths).
- **Study notes**:
  - Check whether this test is strictly group-file validation or also asserts warnings about passwd/group referential integrity.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/config/etc/shadow`

- **Purpose**: Password-shadow fixture to keep account database structurally complete for the test environment.
- **Important symbols/config**:
  - Contains matching user entries including `foo:!:` (locked password).
  - Standard aging fields are populated consistently.
- **Dependencies**:
  - Must remain name-aligned with `passwd`; not directly used for group parsing.
- **Integration role**:
  - Stabilizes the fixture so failures isolate to group/gshadow logic rather than missing account metadata.
- **Risks**:
  - Low direct risk for this specific group-field test; mostly environmental support.
- **Study notes**:
  - Treat as control data; likely not the mutation target in this case.

