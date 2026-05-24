# Research: sources/base-system/shadow/tests/cktools/grpck/35_grpck_duplicate_entry_group_NIS/data/group

Source group: `group-004941-71075ba1f6c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/35_grpck_duplicate_entry_group_NIS/data/group`

**Purpose**
- Test fixture for `grpck` in Shadow’s `cktools` suite, specifically case `35_grpck_duplicate_entry_group_NIS`.
- Provides a synthetic `/etc/group`-style file mixing normal local groups with NIS/compat markers.

**Important symbols / configuration**
- Standard group entries use 4-field format: `name:passwd:gid:members`.
- `+:::`: NIS inclusion marker (pull groups from NIS map in compat mode).
- `-bar:::`: NIS exclusion marker (exclude group `bar` from compat-imported set).
- `foo:x:1000:bin`: local group with member list (`bin` is a member username string here, not the group record itself).
- Presence of both local groups and `+/-` compat entries is the key configuration for this test.

**Dependencies**
- Consumed by Shadow test tooling around `grpck` (`cktools/grpck` harness).
- Behavior depends on parser/validation logic for `/etc/group` plus NIS compat syntax support.

**Integration role**
- Acts as input data for a regression/behavior test around duplicate-group handling when NIS compat entries are present.
- Likely validates that duplicate detection logic is correct under `+/-` semantics rather than plain local-only parsing.

**Risks / edge cases**
- Parsers that treat `+`/`-` lines as malformed local groups may produce false errors.
- Duplicate detection can be tricky when effective group namespace includes NIS-imported groups.
- Ambiguity risk if tools conflate member names with group names.

**Study notes**
- This file is intentionally close to a real Debian-style group file to make the test realistic.
- Focus review on how `grpck` expands/interprets compat entries before duplicate checks.
- For this case, meaningful analysis requires pairing this fixture with expected test output and driver script logic.

