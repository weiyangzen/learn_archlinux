# Research: sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/data/gshadow

Source group: `group-007377-da61b4d09934`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/data/group)

- **Purpose**
  - Test fixture for `/etc/group` state before/after `usermod` supplementary-group operations using **numeric IDs**.
  - Establishes baseline memberships for user `foo` and privileged accounts (`root`) across many standard groups.

- **Important symbols/configuration**
  - Canonical group format: `name:passwd_placeholder:gid:members`.
  - Numeric GIDs are dense for system groups (`0..102`) plus `foo:x:1000:`.
  - `foo` is a member of selected supplementary groups (`bin`, `sys`, `proxy`), useful for verifying add/remove/replace behavior.
  - `root` appears in several admin-oriented groups (`sys`, `adm`, `lp`).

- **Dependencies**
  - Consumed by shadow test tooling around `usermod` and group database parsing.
  - Semantically tied to matching `gshadow` fixture; both must be interpreted together for full group metadata.

- **Integration role**
  - Acts as authoritative public group membership view for this test case.
  - Likely used to assert resulting memberships when `usermod -G`/`-aG` is invoked with numeric group identifiers.

- **Risks**
  - Any mismatch with paired `gshadow` can cause behavior differences depending on tool/path that reads one or both files.
  - Reordering/format changes can break fragile text-based assertions if tests diff raw files.

- **Study notes**
  - Track where the test checks memberships: direct file diff vs command output vs library lookup.
  - Verify whether numeric-group changes are validated by **GID resolution**, not just group names.

## [sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/data/gshadow)

- **Purpose**
  - Companion fixture for `/etc/gshadow`, providing secure-group metadata during the same `usermod` numerical supplementary-group test.

- **Important symbols/configuration**
  - gshadow format: `name:encrypted_passwd:admins:members`.
  - Most entries use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
  - `foo` appears in non-member/admin positions for some groups (e.g., `disk:*:foo:`, `fax:*:foo:`, `cdrom:*:foo:`), which differs from `/etc/group` member lists and may be intentional fixture complexity.

- **Dependencies**
  - Used with `/etc/group` by shadow utilities and consistency checks (`grpck`-style logic in broader toolchains).
  - Test harness likely stages both files to simulate realistic account databases.

- **Integration role**
  - Ensures `usermod` behavior is evaluated with both visible memberships and shadow-group metadata present.
  - Supports validating that supplementary-group updates do not unintentionally corrupt admin/member fields in `gshadow`.

- **Risks**
  - Divergence from `/etc/group` may be tolerated or flagged depending on code path; this can create brittle expectations.
  - Password-field marker differences (`*` vs `x`) can affect parsing/normalization assertions if tests assume uniform values.

- **Study notes**
  - Confirm whether this test asserts `gshadow` admin/member preservation explicitly or only final `/etc/group` memberships.
  - Check if numeric-group operations are expected to touch `admins` fields at all (usually they should not).

