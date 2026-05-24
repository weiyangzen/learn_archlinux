# Research: sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/data/gshadow

Source group: `group-005972-07084c46d74a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/data/gshadow`

### Purpose
Static `gshadow` fixture for a `gpasswd` test case named `remove_user_from_group-not_group_member`.  
It provides a controlled group-shadow database where target group entries exist but no members are listed, so removing a non-member can be validated.

### Important Symbols / Configuration
- Format is standard `gshadow`: `group:password:admins:members`.
- Most groups use `*` in password field (locked/no direct group password use).
- `crontab` and `Debian-exim` use `x` (shadowed password indicator style fixture choice).
- Key test-relevant entry:
  - `foo:*::`
  - No admins, no members.
- All listed groups have empty admin/member fields (`::`), creating a “no explicit membership” baseline.

### Dependencies
- Consumed by the shadow test harness under `tests/grouptools/gpasswd/...`.
- Interacts with corresponding test `group`/user fixture files (not shown here) and `gpasswd` behavior.
- Relies on parser compatibility with `gshadow` syntax and newline-delimited entries.

### Integration Role
- Acts as input state for the specific negative-path scenario:
  - attempt to remove a user from a group where that user is not listed as a member.
- Ensures deterministic behavior by avoiding incidental memberships across all groups.

### Risks / Edge Cases
- If paired `group` fixture is inconsistent with this `gshadow`, test behavior may drift.
- Presence of many unrelated system groups may hide unintended coupling if test code iterates globally.
- Mixed password markers (`*` vs `x`) could matter if logic under test inspects password field semantics.

### Study Notes
- Focus verification on how `gpasswd` reports/remains idempotent when membership is absent.
- Confirm expected exit code and message for “not a group member” path.
- Check whether tool updates both `group` and `gshadow` or only one file on no-op removals.

