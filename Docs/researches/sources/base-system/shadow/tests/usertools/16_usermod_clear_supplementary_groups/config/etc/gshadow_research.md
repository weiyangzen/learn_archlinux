# Research: sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config/etc/gshadow

Source group: `group-007371-e6cf443062ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `usermod` test focused on clearing supplementary groups.
- **Important symbols/config**:
  - Target user appears to be `foo` (`foo:x:1000:` group + many memberships).
  - `foo` is listed as supplementary member in `adm`, `lp`, `fax`, `floppy`, `users`.
  - `foo`’s primary group is likely `foo` (GID `1000`), which should remain even if supplementary memberships are cleared.
- **Dependencies**:
  - Must be interpreted with matching `passwd` (primary GID mapping) and `gshadow` (shadow-group membership/admin data).
- **Integration role**:
  - Provides authoritative visible group membership state that test assertions can diff before/after `usermod`.
- **Risks / edge cases**:
  - Membership state may diverge from `gshadow` (intentional or accidental), affecting tool behavior depending on which file is treated as source of truth.
  - Clearing supplementary groups must not remove primary group linkage via `passwd:GID`.
- **Study notes**:
  - Track `foo` memberships specifically; these entries define expected removals.

### `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config/etc/gshadow`
- **Purpose**: Shadow-group fixture paired with `/etc/group` for the same test scenario.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - `foo` appears in members/admins for several groups (`adm`, `tty`, `disk` admin only, `lp`, `fax`, `cdrom`, `floppy`), not perfectly aligned with `/etc/group`.
  - Some groups use `x` passwords (`crontab`, `Debian-exim`), most are `*`.
- **Dependencies**:
  - Coupled tightly to `/etc/group`; `usermod`/library code may update both.
- **Integration role**:
  - Tests whether supplementary-group clearing updates shadow-group metadata consistently, including member/admin fields.
- **Risks / edge cases**:
  - Intentional inconsistencies (`tty`, `cdrom`, `users`, admin-only entries) can expose partial-update bugs.
  - If only member lists are cleared but admin fields remain, stale privilege artifacts may persist.
- **Study notes**:
  - Verify post-operation behavior for both **members** and **admins** fields, not just one.

### `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config/etc/passwd`
- **Purpose**: User database fixture defining identities and primary group IDs for the test.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the likely mutation target.
  - Primary group for `foo` is GID `1000` (maps to `foo` group in `/etc/group`).
  - Service/system users provide realistic background noise.
- **Dependencies**:
  - Depends on `/etc/group` for GID-name resolution.
  - Password state delegated to `/etc/shadow`.
- **Integration role**:
  - Ensures test can distinguish primary group from supplementary memberships during `usermod` operations.
- **Risks / edge cases**:
  - If tooling misinterprets “clear groups,” it could break primary GID linkage (should not happen).
  - `foo` shell `/bin/false` means account is non-login; test should avoid assumptions about interactive access.
- **Study notes**:
  - Primary GID persistence is a key invariant for this fixture set.

### `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture completing the account database set.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` are locked accounts.
  - Most system users use `*`; root has a hash.
  - Standard aging fields are present (`lastchg:min:max:warn...`).
- **Dependencies**:
  - Linked to `/etc/passwd` by username.
- **Integration role**:
  - Mostly ancillary for this specific group-membership test; keeps account files structurally complete for tools expecting full NSS/shadow context.
- **Risks / edge cases**:
  - Minimal direct risk to supplementary-group logic, but malformed shadow lines would break usermod execution path before group assertions.
- **Study notes**:
  - Treat as supporting fixture integrity, not primary assertion surface for “clear supplementary groups.”

