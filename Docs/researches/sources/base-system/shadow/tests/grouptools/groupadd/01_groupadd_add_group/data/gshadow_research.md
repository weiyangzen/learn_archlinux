# Research: sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/data/gshadow

Source group: `group-006014-7f6d25f11731`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/data/group`

**Purpose**
- Test fixture representing an initial `/etc/group` state before `groupadd` runs in `01_groupadd_add_group`.

**Important symbols / configuration**
- Colon-delimited group records: `name:passwd_placeholder:gid:members`.
- Includes a realistic Debian-like baseline of system and regular groups.
- Notable IDs/patterns:
  - Low system GIDs (`root`=0, `daemon`=1, etc.).
  - `users:x:100:` then local/service-style entries above 100 (`crontab` 101, `Debian-exim` 102, `foo` 103).
  - `nogroup:x:65534:` high sentinel-style GID.

**Dependencies**
- Consumed by shadow/group tooling parser logic (`groupadd`, likely via libc/shadow parsing helpers).
- Depends on test harness treating this file as authoritative input state.

**Integration role**
- Serves as baseline data to validate group creation behavior (new name/GID allocation, collision handling, output ordering/preservation).

**Risks**
- Tests may become brittle if they assume exact ordering, exact GID selection policy, or distro-specific baseline groups.
- Presence of preexisting `foo` at GID 103 can affect “next free GID” expectations.

**Study notes**
- Good fixture for checking nontrivial GID space (gaps + high sentinel).
- Empty member lists everywhere simplifies focus to creation logic rather than membership merge behavior.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow` matching the `group` file’s group set in the same test case.

**Important symbols / configuration**
- Colon-delimited gshadow records: `name:passwd:admins:members`.
- Password field uses mixed lock/placeholder states:
  - `*` for most system groups.
  - `x` for `crontab` and `Debian-exim`.
  - `!` for `foo`.
- Admin/member fields are empty throughout (`::`).

**Dependencies**
- Read/written by shadow’s secure group database handling during `groupadd`.
- Must remain synchronized with `group` fixture names to avoid parser/update inconsistencies.

**Integration role**
- Validates that `groupadd` updates both group databases consistently, not just `/etc/group`.

**Risks**
- Mismatch between `group` and `gshadow` entries can cause false failures unrelated to target behavior.
- Mixed password markers may mask or expose edge-case logic if parser semantics change.

**Study notes**
- Useful for testing compatibility across differing existing gshadow password markers.
- Since admin/member lists are empty, this fixture isolates group record creation/update mechanics.

