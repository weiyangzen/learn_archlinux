# Research: sources/base-system/shadow/tests/cktools/grpck/10_grpck_missing_field_group_local/data/gshadow

Source group: `group-004866-84a7e67710f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/10_grpck_missing_field_group_local/data/group`

- **Purpose**: Fixture for `grpck` test case `10_grpck_missing_field_group_local`; represents a local-style `/etc/group` dataset.
- **Important symbols/configuration**:
  - Standard group schema appears used: `group_name:passwd_field:gid:member_list`.
  - System/default groups (`root`, `daemon`, `bin`, …) plus `crontab` and `Debian-exim`.
  - All listed entries show empty member lists (trailing `:`).
- **Dependencies**:
  - Consumed by shadow test tooling under `tests/cktools/grpck`.
  - Semantically tied to `grpck` field-count/format validation and likely comparison against paired `gshadow` fixture.
- **Integration role**:
  - Acts as the primary group database input for this scenario; likely loaded as the “local” group source during test execution.
  - Works together with sibling `data/gshadow` to validate consistency and parsing behavior.
- **Risks / edge observations**:
  - No clearly malformed line is visible in this file alone; if this case targets “missing field,” the trigger may depend on harness behavior, parser mode, or cross-file checks rather than obvious syntax here.
  - Trailing blank line could matter only if parser/test is strict about final newline handling.
- **Study notes**:
  - Verify test driver expectations for “missing field” (field-count rule, local backend mode, or specific line mutation in setup).
  - Compare with neighboring `grpck` test cases to identify what delta defines this scenario.

### `sources/base-system/shadow/tests/cktools/grpck/10_grpck_missing_field_group_local/data/gshadow`

- **Purpose**: Companion fixture for local-style `/etc/gshadow` data used in the same `grpck` test case.
- **Important symbols/configuration**:
  - Expected schema: `group_name:passwd:admins:members`.
  - Most entries use `*` in password field; `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty for all entries (`::` suffix pattern).
- **Dependencies**:
  - Parsed by shadow account/group consistency checks in the `grpck` test framework.
  - Logically coupled to the `group` fixture: group-name coverage appears aligned.
- **Integration role**:
  - Supplies shadow-group metadata for consistency/validation logic when `grpck` checks local files.
  - Enables cross-file matching tests (group presence and field structure alignment).
- **Risks / edge observations**:
  - Like `group`, no obvious per-line missing-field defect is explicit here.
  - Mixed `*` vs `x` password markers may be intentional and relevant to validation paths.
- **Study notes**:
  - Confirm whether this case exercises parser strictness in `group` only, `gshadow` only, or pairwise consistency.
  - Check expected test output to determine which exact record/field is considered “missing.”

