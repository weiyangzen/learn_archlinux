# Research: sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config/etc/gshadow

Source group: `group-006103-394ba7a4319d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config/etc/group`
- **Purpose**: Seed `/etc/group` fixture for `groupadd` test case `24_groupadd_2_groups`; defines initial group namespace and GID map before test actions.
- **Important symbols/config**:
  - Standard `name:passwd:GID:members` format.
  - Mostly system groups with low/static GIDs, plus `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`.
  - Group password field is `x` (delegates secure group data to `gshadow`).
- **Dependencies**: Parsed by shadow suite tooling (`groupadd` path) and expected to align with `gshadow`; implicitly relies on file-based NSS semantics.
- **Integration role**: Baseline state used to verify adding two groups does not collide with existing names/GIDs and preserves existing entries.
- **Risks**:
  - Test brittleness if expected GID allocation policy differs across build/runtime configs.
  - Any mismatch with `gshadow` can cause failures unrelated to target behavior.
- **Study notes**: Track post-test diffs for appended groups, GID selection, and unchanged preexisting records.

## `sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config/etc/gshadow`
- **Purpose**: Companion secure-group fixture for `/etc/group`; required for consistent group DB behavior in shadow tools.
- **Important symbols/config**:
  - `name:passwd:admins:members` format.
  - Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`.
  - Empty admin/member lists throughout.
- **Dependencies**: Must stay one-to-one with `group` group names; consumed by shadow-aware group utilities.
- **Integration role**: Ensures `groupadd` updates both group databases coherently when creating new groups.
- **Risks**:
  - `group`/`gshadow` drift is a common failure mode.
  - Mixed `*` vs `x` password markers may hide assumptions in parser/validation logic.
- **Study notes**: Verify new groups are added here as well, with expected default gshadow password marker and empty admin/member fields.

## `sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config/etc/passwd`
- **Purpose**: User-account fixture providing stable UID/GID universe during group-focused testing.
- **Important symbols/config**:
  - `name:passwd:UID:GID:GECOS:home:shell`.
  - System users mapped to existing groups; includes `nobody` (`65534`) and `Debian-exim` (`102`).
  - Non-login shells for service users (e.g., `/bin/false`).
- **Dependencies**: Consistency with `/etc/group` for primary GIDs; used by tools that validate group ownership context.
- **Integration role**: Control data to confirm `groupadd` behavior is isolated to group files, not user account files.
- **Risks**:
  - If test harness accidentally rewrites passwd, false positives/negatives can occur.
  - Distribution-specific account set may not generalize beyond this fixture.
- **Study notes**: Expect no passwd changes in this scenario; diff should remain clean.

## `sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `passwd`; keeps authentication DB complete for realistic shadow-tool execution.
- **Important symbols/config**:
  - `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an explicit hash; most system accounts use `*` (locked), `Debian-exim` uses `!`.
  - Aging values are static (`min=0`, `max=99999`, `warn=7` for listed accounts).
- **Dependencies**: Must align with `/etc/passwd` usernames; read by shadow utilities even in non-auth tests.
- **Integration role**: Environmental completeness so group tests run without account DB integrity errors.
- **Risks**:
  - Legacy hash style in fixture can trigger policy/tooling warnings in stricter environments.
  - Any passwd/shadow name mismatch can break setup before group logic is exercised.
- **Study notes**: For this work item, shadow should remain unchanged; include it in regression diff checks to ensure isolation.

