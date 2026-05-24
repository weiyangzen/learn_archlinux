# Research: sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/data/usage.out

Source group: `group-007828-8f2ba18e03ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/data/usage.out`

**Purpose**
- Captures the expected stderr message for a `useradd` negative test case where the username is invalid (`user:name`).

**Important symbols / configuration**
- Literal output under test: `useradd: invalid user name 'user:name'`.
- Invalid character demonstrated: `:` inside username.
- This file is likely used as a golden output fixture (exact string match).

**Dependencies**
- Depends on `useradd` validation behavior from the Shadow `usertools` implementation.
- Depends on test harness comparison logic (not shown) that checks command output against this file.

**Integration role**
- Serves as assertion data for test `33_useradd_usage_invalid_username`, verifying input validation and user-facing error text consistency.
- Helps prevent regressions in username parsing rules or error formatting.

**Risks**
- Brittle to wording, punctuation, capitalization, or quoting changes in `useradd` diagnostics.
- Locale/i18n changes could break exact match if tests are not forced to `C` locale.
- If validation rules evolve, fixture may become outdated.

**Study notes**
- Treat this as a contract fixture: exact bytes matter.
- Related files to inspect next for full context: the test driver script and invocation arguments for this case.
- When modifying diagnostics, update fixture and confirm policy expectations for invalid username characters.

