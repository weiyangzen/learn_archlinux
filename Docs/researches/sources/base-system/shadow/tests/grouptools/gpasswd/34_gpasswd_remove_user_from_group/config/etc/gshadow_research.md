# Research: sources/base-system/shadow/tests/grouptools/gpasswd/34_gpasswd_remove_user_from_group/config/etc/gshadow

Source group: `group-005871-58e659c67f3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Group database fixture for test `34_gpasswd_remove_user_from_group`; sets up a removable secondary membership (`foo` in `users`).
- **Important symbols/config**:
  - `users:x:100:foo` is the critical precondition (member list contains `foo`).
  - `foo:x:1000:` defines group `foo` (GID 1000), separate from `users`.
  - System groups are mostly standard Debian-style baseline entries.
- **Dependencies**: Must stay consistent with `passwd` usernames and `gshadow` group/member entries, especially `users`.
- **Integration role**: Primary source `gpasswd` mutates when removing `foo` from `users`; expected post-state is likely `users:x:100:` (empty member list).
- **Risks**:
  - Drift vs `gshadow` can cause tool behavior differences or test nondeterminism.
  - UID/GID/name mismatch with `passwd` can invalidate membership operations.
- **Study notes**: This file carries the visible membership list; compare before/after test to confirm removal semantics.

### `config/etc/gshadow`
- **Purpose**: Shadowed group database fixture paired with `group`.
- **Important symbols/config**:
  - `users:*::foo` mirrors `group` membership for `users`.
  - Most entries use `*` (non-usable group password); some use `x` (`crontab`, `Debian-exim`).
  - Field layout: `group:passwd:admins:members`.
- **Dependencies**: Must mirror `group` membership for `users`; parsed by group-management tooling (`gpasswd` path under test).
- **Integration role**: `gpasswd` may update both `group` and `gshadow`; this file validates shadow-group synchronization.
- **Risks**:
  - If `users` member list diverges from `group`, behavior may depend on implementation precedence.
  - Mixed password markers (`*` vs `x`) can be benign here but are easy to misread during debugging.
- **Study notes**: For this test, watch whether `users:*::foo` becomes `users:*::` in lockstep with `group`.

### `config/etc/passwd`
- **Purpose**: User account fixture ensuring target user exists for membership edits.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false` defines removable user.
  - `foo` primary group is GID `1000` (group `foo`), not `users` (GID `100`), so `users` is a supplemental group.
- **Dependencies**: Username `foo` must match member tokens in `group`/`gshadow`; GID references should resolve in `group`.
- **Integration role**: Provides identity validation for `gpasswd` operations; ensures removal targets a real account.
- **Risks**:
  - Missing/renamed `foo` would turn test into error-path behavior instead of removal-path behavior.
  - If primary/supplementary assumptions change, expected output may change.
- **Study notes**: The supplemental-membership setup is intentional and central to this test case.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture accompanying `passwd`; mostly inert for group membership logic.
- **Important symbols/config**:
  - `foo:!` and `Debian-exim:!` indicate locked passwords.
  - Standard aging fields (`lastchg:min:max:warn`) are populated uniformly.
- **Dependencies**: Must align with usernames in `passwd`.
- **Integration role**: Completes NSS/account fixture realism so account-management tools run in a coherent `/etc` dataset.
- **Risks**:
  - Username mismatch vs `passwd` can break account lookups in broader test harnesses.
  - Contains real-looking hash for `root`; if reused outside test fixtures, could be a security concern.
- **Study notes**: Not the mutation target for this specific `gpasswd` scenario; mainly a consistency requirement.

