# Research: sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/config/etc/gshadow

Source group: `group-004860-929c4a586681`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/config/etc/group`

- **Purpose**: Baseline group database fixture for a `grpck` test scenario; provides mostly valid `/etc/group` entries, including `foo`, to cross-check against `gshadow`.
- **Important symbols/config**:
  - Canonical 4-field group lines: `name:x:gid:members`.
  - Broad set of system groups (`root`, `daemon`, `nogroup`, etc.) plus custom `foo:x:1000:`.
  - Member lists are empty for all groups.
- **Dependencies**:
  - Must align with `/etc/gshadow` by group name.
  - GIDs relate to `/etc/passwd` primary group IDs (e.g., `foo` user with GID 1000).
- **Integration role**:
  - Acts as the authoritative group list that `grpck` validates; test likely checks repair behavior when matching `gshadow` entry is malformed.
- **Risks**:
  - Any mismatch introduced here can change test intent from “missing gshadow field” to broader consistency failures.
  - Order/content assumptions may make tests brittle across distro-style fixture updates.
- **Study notes**:
  - `foo` exists and is structurally valid here, so defect focus is expected in `gshadow`, not `group`.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/config/etc/gshadow`

- **Purpose**: Target malformed fixture for this case; mostly valid `gshadow` entries with one intentionally broken line.
- **Important symbols/config**:
  - Expected `gshadow` schema is 4 fields: `group:passwd:admins:members`.
  - Most lines are valid with `*::` or `x::` tails.
  - **Key anomaly**: `foo:*:` has only 3 fields (missing final `members` field).
- **Dependencies**:
  - Should mirror `/etc/group` group names one-to-one.
  - Parsed directly by `grpck`; malformed field count is likely the trigger under test.
- **Integration role**:
  - Central fault injection for `08_grpck_missing_field_gshadow_delete`; likely validates that `grpck` detects and deletes/fixes invalid `gshadow` entry.
- **Risks**:
  - If parser behavior changes (strict vs lenient trailing delimiters), expected outcome may shift.
  - Additional subtle issues (password marker differences `*` vs `x`) could confound narrow test intent.
- **Study notes**:
  - This file contains the clearest test signal; verify harness expectations specifically around `foo` post-check state.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/config/etc/passwd`

- **Purpose**: User account fixture to make the test environment realistic and internally consistent for account/group checks.
- **Important symbols/config**:
  - Standard passwd 7-field format entries.
  - Includes `foo:x:1000:1000:::/bin/false`, matching group `foo` GID 1000.
  - System users map to corresponding low-numbered system groups.
- **Dependencies**:
  - Cross-referenced by group tools for primary GID consistency.
  - Complements `/etc/shadow` for password-account pairing.
- **Integration role**:
  - Not the primary fault source; supports `grpck` execution context so only intended `gshadow` defect is exercised.
- **Risks**:
  - If `foo` user/group mapping diverges, failures may appear unrelated to missing gshadow field.
- **Study notes**:
  - Presence of `foo` in passwd reinforces that deleting/fixing `foo` in `gshadow` should be a structural correction, not account removal logic.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/config/etc/shadow`

- **Purpose**: Shadow password fixture paired with passwd entries; provides complete account-password metadata for test isolation.
- **Important symbols/config**:
  - Standard 9-field shadow lines.
  - Mix of locked (`*`, `!`) and hashed password states (notably `root` has hash).
  - Includes `foo:!:`... entry, matching passwd user `foo`.
- **Dependencies**:
  - Must stay aligned with `/etc/passwd` usernames.
  - Indirectly relevant to environment sanity; `grpck` focus remains group/gshadow.
- **Integration role**:
  - Secondary support fixture ensuring account database is coherent while group database integrity is tested.
- **Risks**:
  - Username drift between passwd/shadow can introduce unrelated diagnostic noise in broader check tools.
- **Study notes**:
  - No obvious malformed shadow rows; this file appears intentionally clean for this specific `grpck` case.

