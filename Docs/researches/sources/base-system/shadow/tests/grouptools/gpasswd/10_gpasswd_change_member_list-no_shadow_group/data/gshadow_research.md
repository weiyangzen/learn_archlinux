# Research: sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/data/gshadow

Source group: `group-005785-887a182eafa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/data/group`

- **Purpose**: Test fixture for `/etc/group` state used by `gpasswd` member-list change tests.
- **Important symbols/config**:
  - Standard group schema: `name:passwd:gid:members`.
  - `users:x:100:foo` is the key functional record (member list contains `foo`).
  - `foo:x:1000:` defines a separate group for user `foo`.
  - Most system groups use `x` in password field and no members.
- **Dependencies**:
  - Parsed by Shadow suite grouptools (`gpasswd`) and test harness that reads/writes flat-file group DBs.
  - Coupled to companion `gshadow` fixture for consistency checks.
- **Integration role**:
  - Provides baseline membership data before `gpasswd` modifies group members.
  - Acts as the authoritative visible membership list in classic group file.
- **Risks/edge cases**:
  - `group`/`gshadow` divergence can create ambiguous expected outcomes.
  - Ordering differences versus `gshadow` may expose order-sensitive logic in tests/tools.
  - Membership is single-entry (`foo`), so tests may miss multi-member formatting edge cases.
- **Study notes**:
  - Track how `gpasswd` updates `users` membership here versus in `gshadow`.
  - Verify whether test expects exact text match (including order) or semantic match.

### `sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/data/gshadow`

- **Purpose**: Companion fixture for `/etc/gshadow` used to validate secure-group metadata behavior during `gpasswd` member updates.
- **Important symbols/config**:
  - gshadow schema: `name:passwd:admins:members`.
  - `users:password::foo` is the critical record:
    - group password explicitly set (`password`)
    - no admins
    - member `foo`.
  - Most other groups are `*` (locked/unset password style), some `x` (`crontab`, `Debian-exim`).
- **Dependencies**:
  - Consumed by `gpasswd` logic that prefers/maintains gshadow metadata.
  - Must align with `group` file group names and member sets.
- **Integration role**:
  - Supplies privileged group metadata (password/admin/member split) for mutation and verification.
  - Enables test coverage of member-list changes when gshadow semantics are involved.
- **Risks/edge cases**:
  - Mixed password markers (`*`, `x`, literal `password`) can trigger branch-specific behavior.
  - Record order differs from `group` (notably `users` placement), which can break brittle assertions.
  - If test scenario assumes missing shadow-group data, this fixture’s presence means that assumption must come from runtime setup, not this file alone.
- **Study notes**:
  - Compare post-operation `users` line in both files to confirm synchronization rules.
  - Check whether `gpasswd` preserves non-target group password markers and ordering.

