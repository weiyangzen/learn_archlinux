# Research: sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/data/gshadow

Source group: `group-005769-5f8ed8277ab0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/data/group`

**Purpose**
- Fixture for `/etc/group` state in `gpasswd` test case `06_gpasswd_change_member_list`.
- Provides a realistic Debian-like baseline plus target test groups.

**Important symbols / configuration**
- Standard `/etc/group` format: `group_name:passwd_field:gid:member_list`.
- `users:x:100:root,daemon` is the key pre-populated member list.
- `foo:x:1000:` is an empty custom group likely used as a mutation target.
- Most system groups have empty member lists, establishing noise/realism around the tested entries.

**Dependencies**
- Must align with companion `gshadow` fixture for the same group names and member lists.
- Consumed by shadow test harness for `gpasswd` member-list modification behavior.

**Integration role**
- Acts as input snapshot before `gpasswd` runs; test likely verifies post-command edits to membership fields.
- Provides both system and non-system groups to ensure change logic is scoped correctly.

**Risks**
- Any mismatch with `gshadow` (especially `users`/`foo`) can cause false failures unrelated to the specific behavior under test.
- Hardcoded GIDs and distro-specific group set may reduce portability if parser expectations differ.

**Study notes**
- Track member-list synchronization specifically on `users` and `foo`.
- Watch for whether test expects append/replace/remove semantics on comma-separated members.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow` corresponding to the same test scenario.
- Supplies authoritative secure-group metadata for `gpasswd` operations.

**Important symbols / configuration**
- `/etc/gshadow` format: `group_name:passwd_field:admin_list:member_list`.
- `users:*::root,daemon` mirrors `/etc/group` membership and is central for sync checks.
- `foo:*::` is empty, matching `group`.
- `crontab:x::` and `Debian-exim:x::` differ from most `*` password fields, giving value diversity in parser inputs.

**Dependencies**
- Must remain consistent with `data/group` for names and member lists.
- Read/written by `gpasswd` path under test; consistency is critical for expected outcomes.

**Integration role**
- Validates that member-list updates are reflected in shadow-side group metadata, not only in `/etc/group`.
- Helps ensure tool behavior across both legacy/public and secure group databases.

**Risks**
- Desynchronization between `group` and `gshadow` can mask real logic regressions or produce misleading test failures.
- Special password-field variants (`*` vs `x`) may trigger edge parsing paths if code changes.

**Study notes**
- Compare before/after membership fields in both files for the same group.
- Confirm test intent around member list only (admins field is empty throughout here).

