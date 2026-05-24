# Research: sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config/etc/gshadow

Source group: `group-007367-a0bc69ab6588`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `usermod` test focused on changing supplementary groups for user `foo`.
- **Important symbols/config:**
  - Format is `group_name:passwd:GID:member_list`.
  - `foo` appears as a supplementary member in `adm`, `lp`, `fax`, `floppy`, and `users`.
  - Primary group `foo:x:1000:` exists and has no explicit members listed (normal for primary group usage).
- **Dependencies:** Must be interpreted alongside `/etc/passwd` (user existence/primary GID) and `/etc/gshadow` (secure group metadata).
- **Integration role:** Acts as the authoritative public group-membership list that `usermod -G/-aG` should update.
- **Risks:** Membership drift versus `gshadow` can cause ambiguous expected outcomes if tooling synchronizes one file from the other.
- **Study notes:** Track `foo` membership deltas pre/post test; especially groups where `foo` is currently present vs absent.

### FILE: `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group` for the same supplementary-group mutation scenario.
- **Important symbols/config:**
  - Format is `group_name:passwd:admins:members`.
  - Uses `*`/`x` placeholders for non-login group passwords.
  - Contains intentional-looking asymmetries vs `/etc/group` (for example `tty`, `cdrom`, `users`, and admin fields like `disk:*:foo:`).
- **Dependencies:** Coupled to `/etc/group`; shadow tools often require consistency between member lists in both files.
- **Integration role:** Validates whether `usermod` correctly updates secure membership/admin fields and/or preserves expected mismatches.
- **Risks:** If test assumptions about reconciliation are wrong, behavior may vary by shadow version or build-time defaults.
- **Study notes:** Verify whether the test expects strict sync between `group` and `gshadow`, or intentionally tests conflict-handling.

### FILE: `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config/etc/passwd`
- **Purpose:** User account fixture defining identities and primary group IDs used by the group-modification test.
- **Important symbols/config:**
  - Format is `user:passwd:UID:GID:GECOS:home:shell`.
  - Target user `foo:x:1000:1000::/home/foo:/bin/false` is present with primary GID `1000`.
  - Mostly Debian-like system accounts establish realistic namespace/background noise.
- **Dependencies:** Must align with `/etc/group` (GID mappings, especially group `foo` with GID 1000) and `/etc/shadow`.
- **Integration role:** Supplies identity resolution for `usermod`; supplementary changes should not alter `foo`’s primary GID unless explicitly requested.
- **Risks:** If UID/GID assumptions are environment-specific, portability of expected outputs can weaken.
- **Study notes:** Distinguish primary group membership (implicit via GID) from supplementary memberships (explicit in group files).

### FILE: `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config/etc/shadow`
- **Purpose:** Authentication shadow fixture paired with `/etc/passwd`; mostly orthogonal to group edits but required for coherent account database state.
- **Important symbols/config:**
  - Format is `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!` and `Debian-exim:!` indicate locked passwords; many system accounts use `*`.
  - Root has a real hash entry, others are non-login/locked.
- **Dependencies:** Tight 1:1 account-name coupling with `/etc/passwd`.
- **Integration role:** Ensures `usermod` operates in a realistic full-account dataset while testing group operations.
- **Risks:** None obvious for supplementary-group logic, but malformed shadow rows would invalidate usermod flows broadly.
- **Study notes:** For this test theme, treat `/etc/shadow` as structural support, not the primary assertion surface.

