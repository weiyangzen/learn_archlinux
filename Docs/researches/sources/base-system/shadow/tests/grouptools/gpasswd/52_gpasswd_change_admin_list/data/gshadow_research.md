# Research: sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/data/gshadow

Source group: `group-005945-3d96f7e092eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/data/gshadow`

- **Purpose**
  - Test fixture for `gpasswd` behavior when changing a group’s admin list.
  - Provides a realistic `gshadow` snapshot with many untouched groups plus a targeted case.

- **Important symbols / configuration**
  - `gshadow` record format is `group:password:admins:members`.
  - Key target-looking entry: `users:*:foo:root`
    - `users` group
    - password field `*` (no group password login)
    - admin list `foo`
    - members `root`
  - Related supporting entry: `foo:*::` (ensures `foo` exists as a group name in fixture data).
  - Most groups are `*::` (no admins, no members); a few use `x` (e.g., `crontab`, `Debian-exim`), useful for regression coverage of mixed password-field values.

- **Dependencies**
  - Consumed by the shadow test harness under `tests/grouptools/gpasswd/...`.
  - Semantics depend on `gpasswd`/`libmisc` parsing of `gshadow` fields.

- **Integration role**
  - Baseline input for test case `52_gpasswd_change_admin_list`; likely compared against expected post-command state to verify only intended admin-list mutation occurs.
  - Also checks that unrelated entries remain unchanged.

- **Risks / edge cases**
  - Ambiguity if tests assume specific handling of `*` vs `x` in password field.
  - Name overlap risk: `foo` appears as both an admin identifier and a group entry; parser/test logic must treat fields contextually.
  - Fixture drift risk: if upstream defaults for system groups change, brittle line-by-line assertions may fail.

- **Study notes**
  - Focus review on diffs to `users` line before/after the test action.
  - Confirm whether the test validates:
    1. admin replacement vs append semantics,
    2. preservation of `members` (`root`),
    3. no modifications to non-target groups.

