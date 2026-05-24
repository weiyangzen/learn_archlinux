# Research: sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/config/etc/gshadow

Source group: `group-007391-e65be7db92cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `usermod` test focused on renaming user `foo` inside group member lists and adding supplementary groups.
- **Important symbols/config**:
  - Primary test subject appears to be user name `foo` appearing in multiple member lists: `adm`, `lp`, `fax`, `floppy`, `users`, and group `foo` (GID 1000).
  - Mixed system groups plus user-defined groups (`foo`, `users`) provide realistic coverage.
- **Dependencies**:
  - Must stay aligned with `/etc/passwd` (user existence) and `/etc/gshadow` (shadow-group metadata).
  - Consumed by Shadow tools (`usermod`, likely `grpck` behavior indirectly in tests).
- **Integration role**: Acts as pre-change state; test likely verifies correct propagation of renamed username in all relevant group membership fields and addition to new supplementary groups.
- **Risks**:
  - Any mismatch with `gshadow` can make expected behavior tool/version-sensitive.
  - Duplicate or stale member entries after rename are a key regression risk.
- **Study notes**:
  - Track all `foo` occurrences before/after operation.
  - Confirm whether supplementary-group addition is additive (does not drop existing memberships).

### `config/etc/gshadow`
- **Purpose**: Shadow-group fixture paired with `/etc/group` for privileged group metadata update checks during `usermod`.
- **Important symbols/config**:
  - `foo` appears in both admin/member positions for some groups (e.g., `fax:*:foo:foo`, `cdrom:*:foo:foo`), and as member/admin in others.
  - Includes groups with locked or placeholder passwords (`*`, `x`), matching common distro patterns.
- **Dependencies**:
  - Semantically coupled to `/etc/group` entries by group name.
  - Updated by Shadow suite tools when group members/admins change.
- **Integration role**: Ensures rename logic touches both visible group member lists and shadow-group admin/member lists.
- **Risks**:
  - Preexisting divergences vs `/etc/group` (e.g., `tty`, `users`) can expose edge behavior.
  - Missing updates in either admin or member field would leave inconsistent state.
- **Study notes**:
  - Validate rename handling in both 3rd (admins) and 4th (members) fields.
  - Check whether tools normalize inconsistencies or only apply targeted edits.

### `config/etc/passwd`
- **Purpose**: Account database fixture defining user identities and UID/GID mappings for the test.
- **Important symbols/config**:
  - User `foo:x:1000:1000::/home/foo:/bin/false` is the rename target candidate.
  - Group mapping implies `foo` primary group should exist (matches `group` file `foo:x:1000:`).
- **Dependencies**:
  - Must align with `/etc/group` primary GID definitions.
  - `usermod -l`-style rename operations originate here and should cascade into group files.
- **Integration role**: Source of canonical username being renamed; validates identity continuity by UID/GID rather than name text.
- **Risks**:
  - Renaming login name without consistent secondary-list updates creates split identity references.
- **Study notes**:
  - Watch whether test expects home/shell unchanged while only login/group references update.
  - UID/GID stability is likely invariant under rename.

### `config/etc/shadow`
- **Purpose**: Authentication shadow fixture corresponding to `/etc/passwd`, included for full account-database realism.
- **Important symbols/config**:
  - `foo:!:` indicates locked password for `foo`; many service accounts are `*`.
  - Standard aging fields populated; mostly uniform.
- **Dependencies**:
  - One-to-one name coupling with `/etc/passwd`.
  - `usermod` rename should update username key in this file too.
- **Integration role**: Confirms rename operation handles secure password database entry names consistently.
- **Risks**:
  - If passwd name changes without shadow rename, account becomes inconsistent/broken.
- **Study notes**:
  - Verify presence of renamed account entry with preserved hash/aging data.
  - Check no duplicate old/new username entries remain post-operation.

