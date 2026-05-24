# Research: sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/data/gshadow

Source group: `group-005877-69cf9a65e202`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/data/group`

### Purpose
Test fixture for `/etc/group` used by the `gpasswd` test case `35_gpasswd_remove_user_from_group`, likely validating member removal behavior.

### Important symbols / configuration
- Format: `group_name:password_placeholder:GID:member_list`.
- Key membership-bearing entries:
  - `daemon:x:1:foo` (user `foo` is member; likely removal target).
  - `users:x:100:root` (control entry to ensure unrelated groups remain unchanged).
- Includes many standard system groups plus custom `foo:x:1000:` group with no members.

### Dependencies
- Paired with matching `data/gshadow`; test correctness relies on both files being synchronized.
- Consumed by shadow test harness for `gpasswd` group membership mutation.

### Integration role
- Provides deterministic initial state before running the remove-user operation.
- Lets test assert that only intended group member lists are edited.

### Risks
- If `group` and `gshadow` memberships diverge, test may fail for the wrong reason (fixture inconsistency vs `gpasswd` bug).
- Broad fixture content may hide minimal intent; maintainers might misread which line is under test.

### Study notes
- Focus on `daemon` line as primary mutation point.
- Compare pre/post fixture snapshots to ensure only target membership changes.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/data/gshadow`

### Purpose
Companion `/etc/gshadow` fixture for the same `gpasswd` removal test, validating secure group database updates alongside `/etc/group`.

### Important symbols / configuration
- Format: `group_name:encrypted_password:admins:members`.
- Membership mirrors `group` fixture:
  - `daemon:*::foo`
  - `users:*::root`
- Password/admin fields mostly unset or locked (`*`, `x`, empty admin list), emphasizing membership behavior over auth/admin paths.

### Dependencies
- Must stay aligned with `data/group` for same group names and member lists.
- Used by shadow tools that update both group databases atomically/consistently.

### Integration role
- Ensures `gpasswd` test covers dual-file update semantics, not just `/etc/group` text editing.
- Supports regression detection for stale-member artifacts in gshadow.

### Risks
- Any mismatch with `group` fixture can produce ambiguous failures.
- Mixed password markers (`*` vs `x`) may introduce accidental behavioral differences if parser logic changes.

### Study notes
- Verify post-test that `foo` is removed from `daemon` in both files.
- Confirm unrelated entries (e.g., `users`) remain untouched to detect overbroad rewrites.

