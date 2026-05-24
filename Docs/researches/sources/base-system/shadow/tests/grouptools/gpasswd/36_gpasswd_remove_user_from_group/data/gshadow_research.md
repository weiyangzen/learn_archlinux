# Research: sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/data/gshadow

Source group: `group-005881-bd93ac93e812`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/data/group`

- **Purpose**: Test fixture representing `/etc/group` input state for `gpasswd` test case `36_gpasswd_remove_user_from_group`.
- **Important symbols/configuration**:
  - Standard `name:passwd:gid:members` format.
  - `daemon:x:1:foo` gives a control case where `foo` is a member of another group.
  - `users:x:100:bin,root` is the key target group with explicit members.
  - `foo:x:1000:` defines a regular group likely tied to user `foo`.
- **Dependencies**:
  - Consumed by shadow test harness and `gpasswd` group-file parsing/writing logic.
  - Must stay semantically aligned with companion `gshadow` fixture.
- **Integration role**:
  - Provides the public group membership source that should be mutated when removing a user from a group.
  - Works with `gshadow` fixture to validate dual-file consistency after operation.
- **Risks**:
  - If updated without matching `gshadow`, test may fail for sync reasons unrelated to core remove logic.
  - Dense baseline of system groups can hide unintended diffs if assertions are too broad.
- **Study notes**:
  - Focus on how `users` membership changes post-command.
  - Verify non-target memberships (e.g., `daemon`/`foo`) remain unchanged.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/data/gshadow`

- **Purpose**: Companion fixture representing `/etc/gshadow` for the same removal test.
- **Important symbols/configuration**:
  - `name:passwd:admins:members` format.
  - `users:*:foo:bin,root` is the critical line:
    - admin list: `foo`
    - member list: `bin,root`
  - Most entries use `*` (locked group passwords); some use `x` (`crontab`, `Debian-exim`), reflecting mixed realistic states.
- **Dependencies**:
  - Parsed/rewritten by `gpasswd` secure-group handling.
  - Paired with `group` fixture to enforce consistent membership updates across both files.
- **Integration role**:
  - Validates secure membership/admin handling, not just plain `/etc/group` edits.
  - Ensures removal logic touches the `users` member field while preserving admin field unless explicitly targeted.
- **Risks**:
  - Removing from `group` but not `gshadow` (or vice versa) creates inconsistency and potential auth/tooling issues.
  - Ambiguity between admin vs member removal can cause subtle regressions if test expectations are not explicit.
- **Study notes**:
  - Check whether removed identity is from `users` member list only, and that `foo` admin status is preserved.
  - Confirm no collateral changes in unrelated entries.

