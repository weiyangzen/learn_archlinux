# Research: sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/gshadow

Source group: `group-004868-13b9cfbd3986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/group)
- **Purpose**: Baseline `group(5)` dataset for a `grpck` test case; provides structurally valid group entries to contrast with malformed `gshadow`.
- **Important symbols/config**: Standard format `name:passwd:GID:members`; almost all entries have empty member lists. Includes system groups plus `foo:x:1000:`.
- **Dependencies**: Must align with `gshadow` by group name; GIDs should match primary GIDs referenced in `passwd`.
- **Integration role**: Serves as the “good” side of group metadata while test focuses on `gshadow` field-shape error.
- **Risks**: If names diverge from `gshadow`, test could fail for the wrong reason (name mismatch instead of missing field).
- **Study notes**: `foo` exists here with a valid 4-field entry, which helps isolate defect to `gshadow` formatting.

### [sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/gshadow)
- **Purpose**: Primary fault-injection file for this test (`11_grpck_missing_field_gshadow_local`).
- **Important symbols/config**: `gshadow(5)` expects 4 fields: `name:passwd:admins:members`. Most lines are valid (`root:*::`, etc.).
- **Key anomaly**: `foo:*:` has only 3 fields (missing final members field), unlike the others with `::`.
- **Dependencies**: Cross-checked by `grpck` against `group`; `foo` exists in both files, so error scope is field count, not missing entity.
- **Integration role**: Drives expected `grpck` diagnostic path for malformed local `gshadow` line.
- **Risks**: Parser behavior around trailing delimiters can vary; this case verifies strict field-count handling.

### [sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/passwd)
- **Purpose**: Supporting account database so `grpck`/NSS checks run in realistic local-user context.
- **Important symbols/config**: Standard `passwd(5)` records; includes system users and `foo:x:1000:1000:::/bin/false`.
- **Dependencies**: Primary GIDs map into `group` (`foo` user -> GID 1000 -> group `foo`).
- **Integration role**: Ensures group consistency checks are not blocked by unrelated missing user/group references.
- **Risks**: Sparse gecos/home/shell fields for some users are intentional test minimalism but could mask non-target warnings in stricter environments.
- **Study notes**: Presence of `foo` here reinforces that only `gshadow` formatting should trigger the targeted failure.

### [sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config/etc/shadow)
- **Purpose**: Companion `shadow(5)` file to keep account state coherent during local checks.
- **Important symbols/config**: Mix of hashed (`root`), locked (`!`), and disabled (`*`) password markers; aging fields populated.
- **Dependencies**: Usernames correspond to `passwd` entries, including `foo`.
- **Integration role**: Stabilizes environment so test remains focused on group/gshadow consistency logic.
- **Risks**: Non-target auth-state differences (`*` vs `!`) are irrelevant here but could matter if reused in broader auth tests.
- **Study notes**: No obvious structural defects; this file functions as valid background data for the `grpck` scenario.

