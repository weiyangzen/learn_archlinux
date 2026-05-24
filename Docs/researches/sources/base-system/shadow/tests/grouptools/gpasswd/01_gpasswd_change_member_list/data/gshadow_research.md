# Research: sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/data/gshadow

Source group: `group-005749-08d08d6d00ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/data/group`

- **Purpose**: Seed `/etc/group`-style fixture for a `gpasswd` test that exercises member-list updates.
- **Key structure/symbols**: Each line is `group_name:passwd_placeholder:gid:member_list`.
- **Important configuration details**:
  - Most groups have empty member lists (final field empty), giving a clean baseline for add/remove member assertions.
  - Includes many standard system groups with low/static GIDs (`root:0`, `daemon:1`, etc.), plus `nogroup:65534`.
  - Includes non-core entries like `crontab:101`, `Debian-exim:102`, and test-relevant `foo:1000`.
- **Dependencies**:
  - Paired with `gshadow` fixture; group names must stay aligned across both files for shadow-utils tools.
  - Consumed by `gpasswd` test harness under `01_gpasswd_change_member_list`.
- **Integration role**: Represents the public group database state before test actions; `gpasswd` mutations should be reflected here (member field changes).
- **Risks/edge cases**:
  - Any name/GID mismatch vs `gshadow` can cause tool behavior differences or test failures.
  - Empty member lists may hide behavior that only appears with pre-existing comma-separated members.
- **Study notes**:
  - Track how the test modifies `foo` (or target group) and whether member ordering/format is normalized on write.
  - Compare pre/post file deltas to distinguish `group` member-field updates from `gshadow` admin/member updates.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/data/gshadow`

- **Purpose**: Seed `/etc/gshadow`-style fixture for the same `gpasswd` member-list test.
- **Key structure/symbols**: Each line is `group_name:encrypted_passwd:administrators:members`.
- **Important configuration details**:
  - Most entries use `*` as locked password marker and empty admin/member lists.
  - `crontab` and `Debian-exim` use `x` instead of `*`, which is a meaningful variant in this fixture.
  - `foo:*::` exists as the likely target group for membership edits.
- **Dependencies**:
  - Must correspond one-to-one with `group` entries; `gpasswd` typically updates both logical views.
  - Interacts with shadow-utils parsing/writing rules for gshadow format.
- **Integration role**: Represents protected group metadata state; validates whether `gpasswd` correctly writes member/admin fields in gshadow when changing membership.
- **Risks/edge cases**:
  - Inconsistent password markers (`*` vs `x`) could trigger code paths unrelated to member editing if parser/writer logic is strict.
  - Format sensitivity (empty fields, trailing colons) can break tests if serialization changes.
- **Study notes**:
  - Verify whether the test expects only `members` field changes or also normalization of password/admin fields.
  - Check if output preserves original marker style (`*`/`x`) or rewrites it during updates.

