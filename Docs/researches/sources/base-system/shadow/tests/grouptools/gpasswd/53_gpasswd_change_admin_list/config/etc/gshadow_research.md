# Research: sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/config/etc/gshadow

Source group: `group-005947-4681d425da8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- Purpose: Baseline public group database fixture for `gpasswd` test `53_gpasswd_change_admin_list`.
- Important symbols/configuration: Standard system groups plus `users:x:100:root` and `foo:x:1000:`. Group format is `name:passwd_placeholder:gid:members`.
- Dependencies: Must stay name/GID-consistent with `passwd` (primary groups) and `gshadow` (admin/member metadata for same group names).
- Integration role: Likely the non-secret side of group state before/after `gpasswd` mutates admin lists in `gshadow` (and possibly membership fields here).
- Risks: Drift vs `gshadow` can cause ambiguous test failures; unusual entries or missing groups can change parser/validation behavior.
- Study notes: `users` is the key target candidate because it has explicit member `root` here while admin list is defined separately in `gshadow`.

## `config/etc/gshadow`
- Purpose: Secure group database fixture carrying group passwords, admin list, and member list.
- Important symbols/configuration: `users:*:foo,bin:root` is the key record. Field format is `name:passwd:admins:members`.
- Dependencies: Must align with `group` by group names; admin/member users should exist in `passwd` (`foo`, `bin`, `root` do).
- Integration role: Primary file for `gpasswd` “change admin list” behavior; this is where admin changes should be reflected.
- Risks: Inconsistency with `group` members or nonexistent admin accounts can trigger tool-specific edge paths instead of intended test logic.
- Study notes: The explicit initial admin set (`foo,bin`) gives a clear precondition for asserting admin-list mutation semantics.

## `config/etc/passwd`
- Purpose: User account fixture backing identity lookups used by group tools.
- Important symbols/configuration: Includes `root` (UID 0), `bin` (UID/GID 2), and test user `foo:x:1000:1000:::/bin/false`.
- Dependencies: Usernames referenced by `group`/`gshadow` must exist here for deterministic validation.
- Integration role: Supports `gpasswd` checks for valid principals when setting admins/members.
- Risks: If referenced principals are missing or shells/UIDs imply special handling, test behavior may diverge from targeted admin-list path.
- Study notes: `foo` exists as a real account but non-login shell, useful for functional admin-list tests without interactive login assumptions.

## `config/etc/shadow`
- Purpose: Password-aging/auth fixture paired with `passwd`; mostly incidental for group-admin tests.
- Important symbols/configuration: `root` has a hash; many system users are `*` (disabled), and `foo`/`Debian-exim` are `!` (locked).
- Dependencies: Entry names must match `passwd`; tools may still require coherent shadow/passwd pairing in fixture environments.
- Integration role: Provides complete `/etc` account context so tests run in a realistic NSS/auth file set.
- Risks: Real-looking hash material and aging fields can add noise if tests accidentally couple to auth state.
- Study notes: For this work item, `shadow` appears supportive rather than the direct mutation target; focus remains on `gshadow` admin field behavior.

