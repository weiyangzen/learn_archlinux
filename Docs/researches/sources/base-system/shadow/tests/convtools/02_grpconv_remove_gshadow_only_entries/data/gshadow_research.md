# Research: sources/base-system/shadow/tests/convtools/02_grpconv_remove_gshadow_only_entries/data/gshadow

Source group: `group-005034-035447d4033d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/02_grpconv_remove_gshadow_only_entries/data/gshadow`

### Purpose
Test fixture for `shadow` convtools behavior around `grpconv`: it represents a `gshadow` state where at least one group exists only in `gshadow` (not in `group`), so the test can verify removal/synchronization logic.

### Important symbols / configuration
- Format is standard `gshadow`: `group:password:admins:members`.
- Most entries are locked (`*`) with empty admin/member fields.
- Notable records:
  - `users:*::foo` includes member `foo`.
  - `crontab:x::` and `Debian-exim:x::` use `x` password placeholder style.
  - `foo:*::` appears as an extra group entry likely intended to be “gshadow-only” for cleanup validation.

### Dependencies
- Depends on Linux shadow suite semantics for `gshadow` parsing.
- Coupled to companion test data (likely `group` file in same test case) to establish mismatch conditions.
- Consumed by test harness for `grpconv` conversion/sync behavior.

### Integration role
- Acts as input state for test `02_grpconv_remove_gshadow_only_entries`.
- Validates repository behavior that `grpconv` removes or reconciles entries present only in `gshadow`.
- Supports regression coverage for account/group database consistency.

### Risks
- Fixture realism is distro-flavored (`Debian-exim`, `nogroup`), which may hide assumptions if reused broadly.
- If companion `group` fixture changes, this file can silently stop testing the intended edge case.
- Sparse comments/metadata in fixture make intent less explicit for future maintainers.

### Study notes
- Verify this fixture against the matching `group` fixture to confirm which entry is intentionally orphaned.
- Check expected-output files to determine whether orphan entries are removed, preserved, or transformed.
- Compare with adjacent convtools tests to map full `grpconv` reconciliation rules (password marker handling, member/admin field preservation).

