# Research: sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/config/etc/gshadow

Source group: `group-007519-a13db7583603`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `userdel` regression/behavior test.
- **Important symbols/config**: Standard system groups plus test groups `foo:x:1000:` and `foo2:x:1001:`; `users:x:100:foo` makes `foo` a supplementary member.
- **Dependencies**: Must align with `passwd` GIDs (`foo`→1000, `foo2`→1001) and with `gshadow` group names.
- **Integration role**: Lets the test verify whether deleting user `foo` also removes/updates group memberships (especially `users` membership and possibly user-private group `foo`).
- **Risks**: If tooling assumes full consistency with `gshadow`/`shadow`, this fixture’s cross-file mismatches can trigger edge behavior; membership cleanup expectations can vary by distro policy.
- **Study notes**: Watch for two distinct effects in assertions: account removal vs supplementary-group member cleanup.

### `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/config/etc/gshadow`
- **Purpose**: Shadow-group fixture paired with `group`.
- **Important symbols/config**: Mostly locked (`*`) group passwords; `crontab` and `Debian-exim` use `x`; test groups `foo:*::` and `foo2:*::` exist with no listed admins/members.
- **Dependencies**: Should mirror group names from `/etc/group`; member lists are independent but semantically related.
- **Integration role**: Supports tests of group-shadow maintenance when user/group records are altered by `userdel`.
- **Risks**: No explicit `foo` member here while `/etc/group` has `foo` in `users`; tools that reconcile both files may behave differently from tools that trust one source.
- **Study notes**: This file helps expose whether `userdel` edits only `/etc/group` memberships or also performs strict `gshadow` synchronization.

### `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/config/etc/passwd`
- **Purpose**: Primary account database fixture containing target users.
- **Important symbols/config**: `foo:x:1000:1000:::/bin/false` and `foo2:x:1001:1001:::/bin/false`; standard service/system accounts also present.
- **Dependencies**: Usernames/GIDs must match group files; password-aging/auth data expected in `/etc/shadow`.
- **Integration role**: Source of truth for whether `foo` exists as a deletable account in this test setup.
- **Risks**: Empty gecos/home fields for `foo`/`foo2` are valid but minimal; any test logic that assumes populated home may not apply.
- **Study notes**: Because shell is `/bin/false`, these are clearly non-login test accounts; focus is metadata consistency, not interactive auth.

### `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/config/etc/shadow`
- **Purpose**: Password-shadow fixture intentionally diverging from `passwd`.
- **Important symbols/config**: Contains `foo2` and `foo3`, but **no `foo` entry**; most accounts use locked `*` or `!` passwords.
- **Dependencies**: Normally one shadow entry per passwd user; this fixture breaks that invariant.
- **Integration role**: Core edge-case driver for this test item: deleting a passwd user (`foo`) when corresponding shadow data is absent/misaligned.
- **Risks**: Extra `foo3` (not in `passwd`) plus missing `foo` can trigger error-handling paths; assertions must distinguish expected warnings from failures.
- **Study notes**: The test name suggests “no shadow file,” but fixture indicates “no matching shadow entry”/inconsistent shadow content; verify behavior expectations against actual harness logic.

