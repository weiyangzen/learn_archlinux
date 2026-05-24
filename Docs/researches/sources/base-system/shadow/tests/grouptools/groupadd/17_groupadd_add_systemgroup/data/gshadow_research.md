# Research: sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/data/gshadow

Source group: `group-006077-a7c3c2159082`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/data/group`

**Purpose**
- Fixture for a `groupadd` system-group test case (`17_groupadd_add_systemgroup`), acting as a mock `/etc/group` input state.

**Important symbols / configuration**
- Standard group-file format: `name:passwd_placeholder:gid:members`.
- Contains many baseline system groups with low GIDs (`0`..`60`), plus:
  - `users:x:100:`
  - `crontab:x:101:`
  - `Debian-exim:x:102:`
  - `foo:x:999:`
- `nogroup:x:65534:` represents the high “nobody/nogroup” style sentinel.

**Dependencies**
- Parsed by shadow `groupadd` test harness and libc/group parsing logic expecting canonical `/etc/group` syntax.
- Must stay consistent with paired `gshadow` fixture for group-name coverage.

**Integration role**
- Provides pre-operation group namespace and GID occupancy map for allocation/collision behavior during system-group creation.
- Presence of `foo` at GID `999` likely constrains max-end system GID behavior (inference from filename + data).

**Risks**
- If `group`/`gshadow` diverge, test may fail for reasons unrelated to allocation logic.
- Hardcoded distro-flavored group set (e.g., `Debian-exim`) can make assumptions brittle if reused outside this test scope.
- Any accidental reordering or syntax drift can change deterministic parser/test outcomes.

**Study notes**
- Focus on how `groupadd -r` chooses GIDs when low system IDs and boundary-like IDs are already occupied.
- Track whether test expects first free ID, highest free ID, or policy-driven range behavior.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/data/gshadow`

**Purpose**
- Companion fixture for mock `/etc/gshadow`, aligned to the same group namespace as the `group` file.

**Important symbols / configuration**
- `gshadow` format: `name:password:admins:members`.
- Most entries use `*` (locked/disabled group password field style), while:
  - `crontab:x::`
  - `Debian-exim:x::`
  - `foo:!::` (`!` commonly indicates locked password entry style).
- Group names mirror the `group` fixture one-to-one.

**Dependencies**
- Consumed by shadow tools/tests that verify synchronized updates between `/etc/group` and `/etc/gshadow`.
- Relies on strict line syntax and matching group-name set with `data/group`.

**Integration role**
- Ensures test exercises not only GID allocation but also shadow-group metadata handling during `groupadd`.
- Serves as consistency anchor so creation/update paths can be validated across both databases.

**Risks**
- Password marker differences (`*`, `x`, `!`) may influence code paths; unintended edits can change semantics.
- Missing or extra group entries relative to `group` can create false negatives/positives.
- Empty admin/member fields are meaningful; formatting mistakes can silently alter parse behavior.

**Study notes**
- Compare expected post-test updates in both files, not just new line in `group`.
- Check whether test asserts exact password marker propagation for newly created system groups.

