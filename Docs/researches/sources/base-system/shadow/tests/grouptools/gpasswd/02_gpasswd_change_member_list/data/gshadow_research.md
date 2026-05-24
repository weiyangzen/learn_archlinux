# Research: sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/data/gshadow

Source group: `group-005753-d96a5003cb16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/data/group`

- **Purpose**: Test fixture representing an `/etc/group`-style baseline before `gpasswd` member-list mutation tests run.
- **Important symbols/configuration**:
  - Canonical group record format: `group_name:password_field:gid:member_list`.
  - Most entries are system groups with fixed low GIDs; `foo:x:1000:` is the non-system test group.
  - Member lists are empty for all groups, including `foo`.
- **Dependencies**:
  - Parsed by the shadow test harness and/or `gpasswd` tooling under `tests/grouptools/gpasswd/...`.
  - Paired with the matching `gshadow` fixture in the same test case directory.
- **Integration role**:
  - Acts as the authoritative starting state for group membership changes.
  - Lets the test isolate behavior of adding/removing members from an initially empty membership set.
- **Risks**:
  - Empty-member baseline may miss regressions that occur when pre-existing members must be preserved/merged.
  - Fixture assumes stable textual ordering and IDs; brittle if tests compare whole-file diffs.
- **Study notes**:
  - `foo` is likely the primary mutation target.
  - Presence of realistic system groups improves parser realism versus a minimal synthetic file.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/data/gshadow`

- **Purpose**: Companion fixture for `/etc/gshadow` state used alongside the `group` fixture during `gpasswd` member-list tests.
- **Important symbols/configuration**:
  - Record format: `group_name:password_field:admins:members`.
  - Admin and member columns are empty across entries (`::` tail).
  - Password field is mostly `*`, with `x` for `crontab` and `Debian-exim` (mixed fixture values).
- **Dependencies**:
  - Must stay aligned by group name with the paired `group` file.
  - Consumed by tests validating synchronized updates between group/gshadow data paths.
- **Integration role**:
  - Provides shadow-group metadata source so `gpasswd` operations can be checked for correct dual-file behavior.
  - Ensures member-list changes are tested where gshadow entries exist but start empty.
- **Risks**:
  - Mixed `*`/`x` password markers could cause confusion if test expectations implicitly assume one convention.
  - Like the `group` fixture, no pre-populated admins/members means limited coverage of merge/conflict cases.
- **Study notes**:
  - Key invariant to watch in related tests: group names and line correspondence between `group` and `gshadow`.
  - Useful baseline for studying how `gpasswd` writes membership fields without unrelated admin/password churn.

