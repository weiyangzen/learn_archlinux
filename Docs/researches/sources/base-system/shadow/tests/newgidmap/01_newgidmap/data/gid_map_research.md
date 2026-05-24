# Research: sources/base-system/shadow/tests/newgidmap/01_newgidmap/data/gid_map

Source group: `group-006588-dbbda418edeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newgidmap/01_newgidmap/data/gid_map`

**Purpose**
- Test fixture data for `newgidmap` behavior, likely consumed by a Shadow test case (`01_newgidmap`) to validate writing/parsing of a GID mapping table.

**Important symbols / configuration**
- Two mapping rows in kernel-style `gid_map` format:  
  `inside_gid  outside_gid  length`
- Entries:
  - `0 -> 1000` for range length `1`
  - `1 -> 1000000` for range length `1000`
- This encodes a split mapping: root-in-namespace mapped to a single host GID, then a large subordinate range.

**Dependencies**
- Depends on `newgidmap` test harness logic that reads this file as input/expected data.
- Semantics depend on Linux user namespace `gid_map` conventions.

**Integration role**
- Acts as deterministic test data in the `shadow` test tree.
- Helps verify that tooling accepts multi-line mappings and correct range sizes/offsets.

**Risks / edge considerations**
- If parser/tokenization is whitespace-sensitive, alignment spaces could matter in brittle tests.
- Large second range (`1000`) may expose off-by-one or overlap validation issues.
- Mapping assumptions (e.g., availability of subordinate GID range like `1000000+`) can fail in constrained CI/runtime setups.

**Study notes**
- Treat this as declarative fixture, not executable logic.
- When analyzing related tests, compare against expected `newgidmap` CLI arguments and kernel `gid_map` constraints (non-overlap, ordered ranges, permissions).

