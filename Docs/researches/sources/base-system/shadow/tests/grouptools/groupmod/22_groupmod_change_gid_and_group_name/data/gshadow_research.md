# Research: sources/base-system/shadow/tests/grouptools/groupmod/22_groupmod_change_gid_and_group_name/data/gshadow

Source group: `group-006246-952f2ccf32e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/22_groupmod_change_gid_and_group_name/data/group`

**Purpose**
- Test fixture for `/etc/group` used by `groupmod` test case `22_groupmod_change_gid_and_group_name`.
- Provides a realistic baseline of system groups plus a custom target group (`foo2`) to mutate.

**Important symbols/config**
- Record format: `group_name:passwd_field:gid:members`.
- `foo2:x:1001:` is the likely subject for rename + GID change assertions.
- Many canonical low-numbered system groups (`root`, `daemon`, `users`, `nogroup`, etc.) act as collision/existence checks.
- `x` in passwd field indicates shadow group password data is expected in `gshadow`.

**Dependencies**
- Semantically paired with the matching `data/gshadow` fixture.
- Consumed by shadow test harness for `groupmod` behavior validation.

**Integration role**
- Source-of-truth for group names/GIDs before running `groupmod`.
- Enables verification that both name and numeric GID changes are applied correctly and safely.

**Risks**
- GID collision risk if test changes to an existing ID in fixture.
- Name collision risk if rename targets an existing group name.
- If fixture and expected outputs diverge, failures may look like `groupmod` regressions when they are test-data issues.

**Study notes**
- Focus on how `foo2` is transformed and whether all references remain consistent post-change.
- Check whether test expects preservation of empty member lists.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/22_groupmod_change_gid_and_group_name/data/gshadow`

**Purpose**
- Companion test fixture for `/etc/gshadow` in the same `groupmod` scenario.
- Ensures secure-group metadata tracks the same group namespace as `group`.

**Important symbols/config**
- Record format: `group_name:passwd_field:admins:members`.
- Includes `foo2:*::` matching the target group in `group`.
- Most entries use `*` in password field (disabled/locked group password), while a few (`crontab`, `Debian-exim`) use `x`, which may be intentional fixture variation.

**Dependencies**
- Must stay name-synchronized with `data/group`.
- Read/updated by shadow tools when group identity changes.

**Integration role**
- Validates that `groupmod` propagates rename operations into gshadow-side metadata, not just `/etc/group`.
- Helps catch partial-update bugs across dual database files.

**Risks**
- Desynchronization between `group` and `gshadow` names after rename is a key consistency failure mode.
- Unexpected handling of `*` vs `x` password markers could affect edge-case assertions.

**Study notes**
- Compare pre/post states for `foo2` in both files together; correctness is cross-file, not single-file.
- In this fixture, admins/members are empty throughout, so test scope is identity mutation, not membership migration.

