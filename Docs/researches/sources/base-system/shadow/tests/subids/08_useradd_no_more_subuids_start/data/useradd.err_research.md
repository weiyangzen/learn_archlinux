# Research: sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/data/useradd.err

Source group: `group-007009-1da35f347d8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/data/useradd.err`

### Purpose
Expected stderr fixture for a `useradd` failure-path test in Shadow’s `subids` suite. It captures the exact error text when subordinate UID allocation cannot find a unique range.

### Important Symbols / Configuration
- Literal error lines (order matters):
  1. `useradd: Can't get unique subordinate UID range`
  2. `useradd: can't create subordinate user IDs`
- This file is effectively part of test oracle data; matching is likely strict or near-strict (including capitalization/punctuation differences between lines).

### Dependencies
- Depends on `useradd` runtime behavior in Shadow utilities, specifically subordinate ID allocation logic.
- Implicitly tied to test harness comparison logic in `tests/subids/...` (exact comparator not shown here).

### Integration Role
- Used by test `08_useradd_no_more_subuids_start` as the expected stderr output when no valid subordinate UID range remains.
- Helps guard regression in both:
  - failure detection path, and
  - user-facing diagnostics.

### Risks
- Fragile to message wording changes (especially capitalization: `Can't` vs `can't`).
- Locale/i18n differences could break tests if stderr is translated.
- If harness expects exact newline behavior, even minor formatting changes may fail test.

### Study Notes
- The two-line sequence suggests layered failure reporting: allocator failure first, then higher-level subordinate ID creation failure.
- When reviewing related code, focus on subordinate UID range uniqueness checks and error propagation from allocator to `useradd` command handler.

