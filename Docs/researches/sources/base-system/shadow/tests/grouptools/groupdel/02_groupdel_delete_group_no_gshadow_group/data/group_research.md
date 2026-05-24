# Research: sources/base-system/shadow/tests/grouptools/groupdel/02_groupdel_delete_group_no_gshadow_group/data/group

Source group: `group-006124-cedd409e5caa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupdel/02_groupdel_delete_group_no_gshadow_group/data/group`

### Purpose
Static test fixture emulating an `/etc/group` file for the `groupdel` test case where a group is deleted while no matching `gshadow` group state is present.

### Important symbols / configuration
- Format: `group_name:x:GID:members`
- Uses `x` in password field (shadow-style placeholder).
- Contains many canonical system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
- All member lists are empty (`...:` at line end), so test behavior is about group records, not member cleanup.
- Key high GID sentinel: `nogroup:x:65534:` (common special group).

### Dependencies
- Parsed by shadow test tooling and `groupdel` logic as the primary group database input.
- Implicitly paired with other fixture files in the same test directory (not shown), especially the scenario “no gshadow group.”

### Integration role
- Acts as baseline pre-state for deletion.
- Test likely asserts:
  1. target group line is removed from this file,
  2. unrelated lines remain byte-stable/order-stable,
  3. operation succeeds even without corresponding `gshadow` entry handling.

### Risks / edge considerations
- Distro-specific fixture content (`Debian-exim`) can make assumptions less portable if reused outside this test.
- Empty membership everywhere means member-removal paths are not exercised.
- Any test depending on exact ordering or trailing newline can be brittle if fixture normalization changes.
- GID/name uniqueness is assumed; duplicate handling is not covered by this data.

### Study notes
- Read this as a deterministic input snapshot, not policy.
- For deeper coverage, compare with fixtures that include:
  - non-empty member lists,
  - duplicate/sparse GIDs,
  - explicit `gshadow` entries and mismatches.

