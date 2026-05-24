# Research: sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/data/gshadow

Source group: `group-006030-f48b381d0bf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/data/group`

- **Purpose**: Static `/etc/group`-style fixture for `groupadd` test case `05_groupadd_set_GID`; provides a known pre-state before running GID assignment logic.
- **Important symbols/configuration**:
  - Record format is `group_name:passwd_field:GID:members`.
  - Mostly system groups with low numeric GIDs (`0..102`) plus `foo:x:1500:` as a non-system/high-GID baseline.
  - `nogroup` at `65534` anchors boundary/reserved behavior coverage.
- **Dependencies**:
  - Consumed by shadow test harness and `groupadd` tooling behavior under test.
  - Coupled with matching `gshadow` fixture entries (name parity expected).
- **Integration role**:
  - Establishes deterministic GID occupancy map so the test can verify explicit `groupadd -g <gid>` outcomes (success/failure/collision handling) against known existing IDs.
- **Risks**:
  - Test fragility if assumptions about “system” vs “regular” GID ranges differ across build configs.
  - Any mismatch with companion `gshadow` can cause failures unrelated to GID logic.
- **Study notes**:
  - Presence of Debian-flavored group names (`www-data`, `Debian-exim`) indicates distro-shaped fixture intent.
  - `foo` at GID `1500` is likely a deliberate anchor for non-default-range conflict/non-conflict scenarios.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/data/gshadow`

- **Purpose**: Companion `/etc/gshadow`-style fixture synchronized with the `group` file for the same `groupadd` GID test.
- **Important symbols/configuration**:
  - Record format is `group_name:passwd_field:admins:members`.
  - Most entries use `*` (locked/no direct group password), while some use `x` (`crontab`, `Debian-exim`) and `foo:!::` (explicitly disabled password marker).
  - Empty admin/member lists throughout keep focus on group metadata, not membership management.
- **Dependencies**:
  - Must remain name-aligned with `data/group`; shadow suite tools often require consistency between the two databases.
- **Integration role**:
  - Prevents side effects from missing/invalid shadow-group metadata when executing `groupadd` and validating GID-specific behavior.
- **Risks**:
  - Divergence from `group` entries can mask true GID test intent with database-consistency errors.
  - Password-field marker differences (`*`, `x`, `!`) can introduce behavior differences if test logic unintentionally touches auth-related paths.
- **Study notes**:
  - This file is primarily structural support for grouptools tests, not a membership/password policy scenario.
  - Keep edits minimal and mirrored with `group` unless the test explicitly targets `gshadow` semantics.

