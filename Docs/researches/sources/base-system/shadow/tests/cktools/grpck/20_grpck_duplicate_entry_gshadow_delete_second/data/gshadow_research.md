# Research: sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/data/gshadow

Source group: `group-004894-132868deb559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/data/gshadow`

### Purpose
Test fixture input for `grpck`/`gshadow` consistency checks in Shadow’s `cktools` tests, specifically a scenario named `duplicate_entry_gshadow_delete_second`.

### Important Symbols / Configuration
- File format follows `gshadow` records: `group:password:admins:members`.
- Most entries are system groups with locked password marker `*` and empty admin/member fields.
- Notable non-empty member field:
  - `foo:*::daemon` (member list includes `daemon`).
- Some entries use `x` in password field (`crontab`, `Debian-exim`) instead of `*`, which is relevant for parser/validation behavior in tests.

### Dependencies
- Consumed by Shadow test tooling for `grpck` (and likely related `pwck`/`grck` harness scripts).
- Semantically tied to companion fixture files in the same test case (typically `group`, maybe expected-output files).

### Integration Role
- Acts as baseline `gshadow` state for a duplicate-handling test flow.
- The case name implies `grpck` is expected to resolve a duplicate by deleting the second occurrence; this file is one part of that scenario’s dataset.

### Risks / Edge Cases
- No obvious duplicate group name appears in this fragment alone, so duplicate context is likely cross-file or in another stage of the fixture.
- Mixed password markers (`*` vs `x`) can expose parser assumptions if code incorrectly treats them as equivalent.
- Empty admin/member fields across many lines stress default/empty-field handling.

### Study Notes
- When reviewing this test, inspect sibling fixture files and expected outputs to locate where the duplicate actually exists and how “delete second” is asserted.
- Verify whether the test checks both structural validity and exact output ordering/content after `grpck` modifications.

