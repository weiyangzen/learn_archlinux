# Research: sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/login.defs

Source group: `group-007994-f47aaf54fcb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/group`
- **Purpose:** Seed `/etc/group` for a `userdel foo` test where user-private-group deletion should be disabled.
- **Important symbols/config:**  
  - `users:x:100:foo` puts `foo` in a supplementary group.  
  - `foo:x:1000:` defines a same-name primary group with no explicit members.  
  - `foo2:x:1001:` provides a neighboring normal-user group as control data.
- **Dependencies:** Must align with `passwd` primary GIDs (`foo` -> `1000`, `foo2` -> `1001`) and `gshadow` group name set.
- **Integration role:** After `userdel foo`, test compares against expected `data/group`; key behavior is that disabling `USERGROUPS_ENAB` should prevent removing group `foo` itself.
- **Risks:** Small edits to `users` membership or `foo` group entry can change whether failures are from supplementary-member cleanup vs private-group deletion semantics.
- **Study notes:** `foo` appears as supplementary member only in `users`; primary membership is implied by GID in `passwd`, not by `/etc/group` member list.

### `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/gshadow`
- **Purpose:** Shadow-group companion to `group`, keeping protected group database consistent during test.
- **Important symbols/config:** `foo:*::` and `users:*::` exist; no admins/members listed in gshadow member fields.
- **Dependencies:** Name/order should stay compatible with `/etc/group`; `userdel` updates both group databases.
- **Integration role:** Post-run compared to `data/gshadow` to verify expected `userdel` side effects don’t corrupt or unexpectedly delete group shadow entries.
- **Risks:** Divergence from `/etc/group` can trigger failures unrelated to `USERGROUPS_ENAB` intent.
- **Study notes:** Since explicit member lists are empty here, supplementary membership signal is primarily in `/etc/group`.

### `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/login.defs`
- **Purpose:** Global behavior config for shadow tools in this fixture.
- **Important symbols/config:**  
  - `USERGROUPS_ENAB no` is the core switch under test.  
  - `USERDEL_CMD` is commented, avoiding external cleanup hooks that could add side effects.  
  - Standard UID/GID/password/logging defaults provide realistic baseline.
- **Dependencies:** Consumed by `userdel`; interacts with account/group state in `passwd/group/shadow/gshadow`.
- **Integration role:** Forces scenario “delete user but do not auto-delete user’s private group.”
- **Risks:** Flipping `USERGROUPS_ENAB` or enabling `USERDEL_CMD` would invalidate test intent.
- **Study notes:** Most other directives are environmental noise for this case; focus on `USERGROUPS_ENAB no`.

### `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/passwd`
- **Purpose:** Account database fixture containing delete target `foo`.
- **Important symbols/config:**  
  - `foo:x:1000:1000:::/bin/false` (target user, primary GID `1000`).  
  - `foo2:x:1001:1001:::/bin/false` (control user that should remain).
- **Dependencies:** `foo` primary GID maps to group `foo` in `/etc/group`; entries must align with `/etc/shadow`.
- **Integration role:** `userdel foo` should remove `foo` entry while preserving unrelated accounts.
- **Risks:** Changing UID/GID mapping can alter expected group cleanup behavior and make failures ambiguous.
- **Study notes:** Empty gecos/home fields reduce irrelevant variance; test isolates deletion mechanics.

### `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/shadow`
- **Purpose:** Password-aging/auth companion for `/etc/passwd` in deletion workflow.
- **Important symbols/config:** `foo:!:` and `foo2:!:` lock passwords; typical aging fields retained.
- **Dependencies:** Must stay synchronized with `/etc/passwd` usernames.
- **Integration role:** Confirms `userdel` removes `foo` from shadow DB and leaves other principals untouched.
- **Risks:** Username mismatch with `passwd` can cause test failure unrelated to `USERGROUPS_ENAB`.
- **Study notes:** Password hash values are not the focus; presence/absence of `foo` record is the key assertion dimension.

