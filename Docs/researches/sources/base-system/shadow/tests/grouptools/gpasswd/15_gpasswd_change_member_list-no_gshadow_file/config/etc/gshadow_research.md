# Research: sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow

Source group: `group-005803-d9c27b080f89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config/etc/group`
- **Purpose**: Fixture `group` database for a `gpasswd` test case focused on member-list changes.
- **Important symbols/config**:
  - Standard 4-field format: `group_name:passwd_placeholder:GID:member_list`.
  - `foo:x:1000:` is the key non-system test group.
  - Most groups have empty member lists, giving a clean baseline for mutation assertions.
- **Dependencies**: Read by `gpasswd`/group tooling through libc/NSS file backend; must stay consistent with `passwd` and (when present) `gshadow`.
- **Integration role**: Acts as the primary writable target when group membership is changed in the test.
- **Risks**:
  - Test-name says “no_gshadow_file” but this work item also includes a `gshadow` fixture; behavior depends on harness setup (likely deletion/absence at runtime).
  - Hardcoded Debian-style groups may reduce portability if test assumptions drift.
- **Study notes**: Track how `foo` membership is expected to change and whether updates should occur only in `group` when `gshadow` is absent.

### `sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow`
- **Purpose**: Shadow-group fixture with administrative/member metadata for groups.
- **Important symbols/config**:
  - 4-field format: `group:password:admins:members`.
  - Most entries are `*` (no usable group password).
  - `crontab:x::` and `Debian-exim:x::` are notable exceptions using `x`.
  - `foo:*::` exists but with no admins/members.
- **Dependencies**: Used by `gpasswd` when `/etc/gshadow` exists; must align group names with `group`.
- **Integration role**: Defines alternate code path for secure group metadata handling.
- **Risks**:
  - Presence conflicts with scenario naming; if not removed during test, it may change expected behavior.
  - Inconsistent `x` vs `*` password markers may hide parser/path differences unless explicitly tested.
- **Study notes**: Confirm whether harness intentionally removes this file before running assertions for the “no gshadow” path.

### `sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config/etc/passwd`
- **Purpose**: User-account fixture supporting group membership resolution.
- **Important symbols/config**:
  - Standard 7-field passwd records.
  - `foo:x:1000:1000:::/bin/false` is the likely test principal.
  - Mostly system users plus `Debian-exim`; shells are mostly non-interactive/service-safe.
- **Dependencies**: Used by account/group tools to validate user existence when editing group members.
- **Integration role**: Supplies canonical usernames that `gpasswd` may add/remove from group member lists.
- **Risks**:
  - If tests reference users not present here, failures can look like group-edit bugs.
  - Distro-specific account set may not match non-Debian defaults.
- **Study notes**: Cross-check all usernames referenced by the test script against this fixture before debugging logic failures.

### `sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config/etc/shadow`
- **Purpose**: Password-shadow fixture for account authentication state, mainly to complete realistic `/etc` test data.
- **Important symbols/config**:
  - Standard 9-field shadow entries.
  - `root` has a real hash; most system users are `*` (login disabled), `Debian-exim`/`foo` are `!` (locked).
  - Aging values are fixed and old, indicating deterministic fixture data rather than live security policy.
- **Dependencies**: Read by shadow-aware account utilities; indirectly relevant for identity/tool behavior.
- **Integration role**: Ensures user database is coherent for tools that initialize full account context during tests.
- **Risks**:
  - Embedded root hash is test-only but still sensitive-looking data; avoid reuse outside isolated fixtures.
  - Date/aging values are static and may mask time-related behavior if future tests depend on aging logic.
- **Study notes**: For this `gpasswd` scenario, `shadow` is mostly environmental scaffolding; prioritize `group`/`gshadow` interactions first.

