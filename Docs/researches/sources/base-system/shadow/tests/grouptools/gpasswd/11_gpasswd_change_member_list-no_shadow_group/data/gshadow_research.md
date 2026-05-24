# Research: sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/data/gshadow

Source group: `group-005789-fd19a635fd67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/data/group`

- **Purpose:** Test fixture for `/etc/group` used by the `gpasswd` grouptools case `11_gpasswd_change_member_list-no_shadow_group`.
- **Important symbols/config:**
  - Record format is `group_name:passwd_field:gid:member_list`.
  - `users:x:100:foo` is the key mutable membership case (explicit member `foo`).
  - `foo:x:1000:` exists as a normal user-private group entry.
  - Most system groups have empty member lists; `nogroup` uses high GID `65534`.
- **Dependencies:** Parsed alongside the paired `gshadow` fixture by shadow’s group-management code and the test harness for this case.
- **Integration role:** Provides the authoritative public group database state that `gpasswd` edits/validates when changing member lists.
- **Risks/edge conditions:**
  - Any mismatch with `gshadow` membership can expose sync/update bugs.
  - Presence of many baseline system groups can hide regressions if assertions only check one target group.
- **Study notes:** Focus on transitions of the `users` entry and whether updates preserve formatting/order while keeping non-target groups unchanged.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/data/gshadow`

- **Purpose:** Companion `/etc/gshadow` fixture for the same `gpasswd` test scenario.
- **Important symbols/config:**
  - Record format is `group_name:passwd_field:admin_list:member_list`.
  - `users:*::foo` mirrors the `group` file’s `users` membership.
  - `foo:*::` has no members/admins.
  - Mix of password markers (`*` and `x`) appears across entries, which exercises parser/handling paths.
- **Dependencies:** Consumed with `group` by shadow’s secure-group logic; `gpasswd` must keep both stores coherent after member-list operations.
- **Integration role:** Acts as the secure membership source that should track membership edits made through grouptools.
- **Risks/edge conditions:**
  - Divergence between `group` and `gshadow` member fields is a primary failure mode.
  - Empty admin/member fields (`::`) are significant and easy to mishandle in serialization.
- **Study notes:** Verify whether the test expects direct `gshadow` mutation, fallback behavior, or consistency repair when changing `users` members.

