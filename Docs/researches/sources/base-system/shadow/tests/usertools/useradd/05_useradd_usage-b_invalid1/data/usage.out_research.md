# Research: sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/data/usage.out

Source group: `group-007716-e0cc22d6ada4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/data/usage.out`

**Purpose**
- Golden output fixture for a `useradd` negative test case (`usage-b_invalid1`), validating error handling when `-b` (base directory) is invalid.

**Important symbols / configuration**
- Exact expected stderr text:
  - `useradd: invalid base directory '/home/no:body'`
- The invalid value includes `:` (`/home/no:body`), likely exercising path validation rules for base directories.

**Dependencies**
- Consumed by the test harness under `shadow/tests/usertools/useradd/...`.
- Implicit dependency on `useradd` error message stability (wording/punctuation must match for strict comparisons).

**Integration role**
- Acts as assertion data: the test passes only if runtime output matches this file.
- Helps lock behavior for CLI diagnostics in the `shadow` user-management toolchain.

**Risks**
- Brittle against message text changes (localization, punctuation, prefix changes) even if behavior is still correct.
- If validation logic changes to allow/disallow different characters, fixture may become outdated.

**Study notes**
- Confirm in the paired test script whether matching is exact or regex-based.
- Check sibling `usage-*` fixtures to map which invalid path patterns are intentionally rejected and whether `:` is consistently treated as invalid.

