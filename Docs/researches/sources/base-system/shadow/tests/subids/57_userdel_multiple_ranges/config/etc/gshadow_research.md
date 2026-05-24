# Research: sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/gshadow

Source group: `group-007203-3cb6a8a877b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` test case focused on deleting user `foo` and validating cleanup side effects.
- **Important symbols/config**:
  - Standard system groups plus `foo:x:1000:`.
  - `foo` appears as a supplementary member in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`), giving `userdel` membership-removal work.
- **Dependencies/integration role**:
  - Must align with `passwd` (`foo` uid/gid 1000) and partially with `gshadow`.
  - Used by account-management tools (`userdel`, group update helpers) in the test harness.
- **Risks/study notes**:
  - Some group memberships intentionally differ from `gshadow` (e.g., `tty`, `users`), useful for robustness testing but easy to misread as fixture corruption.

### `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/gshadow`
- **Purpose**: Shadow group database companion fixture for the same deletion scenario.
- **Important symbols/config**:
  - Mix of `*` and `x` password markers (`crontab`, `Debian-exim` use `x`).
  - `foo` appears as group admin/member in select entries (`fax`, `cdrom`, etc.).
- **Dependencies/integration role**:
  - Paired with `/etc/group`; tools may update both files when deleting a user.
  - Validates behavior when admin/member fields must be rewritten.
- **Risks/study notes**:
  - Deliberate divergence from `/etc/group` membership lists can expose sync assumptions in code paths.

### `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/passwd`
- **Purpose**: User account fixture defining the principal being deleted (`foo`).
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` (non-login shell, explicit primary gid).
  - Includes `root`, service users, and `Debian-exim` for baseline realism.
- **Dependencies/integration role**:
  - Drives identity lookup for `userdel`.
  - Coupled to `/etc/group` (`foo` primary group id 1000) and `/etc/shadow` (password aging/lock state).
- **Risks/study notes**:
  - Non-login shell does not affect deletion semantics but avoids interactive-login assumptions in tests.

### `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/shadow`
- **Purpose**: Password/aging fixture for accounts in `passwd`.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` locked accounts.
  - `root` has a hash; others mostly `*`.
- **Dependencies/integration role**:
  - Must map 1:1 with `/etc/passwd` usernames for consistent account deletion processing.
  - `userdel` should remove `foo` here along with passwd/group artifacts.
- **Risks/study notes**:
  - Mixed lock markers (`!`, `*`, hash) are useful to ensure deletion code ignores auth-state variation.

### `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/subgid`
- **Purpose**: Core fixture for subordinate GID range cleanup under `userdel` (test name: multiple ranges).
- **Important symbols/config**:
  - Multiple `foo` ranges, including:
    - Distinct ranges (`10000:500`, `400000:10000`)
    - Same-start overlaps (`100000:10000` and `100000:5000`)
    - Same-start differing sizes (`200000:10000` and `200000:20000`)
    - Exact duplicate line (`foo:300000:10000` repeated)
  - Non-target entries: `roo:300000:10000` and `root:500000:1000`.
- **Dependencies/integration role**:
  - Parsed by subordinate-ID management logic used by `userdel`.
  - Ensures deletion targets only owner `foo`, across duplicates/overlaps, without touching other owners.
- **Risks/study notes**:
  - High chance of subtle parser/update bugs: duplicate retention, partial deletion, accidental non-target removal (`roo` vs `foo` string matching).

### `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/subuid`
- **Purpose**: Subordinate UID counterpart to `subgid`, mirroring complexity for UID-range cleanup.
- **Important symbols/config**:
  - Content is structurally identical to `subgid` (same comments and range patterns).
- **Dependencies/integration role**:
  - Validates that both subuid and subgid cleanup paths behave consistently during `userdel foo`.
- **Risks/study notes**:
  - Symmetric fixture helps detect code that handles one file correctly but regresses on the other.
  - `roo` and `root` sentinel lines are key controls for false-positive deletions.

