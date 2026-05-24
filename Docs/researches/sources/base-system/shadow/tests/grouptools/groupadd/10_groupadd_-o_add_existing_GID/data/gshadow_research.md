# Research: sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/data/gshadow

Source group: `group-006049-1ea309a6d805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/data/group`

### Purpose
Seed `/etc/group` fixture for a `groupadd` test case targeting `-o` (allow non-unique GID).  
This file establishes pre-existing groups and GID collisions before the command under test runs.

### Important Symbols / Configuration
- Format: `name:password-field:gid:members`.
- Key test data:
  - `foo:x:1003:`
  - `bar:x:1003:`
- These two entries already share GID `1003`, which is the core precondition for testing non-unique GID behavior.
- Includes many baseline system groups (`root`, `daemon`, `users`, `nogroup`, etc.) to resemble a realistic distro group database.

### Dependencies
- Consumed by Shadow test harness as input state for `groupadd`.
- Semantically paired with matching [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/data/gshadow) fixture.
- Depends on NSS/group parsing rules used by Shadow utilities.

### Integration Role
- Acts as initial authoritative group database for this test scenario.
- Validates that `groupadd` behavior with duplicate GIDs is handled in an environment where duplicates already exist.

### Risks
- Divergence from `gshadow` entries can cause failures unrelated to `groupadd -o` logic.
- Changing/removing duplicate `1003` entries weakens or invalidates the target condition.
- Reordering or accidental format changes can break strict fixture comparisons in tests.

### Study Notes
- Focus on why duplicate GIDs are intentionally present.
- Compare expected post-test mutations against these initial `foo`/`bar` entries.
- Track whether test asserts on name uniqueness, GID uniqueness, or both.

---

## `sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/data/gshadow`

### Purpose
Companion `/etc/gshadow` fixture for the same `groupadd -o` duplicate-GID test case.  
Provides secure-group metadata aligned with the `group` fixture.

### Important Symbols / Configuration
- Format: `name:password:administrators:members`.
- Mirrors group names from `group` file, including:
  - `foo:*::`
  - `bar:!::`
- Password-field variation:
  - `*` (generally unusable/locked group password marker)
  - `!` (explicitly locked marker)
  - `x` appears for some entries (`crontab`, `Debian-exim`) in this fixture.

### Dependencies
- Must stay synchronized with `group` file names for shadow tools consistency checks.
- Used by Shadow test harness when commands touch both group and gshadow backends.

### Integration Role
- Ensures test environment includes realistic secure-group state, not just plain group records.
- Helps verify `groupadd` operations remain coherent across both databases when non-unique GIDs are involved.

### Risks
- Missing/misaligned entries relative to `group` can trigger integrity errors and mask intended test behavior.
- Altering `foo`/`bar` shadow states may unintentionally change expected side effects or validation paths.

### Study Notes
- Check whether this test expects gshadow to be updated for newly added duplicate-GID groups.
- Pay attention to consistency invariants: every group name should have a corresponding gshadow record.
- The `foo`/`bar` pairing is likely the key observation point for duplicate-GID lifecycle behavior.

