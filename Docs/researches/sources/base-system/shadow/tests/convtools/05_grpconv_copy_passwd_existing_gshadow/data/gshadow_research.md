# Research: sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/data/gshadow

Source group: `group-005043-db05a154826d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/data/group`

- **Purpose**: Fixture input representing a `group` database for convtools test case `05_grpconv_copy_passwd_existing_gshadow`.
- **Important symbols/configuration**:
  - Standard `group` format: `name:passwd:gid:members`.
  - Most entries use `x` in passwd field (shadowed password marker pattern).
  - Notable memberships:
    - `users:x:100:foo`
  - Local/test account group:
    - `foo:x:1000:`
- **Dependencies**:
  - Paired with sibling `gshadow` fixture in same test case.
  - Parsed by shadow test tooling that expects valid `/etc/group`-style syntax.
- **Integration role**:
  - Baseline group definitions/GIDs for conversion behavior checks.
  - Provides member list alignment points against `gshadow` (e.g., `users` includes `foo` in both).
- **Risks / edge signals**:
  - Reused/system-like GIDs and names can hide ordering/merge assumptions in converters.
  - `x` everywhere means this file alone does not carry clear-text/group password material.
- **Study notes**:
  - Verify converter behavior for preserving member fields and GID mappings.
  - Compare post-conversion expectations especially for `foo`, `users`, `crontab`, `Debian-exim`.

### `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/data/gshadow`

- **Purpose**: Fixture representing existing `gshadow` state for the same conversion test.
- **Important symbols/configuration**:
  - Standard `gshadow` format: `name:passwd:admins:members`.
  - Most groups use `*` in passwd field (locked/no usable password pattern).
  - Divergent passwd cases:
    - `crontab:x::`
    - `Debian-exim:x::`
    - `foo:$1$foogroupPassword::`
  - Membership alignment:
    - `users:*::foo` matches `group` membership for `foo`.
- **Dependencies**:
  - Must stay name-aligned with entries in the paired `group` fixture.
  - Consumed by convtools test harness for “existing gshadow” scenario.
- **Integration role**:
  - Establishes pre-existing shadow-group password/admin/member records to test update/copy semantics when `gshadow` already exists.
- **Risks / edge signals**:
  - Mixed passwd markers (`*`, `x`, hash) are sensitive to tool interpretation and can cause unintended overwrite/preservation bugs.
  - If entry ordering or completeness assumptions exist, mismatch with `group` can produce false negatives.
- **Study notes**:
  - Focus verification on whether existing `gshadow` password states (especially `foo` hash and `x` entries) are preserved or transformed as intended by this specific test case.

