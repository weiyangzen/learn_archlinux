# Research: sources/base-system/shadow/tests/usertools/usermod/25_usermod-e_empty_arg/config/etc/gshadow

Source group: `group-008111-d0a9ca395fd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/25_usermod-e_empty_arg/config/etc/group`
- **Purpose**: Group database fixture for the `usermod` test case `25_usermod-e_empty_arg`; provides baseline supplementary group memberships before command execution.
- **Important symbols/config**:
  - Format: `group_name:passwd:GID:user_list`.
  - Test account `foo` exists as primary group `foo:x:1000:` and appears in several supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - System/default groups and Debian-style IDs are present (`nogroup:65534`, `Debian-exim:102`), making fixture realistic.
- **Dependencies**: Parsed together with `/etc/passwd` (for user existence/GID mapping) and typically cross-checked against `/etc/gshadow`.
- **Integration role**: Ensures `usermod -e ""` behavior can be validated without breaking unrelated group state; acts as a non-target file that should usually remain unchanged.
- **Risks/edge cases**:
  - Membership inconsistencies vs `gshadow` can expose tools that incorrectly “normalize” group files during unrelated operations.
  - Any unintended rewrite here indicates side effects outside expiration handling.
- **Study notes**: Track whether only shadow expiry fields change; this file is a sentinel for “no collateral group edits.”

### `sources/base-system/shadow/tests/usertools/usermod/25_usermod-e_empty_arg/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group` for the same `usermod -e ""` test.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Contains mixed lock markers (`*`, `x`) and explicit admin/member lists (e.g., `fax:*:foo:foo`, `cdrom:*:foo:foo`).
  - `foo:*::` defines gshadow entry for the user’s private group.
- **Dependencies**: Should stay semantically aligned with `/etc/group`; consumed by shadow utilities when managing secure group metadata.
- **Integration role**: Non-primary target for an expiry-date test; useful to detect accidental writes to group security metadata.
- **Risks/edge cases**:
  - Deliberate or incidental drift from `/etc/group` can reveal whether `usermod` wrongly syncs or mutates gshadow during account-expiry changes.
  - Password marker differences (`*` vs `x`) matter for strict parsers.
- **Study notes**: Compare pre/post file hash in the test harness; expected outcome is usually unchanged for an `-e`-only operation.

### `sources/base-system/shadow/tests/usertools/usermod/25_usermod-e_empty_arg/config/etc/passwd`
- **Purpose**: Account identity fixture for the test scenario.
- **Important symbols/config**:
  - Format: `name:passwd:UID:GID:GECOS:home:shell`.
  - Test subject: `foo:x:1000:1000::/home/foo:/bin/false`.
  - Includes standard system users and Debian-specific service user `Debian-exim`.
- **Dependencies**:
  - Links to `/etc/group` via primary GIDs.
  - Login-aging behavior under test is actually enforced in `/etc/shadow`; passwd provides account presence and identity context.
- **Integration role**: Ensures `usermod` can resolve and modify `foo` while preserving account identity fields outside expiry semantics.
- **Risks/edge cases**:
  - Unexpected edits here (UID/GID/shell/home changes) would indicate severe command side effects.
  - Service accounts with non-login shells help catch broad, unsafe rewrites.
- **Study notes**: For `-e ""`, `passwd` should generally remain unchanged; verify byte-level stability.

### `sources/base-system/shadow/tests/usertools/usermod/25_usermod-e_empty_arg/config/etc/shadow`
- **Purpose**: Primary target fixture for testing empty expiration argument handling in `usermod`.
- **Important symbols/config**:
  - Format: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Critical line: `foo:blahblah:12977:0:99999:7::2:`
    - `expire` field is `2` (account expiration set to day 2 since epoch).
    - `inactive` is empty.
  - Root has a hashed password; many system users are locked with `*`; `Debian-exim` uses `!`.
- **Dependencies**: Requires corresponding `passwd` user entries; interpreted by shadow/usermod libraries that parse aging fields.
- **Integration role**: Verifies `usermod -e ""` clears/unsets account expiration (likely turning `expire` from `2` to empty) without touching unrelated aging/password fields.
- **Risks/edge cases**:
  - Empty-arg parsing bugs can treat `""` as invalid input, no-op, or zero-date instead of “unset.”
  - Off-by-field rewrite risk: changing `inactive`/`warn` accidentally when serializing.
- **Study notes**: Diff should focus on `foo`’s `expire` column; other users/columns should remain stable.

