# Research: sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/data/gshadow

Source group: `group-005761-e50d09fd99f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/data/group`

**Purpose**
- Test fixture emulating `/etc/group` input for `gpasswd` member-list mutation tests (`04_gpasswd_change_member_list`).
- Provides a mostly standard Debian-like baseline plus a custom user/group (`foo`) and a seeded membership case (`users` contains `foo`).

**Important symbols/configuration**
- Format is `group_name:passwd_placeholder:GID:member_list`.
- Key records:
  - `users:x:100:foo` is the primary precondition for “change member list” behavior.
  - `foo:x:1000:` defines a group matching the test user name.
  - Many system groups (root/daemon/etc.) provide realism and ensure tool behavior is stable in non-minimal files.
- Password field is mostly `x` (delegating secret data to gshadow semantics).

**Dependencies**
- Paired directly with sibling `data/gshadow`; test correctness depends on cross-file consistency.
- Consumed by shadow test harness + `gpasswd` logic that reads/writes group DB files.
- Indirectly depends on parser behavior for canonical colon-delimited entries and empty member lists.

**Integration role**
- Acts as the authoritative public group database state before test actions.
- Lets test verify whether `gpasswd` updates only target group membership while preserving unrelated entries/order.

**Risks**
- Drift between `group` and `gshadow` member lists can cause false failures or mask real regressions.
- Broad fixture size increases maintenance burden if expected output comparisons are strict.
- Duplicate/edge GID patterns are minimal here; may miss parser edge-case coverage.

**Study notes**
- Focus on how `users` and possibly `foo` lines change after command execution.
- Verify whether test expects stable ordering and untouched non-target groups.
- Compare with `gshadow` updates to ensure synchronization invariants are enforced.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/data/gshadow`

**Purpose**
- Companion fixture emulating `/etc/gshadow` for the same `gpasswd` member-list change test.
- Supplies secure-group metadata and member/admin lists that should stay aligned with `/etc/group`.

**Important symbols/configuration**
- Format is `group_name:passwd:admins:members`.
- Key record:
  - `users:*::foo` mirrors `/etc/group` membership precondition.
- Most groups use `*` in password field (locked/no direct group password).
- Notable exceptions: `crontab:x::` and `Debian-exim:x::` use `x`, likely intentional fixture variance to ensure non-target password tokens are preserved.

**Dependencies**
- Must remain semantically synchronized with `data/group` (especially member lists).
- Used by `gpasswd` internals that read/update gshadow alongside group.
- Depends on test harness file replacement/comparison behavior.

**Integration role**
- Validates that member-list operations are applied in secure DB as well, not only in `/etc/group`.
- Helps catch regressions where `gpasswd` updates one file but not the other.

**Risks**
- Inconsistent `group` vs `gshadow` members can produce ambiguous failures.
- Mixed password token usage (`*` vs `x`) may be fragile if tooling normalizes unexpectedly.
- Empty admin fields across entries may under-test admin-specific mutation paths.

**Study notes**
- Track whether `users` members are updated identically in both files after each operation.
- Check preservation of untouched password/admin fields, especially `crontab`/`Debian-exim`.
- If failures occur, inspect synchronization logic before parser logic.

