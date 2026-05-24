# Research: sources/base-system/shadow/tests/cktools/grpck/35_grpck_duplicate_entry_group_NIS/config/etc/gshadow

Source group: `group-004940-f8ea7f487b5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary test fixture for `grpck` duplicate-entry handling in a NIS-aware group file (`35_grpck_duplicate_entry_group_NIS`).
- **Important symbols/config**:
  - Standard local groups (`root`, `daemon`, …).
  - NIS compatibility markers: `+:::` and `-bar:::` (special inclusion/exclusion syntax, not normal local groups).
  - Deliberate duplicate: `foo:x:1000:daemon` and later `foo:x:1000:bin`.
- **Dependencies**:
  - `grpck` parsing rules for `/etc/group`, including special-case handling of `+`/`-` NIS entries.
  - Member usernames (`daemon`, `bin`) should resolve via `/etc/passwd`.
- **Integration role**:
  - Core “fault injection” file for this case: verifies duplicate local group detection still works when NIS lines are present.
- **Risks/edge cases**:
  - Parser may misclassify NIS entries as normal groups.
  - Duplicate `foo` may be missed if parser stops at first occurrence or normalizes incorrectly.
  - Two `foo` entries with different member lists can expose merge/overwrite bugs.
- **Study notes**:
  - Key expected behavior is around duplicate-name handling, not GID collision alone.
  - NIS tokens are intentionally sparse to isolate duplicate logic.

### `config/etc/gshadow`
- **Purpose**: Companion secure-group file for the same fixture.
- **Important symbols/config**:
  - One entry per normal group, including a single `foo:*::`.
  - No NIS `+`/`-` lines here.
- **Dependencies**:
  - `grpck` cross-checks between `/etc/group` and `/etc/gshadow`.
- **Integration role**:
  - Provides baseline shadow-group map while `/etc/group` is intentionally inconsistent.
- **Risks/edge cases**:
  - `group` has duplicate `foo`, but `gshadow` has only one `foo`; tools must report deterministically.
  - Potential ambiguity over which `foo` in `group` aligns to `gshadow` entry.
- **Study notes**:
  - Useful for testing duplicate detection plus cross-file consistency reporting order.

### `config/etc/passwd`
- **Purpose**: User database fixture supporting membership and existence checks.
- **Important symbols/config**:
  - Contains users referenced in group member lists (`daemon`, `bin`).
  - `foo` user exists with `uid/gid 1000`.
- **Dependencies**:
  - `grpck` member validation against existing usernames.
- **Integration role**:
  - Ensures duplicate-group test is not confounded by missing-member errors.
- **Risks/edge cases**:
  - If member-resolution is buggy, tool may emit extra noise and mask duplicate-focused assertions.
- **Study notes**:
  - Fixture is mostly “clean” to keep failure surface concentrated in `/etc/group`.

### `config/etc/shadow`
- **Purpose**: Standard account-shadow companion for fixture completeness.
- **Important symbols/config**:
  - Matching shadow entries for passwd users, including locked service-style accounts (`!`/`*`).
- **Dependencies**:
  - Primarily for environment realism; `grpck` does not rely heavily on password-aging fields.
- **Integration role**:
  - Completes NSS-like file set used by test harnesses that stage full `/etc` snapshots.
- **Risks/edge cases**:
  - Minimal direct risk to this specific duplicate-group scenario.
- **Study notes**:
  - Included to avoid unrelated account-file completeness issues during test setup.

