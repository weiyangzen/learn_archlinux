# Research: sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/data/group

Source group: `group-005813-ffc2fc74385b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/data/group`

**Purpose**
- Test fixture representing an `/etc/group` file for `gpasswd` behavior when changing group members **without** a `gshadow` file (per directory name).

**Important symbols / configuration**
- Standard 4-field group format: `group_name:passwd_placeholder:GID:member_list`.
- `x` in field 2 indicates password entry expected elsewhere (normally `gshadow`), which is intentionally absent in this test scenario.
- Key test-relevant entries:
  - `users:x:100:foo` (explicit member list containing `foo`).
  - `foo:x:1000:` (group named `foo`, no members).
- Contains many system groups (`root`, `sudo`, `shadow`, etc.) to simulate realistic baseline data.

**Dependencies**
- Parsed by shadow suite tooling / `gpasswd` test harness as input state.
- Logically paired with other fixture files in the same test case directory (especially the intentionally missing `gshadow` counterpart).

**Integration role**
- Provides canonical initial group database for the test case validating member-list update semantics when `gshadow` is unavailable.
- Ensures test exercises fallback/update behavior against `/etc/group` member field.

**Risks / edge considerations**
- Username/group-name overlap (`foo` exists as member name and as group name) can expose parser or lookup ambiguities if code is careless.
- If tests assume `gshadow` presence despite this fixture setup, behavior may diverge across implementations.
- Broad system-group set may hide which exact group is target unless test driver is explicit.

**Study notes**
- Focus on how `gpasswd` writes back membership changes to field 4 in `/etc/group` when secure group metadata file is missing.
- Track whether membership normalization/deduplication occurs and whether non-target groups remain byte-stable.

