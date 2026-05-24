# Research: sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/config/etc/gshadow

Source group: `group-005970-d35ff0d54247`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `gpasswd` test case `59_gpasswd_remove_user_from_group-not_group_member`.
- **Important symbols/configuration:** Standard system groups plus custom `foo:x:1000:` entry with no listed members; `users:x:100:` also has no members here.
- **Dependencies:** Parsed together with `/etc/gshadow`; group names/GIDs must align with `/etc/passwd` user primary GIDs.
- **Integration role:** Provides the public group database view that `gpasswd` may read/update when removing a user from a group.
- **Risks:** Membership data can diverge from `/etc/gshadow` (and does here), which can expose edge-case behavior depending on which file `gpasswd` treats as authoritative.
- **Study notes:** Key signal for this test is “target user not present in group member list” in this file.

### `config/etc/gshadow`
- **Purpose:** Shadow-group fixture controlling secure group metadata for the same test.
- **Important symbols/configuration:** Most entries are `*::`; notable line is `users:*::foo` (explicit member `foo`), while `foo:*::` has no members.
- **Dependencies:** Must correspond to group names in `/etc/group`; tools in shadow suite often sync/validate both files.
- **Integration role:** Supplies alternate/authoritative membership source for shadow-aware tools; critical for testing remove behavior under mixed state.
- **Risks:** Inconsistency with `/etc/group` (`users` has `foo` here but not there) may produce non-obvious outcomes or test brittleness if implementation precedence changes.
- **Study notes:** This mismatch appears intentional for negative-path validation around “not group member” handling.

### `config/etc/passwd`
- **Purpose:** User account fixture required for group operation tests.
- **Important symbols/configuration:** Includes system users and `foo:x:1000:1000:::/bin/false`; `foo` exists as a valid account with primary GID 1000.
- **Dependencies:** Usernames must match any group-member references in `/etc/group` and `/etc/gshadow`; primary GIDs should map to `/etc/group` entries.
- **Integration role:** Enables `gpasswd`/NSS lookups to resolve the user being removed and validate account existence.
- **Risks:** If `foo` were missing or IDs mismatched, test could fail for wrong reason (user resolution failure instead of membership logic).
- **Study notes:** `foo` is non-login (`/bin/false`), reinforcing this as a synthetic test identity.

### `config/etc/shadow`
- **Purpose:** Password-shadow fixture completing account database consistency for test environment.
- **Important symbols/configuration:** System accounts mostly locked (`*`); `Debian-exim` and `foo` are `!`-locked; aging fields are populated uniformly.
- **Dependencies:** Must align by username with `/etc/passwd`; not directly group data but often required by tools/libc lookups in full account stacks.
- **Integration role:** Prevents environment-level account parsing errors during test runs that touch authentication/account APIs.
- **Risks:** Generally low for this specific group-membership scenario; stale or malformed shadow lines could still cause unrelated setup failures.
- **Study notes:** Presence of valid shadow entries for all passwd users suggests fixture is designed to avoid side failures and isolate group-tool behavior.

