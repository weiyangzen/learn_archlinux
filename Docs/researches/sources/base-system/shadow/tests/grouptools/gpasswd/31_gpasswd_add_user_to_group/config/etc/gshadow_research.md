# Research: sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config/etc/gshadow

Source group: `group-005859-6e0b20d5acb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for test `31_gpasswd_add_user_to_group`; defines initial supplementary group memberships before `gpasswd` mutation.
- **Important symbols/config:** `users:x:100:foo` is the key precondition (user `foo` already in `users`). `foo:x:1000:` exists as a separate group with no listed members. Standard system groups are present to resemble a realistic distro image.
- **Dependencies:** Must align with `/etc/gshadow` for group names/member lists and with `/etc/passwd` for referenced member account `foo`.
- **Integration role:** Input state consumed by grouptools test harness; `gpasswd` should update this file (and usually `gshadow`) when adding a user to a target group.
- **Risks:** Any mismatch with `gshadow` can cause false failures; relying on pre-existing `foo` membership in `users` may hide duplicate-add edge cases.
- **Study notes:** This fixture is intentionally “full” (many groups) but behavior-critical lines are `users` and `foo`.

## `sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture for `/etc/group`; stores group passwords/admin/member fields for the same group set.
- **Important symbols/config:** `users:*::foo` mirrors `/etc/group` membership. Format is `group:passwd:admins:members`. Most entries use `*`; `crontab:x::` and `Debian-exim:x::` are notable non-`*` placeholders.
- **Dependencies:** Should stay synchronized with `/etc/group` group names and members; test correctness for `gpasswd` often depends on dual-file updates.
- **Integration role:** Verifies whether `gpasswd` correctly handles gshadow-side membership changes, not just plain group file edits.
- **Risks:** Divergence from `/etc/group` can produce inconsistent account/group resolution; unusual password-field values (`x`) may expose parser/compat edge behavior.
- **Study notes:** Focus on `users` and any target group touched by the test; the rest mostly establishes realistic noise.

## `sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config/etc/passwd`
- **Purpose:** Account database fixture defining users available for group operations.
- **Important symbols/config:** `foo:x:1000:1000:::/bin/false` is the primary test user; shell is non-login (`/bin/false`) but account existence is what matters. System/service accounts are included for realism.
- **Dependencies:** Group membership edits in `/etc/group`/`gshadow` require referenced users to exist here; `foo` must be resolvable.
- **Integration role:** Provides identity source for `gpasswd` user validation during add-to-group operations.
- **Risks:** If `foo` entry changes or disappears, test shifts from membership-update behavior to “unknown user” failure path.
- **Study notes:** Primary GID of `foo` is `1000` (group `foo`), while supplemental membership starts in `users` (GID 100).

## `sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`; mostly ensures accounts are structurally complete.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked passwords; most system accounts use `*`. `root` has a hash value.
- **Dependencies:** Must remain consistent with `/etc/passwd` usernames; not directly the target of group membership changes.
- **Integration role:** Supports realistic NSS/auth state for the test environment, reducing failures from missing shadow records.
- **Risks:** Inconsistent user sets with `/etc/passwd` can break account lookup paths before group logic is exercised.
- **Study notes:** For this specific gpasswd case, shadow content is mostly incidental scaffolding rather than assertion focus.

