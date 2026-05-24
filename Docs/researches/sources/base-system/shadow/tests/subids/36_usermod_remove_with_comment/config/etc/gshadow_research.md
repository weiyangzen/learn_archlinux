# Research: sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config/etc/gshadow

Source group: `group-007119-a15fda7f8018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config/etc/group`
- **Purpose**: Fixture `/etc/group` for a Shadow test case focused on `usermod` + subordinate ID handling.
- **Important config/symbols**: Standard `name:passwd:gid:members` format. Target account appears as `foo:x:1000:` and as a member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Must align with `passwd` (primary GID 1000 for `foo`) and partially with `gshadow`.
- **Integration role**: Provides group membership baseline to verify whether `usermod` operations affect only intended identity data.
- **Risks/edge cases**: Intentional-looking group/gshadow mismatches can expose tools that assume perfect sync.
- **Study notes**: Check expected post-operation fixtures to see if membership cleanup is part of this case or if only subid files are targeted.

### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config/etc/gshadow`
- **Purpose**: Fixture `/etc/gshadow` companion to `group`.
- **Important config/symbols**: `group:passwd:admins:members`. `foo` appears in admin/member slots for some groups (e.g., `fax:*:foo:foo`, `cdrom:*:foo:foo`) and as member-only in others.
- **Dependencies**: Logical peer of `group`; Shadow tools may read/update both.
- **Integration role**: Tests behavior when secure group metadata includes `foo` in multiple positions, including duplicates across admin/member fields.
- **Risks/edge cases**: Divergence from `/etc/group` membership may trigger reconciliation behavior in some commands.
- **Study notes**: Verify whether this test expects strict preservation of these irregularities or normalization after `usermod`.

### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config/etc/passwd`
- **Purpose**: Fixture `/etc/passwd` defining local users; includes target `foo`.
- **Important config/symbols**: `foo:x:1000:1000::/home/foo:/bin/false`; system accounts plus `Debian-exim`.
- **Dependencies**: Primary GID ties to `group` entry `foo:x:1000:`; username ties to `shadow`, `subuid`, and `subgid`.
- **Integration role**: Identity anchor for running `usermod` against a real account entry.
- **Risks/edge cases**: Empty GECOS/comment for `foo` (field 5 empty) means test name “with_comment” likely refers to comment lines in subid files, not passwd comment.
- **Study notes**: Confirm command invocation in the test script to determine whether account attributes besides subids are expected to change.

### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config/etc/shadow`
- **Purpose**: Fixture `/etc/shadow` for password aging/lock state.
- **Important config/symbols**: `foo:!:` (locked), `Debian-exim:!:`; most system accounts have `*`.
- **Dependencies**: Username set must match `passwd`.
- **Integration role**: Ensures user database is complete enough for `usermod` operations in test harness.
- **Risks/edge cases**: Locked account state avoids login-related side effects and keeps focus on account metadata updates.
- **Study notes**: Usually not central for subid removal, but mismatch here would invalidate account-level operations.

### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config/etc/subgid`
- **Purpose**: Core subordinate GID fixture for the test.
- **Important config/symbols**: Two identical mappings for `foo`:
  - `foo:100000:10000`
  - comment line `# This is a duplicate entry`
  - repeated identical mapping again.
- **Dependencies**: Parsed by Shadow subid logic used by `usermod`.
- **Integration role**: Explicitly tests duplicate-entry handling and comment-line preservation/processing during modification/removal.
- **Risks/edge cases**: Duplicate ranges can expose partial-delete bugs (removing only one line, mis-parsing comments, or over-deleting).
- **Study notes**: High-value file for this case; compare before/after exactly, including comment retention and line ordering.

### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config/etc/subuid`
- **Purpose**: Core subordinate UID fixture mirroring `subgid`.
- **Important config/symbols**: Same duplicate pattern and comment as `subgid`.
- **Dependencies**: Used alongside `subgid`; many operations should update both for symmetry.
- **Integration role**: Validates that `usermod` subuid handling is consistent with subgid handling under duplicate+comment conditions.
- **Risks/edge cases**: Asymmetric behavior between subuid/subgid paths is a common regression risk.
- **Study notes**: Treat as paired assertion surface with `subgid`; diffs should be checked in lockstep.

