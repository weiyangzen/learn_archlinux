# Research: sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config/etc/gshadow

Source group: `group-005867-9ae782286b78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config/etc/group`
- Purpose: Baseline `/etc/group` fixture for a `gpasswd` test case targeting user-to-group membership updates.
- Important symbols/configuration: Canonical Debian-like system groups plus test-relevant entries `users:x:100:foo` and `foo:x:1000:`. Membership field is the key mutable surface for `gpasswd`.
- Dependencies: Must stay consistent with `/etc/passwd` (usernames, primary GIDs) and typically with `/etc/gshadow` (group names/order/semantics).
- Integration role: Primary file `gpasswd` edits for supplemental group membership, especially when shadow group metadata is unavailable.
- Risks: Desync risk if group names/GIDs diverge from `passwd`/`gshadow`; preexisting `foo` in `users` can mask append/duplicate-handling bugs.
- Study notes: Good fixture for verifying whether `gpasswd` preserves unrelated groups and only mutates targeted membership lists.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config/etc/gshadow`
- Purpose: Shadow-group metadata fixture corresponding to `/etc/group`.
- Important symbols/configuration: Mostly `*` in password field (`group:*::members`), with `users:*::foo`; `crontab:x::` and `Debian-exim:x::` are notable non-`*` exceptions.
- Dependencies: Structurally coupled to `/etc/group` (same group set expected). Consumed by tools that enforce secure/admin/member semantics.
- Integration role: Defines secure group-side metadata that `gpasswd` would normally maintain alongside `/etc/group`.
- Risks: Test name says “no_gshadow_file” while this fixture exists; harness behavior (e.g., deleting/renaming at runtime) is critical and should be confirmed.
- Study notes: If the test truly removes `gshadow`, expected behavior should be validated against fallback logic (group update only vs warning/failure).

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config/etc/passwd`
- Purpose: Account database fixture providing user identities for group operations.
- Important symbols/configuration: Test user `foo:x:1000:1000:::/bin/false`; broad set of system users; primary GIDs align with `/etc/group`.
- Dependencies: Username and primary GID mappings must match `/etc/group`; password state is delegated to `/etc/shadow`.
- Integration role: Source of authoritative user existence checks for `gpasswd` add-member operations.
- Risks: Non-login shells and minimal account fields are intentional but can hide edge cases around account validity checks in other tools.
- Study notes: `foo` is a clean non-interactive test principal, suitable for deterministic membership mutation tests.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config/etc/shadow`
- Purpose: Password-aging/authentication fixture paired with `/etc/passwd`.
- Important symbols/configuration: Most accounts locked (`*` or `!`), including `foo:!`; root has a real hash; standard aging fields present.
- Dependencies: One-to-one entry alignment with `/etc/passwd` usernames.
- Integration role: Mostly orthogonal to group membership mutation, but required for coherent NSS/account state in full test environments.
- Risks: If any test path unexpectedly validates login/password state, locked accounts could alter behavior; otherwise low direct impact on `gpasswd` group edits.
- Study notes: Treat as supporting fixture integrity rather than primary mutation target for this work item.

