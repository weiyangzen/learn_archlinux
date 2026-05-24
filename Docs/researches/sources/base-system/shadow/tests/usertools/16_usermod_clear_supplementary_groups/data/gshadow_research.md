# Research: sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/data/gshadow

Source group: `group-007373-400befe73610`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/data/group`
- **Purpose:** Fixture for `/etc/group` state used by the `usermod_clear_supplementary_groups` test case.
- **Important symbols/configuration:** Standard 4-field group records: `name:passwd:gid:members`.  
  `foo:x:1000:` exists as a group, and user `foo` is listed as a supplementary member in:
  - `disk:x:6:foo`
  - `fax:x:21:foo`
  - `cdrom:x:24:foo`
- **Dependencies:** Must stay consistent with paired `gshadow` fixture so membership semantics match across both files.
- **Integration role:** Provides the pre-operation baseline where `foo` has explicit supplementary memberships; test logic can assert those memberships are removed/updated after `usermod` behavior under test.
- **Risks:**  
  - If `group` and `gshadow` drift, test outcomes may be ambiguous or tool-dependent.  
  - Reusing distro-like defaults may hide assumptions (GIDs, default groups) if parser behavior changes.
- **Study notes:** Focus on membership column changes for `foo`; many other entries are background noise for realism.

### `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups/data/gshadow`
- **Purpose:** Fixture for `/etc/gshadow` companion state to the `group` file in the same test.
- **Important symbols/configuration:** Standard 4-field gshadow records: `name:passwd:admins:members`.  
  Matching supplementary membership for `foo` appears in:
  - `disk:*:foo:` (here `foo` is in admin field)
  - `fax:*:foo:`
  - `cdrom:*:foo:`
  Most other groups are locked (`*`) with empty admin/member fields.
- **Dependencies:** Paired with `group`; shadow tools may read/write both files and expect synchronized membership/ownership semantics.
- **Integration role:** Ensures the test validates not only `/etc/group` updates but also shadow-group side effects when clearing supplementary associations.
- **Risks:**  
  - Placement of `foo` in the **admin** field (3rd field) vs member field (4th) can affect interpretation if test expects one specifically.  
  - Inconsistent password markers (`*` vs `x`) across entries may matter for strict validators.
- **Study notes:** Verify whether the tested `usermod` path clears admin-field associations too, not just member-field associations.

