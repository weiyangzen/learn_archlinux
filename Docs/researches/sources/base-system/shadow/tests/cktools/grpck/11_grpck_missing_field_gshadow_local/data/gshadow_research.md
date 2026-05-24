# Research: sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/data/gshadow

Source group: `group-004869-854e1db07e3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `data/group`
- **Purpose:** Expected post-run `group` file for `grpck` test `11_grpck_missing_field_gshadow_local`; serves as a stable oracle after `grpck tmp/group tmp/gshadow`.
- **Important symbols/configuration:**
  - Standard 4-field group entries: `name:passwd:GID:members`.
  - Contains many baseline system groups plus test group `foo:x:1000:`.
  - Uses `x` in password field (shadowed group passwords).
- **Dependencies:** Consumed by test harness comparison (`compare_file.pl`) after expect-driven `grpck` interaction.
- **Integration role:** Confirms `grpck` did **not** alter group structure/GIDs while fixing corresponding `gshadow` issues.
- **Risks:** Fixture is strict and distro-profile-specific (set of system groups/GIDs); any upstream baseline drift breaks test expectations.
- **Study notes:** Key invariant is cross-file consistency with `gshadow` (same group names, valid field counts in both files).

### `data/gshadow`
- **Purpose:** Expected corrected `gshadow` output after `grpck` repairs malformed/missing entries in the local tmp copy.
- **Important symbols/configuration:**
  - 4-field shadow-group format: `name:passwd:admins:members`.
  - Final `foo` line is valid: `foo:x::` (explicit empty admin/member fields).
  - Most system entries use locked password marker `*`; some use `x` (`crontab`, `Debian-exim`, `foo`) as fixture choice.
- **Dependencies:** Paired with `data/group`; validates `grpck`’s interactive fix path (add missing group entry, remove invalid short-field entry).
- **Integration role:** Primary artifact proving this test case’s target behavior: field-count validation and rewrite of `gshadow`.
- **Risks:** Password marker differences (`*` vs `x`) are semantically sensitive and can cause false negatives if normalization changes in `grpck`.
- **Study notes:** This file captures the exact “good” shape after repair, so it is the clearest reference for expected parser/output normalization.

### `data/shadow`
- **Purpose:** Control fixture for user shadow passwords/aging; ensures `grpck` scenario does not perturb unrelated account databases.
- **Important symbols/configuration:**
  - Standard 9-field `/etc/shadow` lines with aging values.
  - Mix of locked (`*`, `!`) and hashed (`root:$1$...`) password states.
  - Includes test user `foo:!:` and service user `Debian-exim:!:` entries.
- **Dependencies:** Compared by harness against system `shadow` after test run.
- **Integration role:** Regression guard: validates isolation of group-check tooling from user password database.
- **Risks:** Aging/date fields are static fixture values; if test setup mutates them, comparisons become brittle.
- **Study notes:** Useful to distinguish tool boundaries: `grpck` exercises group/gshadow integrity, while `shadow` remains unchanged by design in this case.

