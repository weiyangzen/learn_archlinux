# Research: sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/data/group

Source group: `group-005797-aee0171a6b92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/data/group`

**Purpose**
- Test fixture representing a baseline `/etc/group` file for the `gpasswd` test case `change_member_list-no_gshadow_file`.
- Simulates a system where group metadata exists in `group`, but `gshadow` is absent.

**Important symbols / configuration**
- Uses standard group-file schema: `group_name:password_field:gid:member_list`.
- `password_field` is `x` for all entries (shadow-style placeholder).
- Most entries have empty member lists, including target-like non-system group `foo:x:1000:`.
- Includes typical low-GID system groups plus higher IDs (`users:100`, `crontab:101`, `Debian-exim:102`, `foo:1000`).

**Dependencies**
- Consumed by shadow test harness for `gpasswd` behavior validation.
- Behavioral dependency: `gpasswd` code paths when `/etc/gshadow` is missing and only `/etc/group` is authoritative.

**Integration role**
- Serves as input state for mutation tests of member-list changes.
- Likely compared against post-operation output to verify that only intended group/member fields change and unrelated entries remain intact.

**Risks / edge cases**
- Test may implicitly depend on exact ordering/content of groups; changes to fixture lines can cause brittle failures.
- Empty member lists across all groups reduce coverage for merge/update behavior with pre-existing members.
- Assumes parser compatibility with Debian-like group naming/content.

**Study notes**
- Focus review on how `foo` (or whichever target group test command edits) changes before/after execution.
- Check whether absence of `gshadow` triggers fallback logic, warning paths, or file-creation behavior.
- Verify invariants: GIDs unchanged, non-target lines untouched, format preserved.

