# Research: sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config/etc/gshadow

Source group: `group-005759-e0d184fddb77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config/etc/group`
- **Purpose:** Baseline group database fixture for a `gpasswd` test focused on changing group member lists.
- **Important symbols/configuration:** Uses standard `/etc/group` format `name:x:GID:members`; key non-empty membership is `users:x:100:bin`; test-specific principal appears as `foo:x:1000:`.
- **Dependencies:** Must stay consistent with same group names in `gshadow`, and user names in `passwd` for member validation.
- **Integration role:** Primary source that `gpasswd` edits when adding/removing members; expected test assertions likely read this file after command execution.
- **Risks:** Any mismatch with `gshadow` membership/admin fields can produce false negatives; duplicate or missing users would make behavior ambiguous.
- **Study notes:** Track how membership deltas are represented (comma-separated member list, empty vs non-empty list), especially for `users` and `foo`.

### `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for secure group metadata during member-list mutation tests.
- **Important symbols/configuration:** `/etc/gshadow` format `group:passwd:admins:members`; most entries are `*`; `users:*::bin` mirrors `/etc/group`; `crontab:x::` and `Debian-exim:x::` are locked/explicit placeholders.
- **Dependencies:** Must mirror group set from `/etc/group`; member field consistency is crucial when `gpasswd` updates both files.
- **Integration role:** `gpasswd` typically updates `gshadow` as authoritative secure group state while syncing visible membership in `/etc/group`.
- **Risks:** Desync between `group` and `gshadow` can break deterministic test outcomes; admin/member field ordering mistakes can invalidate parser expectations.
- **Study notes:** Verify whether the specific test expects simultaneous updates in both files or prioritizes one as source of truth.

### `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config/etc/passwd`
- **Purpose:** User account fixture providing valid principals for group membership operations.
- **Important symbols/configuration:** Standard `/etc/passwd` fields; includes system users plus `foo:x:1000:1000:::/bin/false`; `bin` user exists (`uid/gid 2`) and is pre-listed in `users` group membership.
- **Dependencies:** Referenced by `gpasswd` member validation against `/etc/group`/`/etc/gshadow`.
- **Integration role:** Defines which usernames are legal for add/remove member-list actions in the test case.
- **Risks:** Removing referenced users (for example `bin`, `foo`) would change test semantics from “membership edit” to “invalid user” paths.
- **Study notes:** Focus on how test uses a non-login account (`/bin/false`) and whether shell/home fields are intentionally irrelevant to group tools.

### `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config/etc/shadow`
- **Purpose:** Password-shadow fixture completing account state for authentication/permission-sensitive group tool behavior.
- **Important symbols/configuration:** `/etc/shadow` format with hashes/locks; `root` has a hash, most system users are `*`, `Debian-exim` and `foo` are `!` (locked).
- **Dependencies:** Must align with usernames in `/etc/passwd`; may affect whether operations simulate privileged vs non-interactive account states.
- **Integration role:** Supports realistic account environment for `gpasswd` test harness even if member-list logic is the main focus.
- **Risks:** If test runner behavior depends on login-capable accounts, lock markers (`*`/`!`) may alter command path unexpectedly.
- **Study notes:** Distinguish account lock markers from group-password markers in `gshadow`; they serve different subsystems but coexist in this fixture set.

