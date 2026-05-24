# Research: sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/config/etc/gshadow

Source group: `group-005839-a36319b3a6ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/config/etc/group`

- **Purpose:** Primary group database fixture for a `gpasswd` edge-case test (`remove_password` with missing shadow-group counterpart).
- **Important symbols/configuration:**
  - Standard `/etc/group` format: `name:passwd:gid:members`.
  - Most entries use `x` in password field (shadowed group password convention).
  - `users:x:100:foo` is notable: explicit member `foo`.
  - `foo:x:1000:` defines user-private group style entry.
- **Dependencies:** Must be interpreted together with `gshadow`; behavior depends on consistency across `/etc/group` and `/etc/gshadow`.
- **Integration role:** Source of truth for visible group membership and GIDs during the test; likely the file `gpasswd` edits when removing a group password.
- **Risks/edge conditions:**
  - Contains group `users` that has no matching `gshadow` entry (intentional mismatch for this test scenario).
  - Duplicate semantic identity possibility (`foo` user, `foo` group, and membership in `users`) can expose parser/update mistakes.
- **Study notes:** Focus on how `gpasswd` handles password-field updates when shadow metadata is absent for an existing `/etc/group` entry.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/config/etc/gshadow`

- **Purpose:** Shadow-group database fixture paired with the above `/etc/group`.
- **Important symbols/configuration:**
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most groups have `*` (locked/unset), while `crontab` and `Debian-exim` use `x`.
  - Includes `foo:*::`.
  - **Missing `users` entry** despite `users` existing in `/etc/group`.
- **Dependencies:** Cross-file dependency with `/etc/group` is central; this test relies on deliberate desynchronization.
- **Integration role:** Drives `gpasswd` shadow-aware logic paths; missing entry should force fallback/error-handling behavior.
- **Risks/edge conditions:**
  - Mismatch can trigger failure paths, unexpected auto-creation, or partial updates depending on implementation.
  - `x` vs `*` mix may reveal assumptions in password-state handling.
- **Study notes:** Verify whether `gpasswd` tolerates absent `gshadow` records for existing groups and whether it mutates only `/etc/group` or attempts to repair `/etc/gshadow`.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/config/etc/passwd`

- **Purpose:** User account fixture supplying identity context for group operations.
- **Important symbols/configuration:**
  - `/etc/passwd` format: `name:passwd:uid:gid:gecos:home:shell`.
  - Test user `foo:x:1000:1000:::/bin/false`.
  - System/service accounts align with many group names/GIDs.
- **Dependencies:** Links to `/etc/group` via usernames and primary GIDs (`foo` user ↔ `foo` group 1000; secondary membership via `users` group list).
- **Integration role:** Ensures membership references in group files resolve to valid users during `gpasswd` execution.
- **Risks/edge conditions:**
  - Non-login shell for `foo` is normal but useful to confirm tooling doesn’t assume interactive accounts.
  - UID/GID consistency is required; mismatches would confound test intent.
- **Study notes:** The critical relation is user existence (`foo`) rather than authentication behavior.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/config/etc/shadow`

- **Purpose:** Password-shadow fixture for user accounts; mostly background context for group-tool tests.
- **Important symbols/configuration:**
  - `/etc/shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Service users mostly `*` (disabled), `Debian-exim`/`foo` use `!` (locked).
  - `root` has an actual hash entry.
- **Dependencies:** Tied to `/etc/passwd` usernames; not directly the group-password store (that is `gshadow`/`group`).
- **Integration role:** Provides complete NSS/account environment so test execution resembles a real system state.
- **Risks/edge conditions:**
  - Real-looking root hash in fixtures could be mistaken as sensitive in downstream handling; treat as test data.
  - If tooling incorrectly couples user shadow state to group-password logic, this file may surface unintended dependencies.
- **Study notes:** For this work item, `/etc/shadow` is mostly control/background; main behavioral signal remains the `/etc/group` vs `/etc/gshadow` inconsistency.

