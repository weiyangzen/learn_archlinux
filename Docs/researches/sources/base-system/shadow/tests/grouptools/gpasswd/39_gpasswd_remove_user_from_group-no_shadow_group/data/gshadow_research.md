# Research: sources/base-system/shadow/tests/grouptools/gpasswd/39_gpasswd_remove_user_from_group-no_shadow_group/data/gshadow

Source group: `group-005893-8e37a13c619e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/39_gpasswd_remove_user_from_group-no_shadow_group/data/group`
- **Purpose**: Test fixture representing an `/etc/group` file for `gpasswd` behavior in case `39_gpasswd_remove_user_from_group-no_shadow_group`.
- **Important symbols/configuration**:
  - Format is `group_name:passwd_field:gid:member_list`.
  - `users:x:100:root` is the key human-membership entry likely relevant to add/remove-member logic.
  - `daemon:x:1:foo` and `foo:x:1000:` provide additional non-empty/empty membership examples.
  - Mostly standard system groups are present, making parser behavior closer to real-world data.
- **Dependencies**:
  - Consumed by Shadow test harness and `gpasswd` group parsing/updating logic.
  - Must stay structurally consistent with paired `gshadow` fixture for sync-sensitive tests.
- **Integration role**:
  - Acts as the primary source of group membership and GID mapping during the test.
  - Works with sibling `gshadow` fixture to validate whether membership edits propagate or fail correctly.
- **Risks**:
  - Any accidental desync with `gshadow` (members/admins) can change test meaning.
  - Parser assumptions about ordering could fail; ordering here is mostly canonical but not guaranteed semantically.
- **Study notes**:
  - Focus review on `users` and `daemon` entries when tracing remove-member behavior.
  - Filename suggests a “no shadow group” scenario; confirm in test driver which target group/user is actually exercised.

### `sources/base-system/shadow/tests/grouptools/gpasswd/39_gpasswd_remove_user_from_group-no_shadow_group/data/gshadow`
- **Purpose**: Companion fixture representing `/etc/gshadow` state for the same `gpasswd` test case.
- **Important symbols/configuration**:
  - Format is `group_name:passwd_field:admins:members`.
  - `users:x::root` mirrors group membership from `group` file.
  - `daemon:*::foo` mirrors another non-empty member case.
  - Mix of `*` and `x` in password field is intentional fixture data and may exercise branch handling.
- **Dependencies**:
  - Parsed by Shadow’s gshadow handling code; coupled with `/etc/group` fixture semantics.
  - Used by test harness assertions around membership removal and shadow/non-shadow consistency.
- **Integration role**:
  - Provides shadow-group authority for admins/members where `gpasswd` may read/write.
  - Validates that operations touching `/etc/group` also respect or handle `/etc/gshadow` entries.
- **Risks**:
  - Member mismatch vs `group` file can cause false failures unrelated to target behavior.
  - Password-field token handling (`*` vs `x`) can trigger different code paths; fragile if parser logic changes.
- **Study notes**:
  - Compare `users` and `daemon` rows against `group` fixture first when debugging.
  - Check whether the test expects missing shadow entry for a specific target group despite this baseline including many standard entries.

