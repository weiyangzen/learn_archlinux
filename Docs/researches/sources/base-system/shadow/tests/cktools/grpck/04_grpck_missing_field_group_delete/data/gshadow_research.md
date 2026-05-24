# Research: sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/data/gshadow

Source group: `group-004850-8a2794a23f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/data/group`

- **Purpose**: Test fixture for `/etc/group`-style content used by `grpck` test case `04_grpck_missing_field_group_delete`.
- **Important symbols/config**:
  - Canonical 4-field `group` format is used throughout: `name:passwd:gid:members`.
  - All lines shown include trailing `:` (empty members list), e.g. `root:x:0:`.
  - System and service groups are present (`root`, `daemon`, `sudo`, `nogroup`, `crontab`, `Debian-exim`) with expected low/system GIDs and `65534` for `nogroup`.
- **Dependencies**:
  - Paired with the matching `gshadow` fixture in the same directory.
  - Consumed by shadow test tooling (`cktools/grpck`) and `grpck` parser/validation logic.
- **Integration role**:
  - Acts as the primary group database input for this scenario; test behavior likely compares parser/consistency outcomes against `gshadow`.
- **Risks / edge concerns**:
  - This snapshot appears syntactically complete; if the test’s “missing field” condition is injected later, field-splitting around trailing colons is a likely failure surface.
  - Any line count/order drift versus `gshadow` can trigger consistency errors unrelated to the intended case.
- **Study notes**:
  - Verify whether the test harness mutates this file at runtime (since filename suggests a missing-field delete case but static content looks valid).
  - Track whether `grpck` treats empty members as valid when field count is still 4.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/04_grpck_missing_field_group_delete/data/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for the same `grpck` test scenario.
- **Important symbols/config**:
  - 4-field `gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` in password field (`root:*::`), while `crontab` and `Debian-exim` use `x` (`crontab:x::`, `Debian-exim:x::`).
  - Admin/member fields are empty on all shown entries (`::` tail).
- **Dependencies**:
  - Must align with `data/group` names for cross-file consistency checks performed by `grpck`.
- **Integration role**:
  - Provides shadow-group metadata for each group entry so the checker can validate synchronization and field integrity across both databases.
- **Risks / edge concerns**:
  - Divergence from `group` (missing/extra group names) can produce failures that mask the intended “missing field” behavior under test.
  - Password marker differences (`*` vs `x`) may be intentional; tests must avoid overconstraining this unless explicitly required.
- **Study notes**:
  - Confirm whether this file remains static while only `group` is corrupted/deleted in the scenario.
  - Inspect expected test output to determine if mismatch handling or pure format validation is the primary assertion.

