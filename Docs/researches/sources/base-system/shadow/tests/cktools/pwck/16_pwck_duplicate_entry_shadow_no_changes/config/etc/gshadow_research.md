# Research: sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/config/etc/gshadow

Source group: `group-004981-75c3ed4e5ee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/config/etc/group`

- **Purpose**: Baseline group database fixture for a `pwck` test case; provides normal-looking `/etc/group` content while another file (`shadow`) carries the fault condition.
- **Important symbols/config**:
  - Standard group record format: `name:passwd:GID:members`.
  - Includes system groups plus `foo:x:1000:` as the user’s primary group.
  - `users:x:100:` and `nogroup:x:65534:` present as common boundary/reference GIDs.
- **Dependencies**:
  - Should align with `gshadow` group names one-to-one.
  - User primary GIDs in `passwd` should exist here (e.g., `foo` with GID `1000`).
- **Integration role**: Acts as a “no extra anomalies” control so the test can isolate behavior for duplicate entries in `/etc/shadow`.
- **Risks**:
  - If edited out of sync with `gshadow`/`passwd`, test failures may come from unrelated consistency checks.
- **Study notes**: This file appears intentionally clean; the scenario’s trigger is not in `group`.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same test.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no direct password use); `crontab` and `Debian-exim` use `x`.
  - Contains `foo:*::` matching the group file.
- **Dependencies**:
  - Group names should match `/etc/group` entries.
  - Used by account-check tooling when validating group/shadow-group consistency.
- **Integration role**: Keeps group-shadow data valid so duplicate-shadow-user handling can be tested without group-layer noise.
- **Risks**:
  - Password-field marker differences (`*` vs `x`) can matter in strict parsers, but here they look intentional and conventional.
- **Study notes**: No duplicate entries here; this reinforces that the targeted defect is user-shadow duplication.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/config/etc/passwd`

- **Purpose**: User account fixture feeding `pwck` with a small, consistent `/etc/passwd`.
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Includes `foo:x:1000:1000::/home:/bin/sh`.
  - System/service users present with expected low UIDs and `/bin/sh`-style shells.
- **Dependencies**:
  - `foo` must map to `foo` group GID `1000` in `/etc/group`.
  - Each passwd username is expected to have a corresponding shadow entry.
- **Integration role**: Provides a single `foo` passwd identity against which duplicate `foo` lines in `/etc/shadow` can be detected.
- **Risks**:
  - `foo` has empty GECOS and generic `/home`; unusual but valid for fixtures.
  - Any added passwd anomalies would confound this test’s narrow scope.
- **Study notes**: The intended mismatch is cardinality: one `foo` in passwd, two in shadow.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/config/etc/shadow`

- **Purpose**: Core fault-injection fixture for the case: duplicate shadow entry with expected “no changes” behavior.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Contains **two identical `foo:!:` lines** (locked account marker `!`), creating the duplicate condition.
  - Other accounts use `*` or hashed root password; aging fields are populated.
- **Dependencies**:
  - Usernames should correspond to `/etc/passwd`; duplicate `foo` violates uniqueness assumption.
  - `pwck` test harness likely asserts reporting/exit behavior without auto-rewrite (as implied by directory name).
- **Integration role**: This is the decisive input that drives the test outcome for duplicate shadow entries.
- **Risks**:
  - Duplicate principal rows can cause nondeterministic account-resolution behavior in some consumers.
  - If tooling silently rewrites files, this fixture would detect unintended mutation.
- **Study notes**: The duplicate is exact-content duplication, useful for checking detection logic independent of field-difference conflict resolution.

