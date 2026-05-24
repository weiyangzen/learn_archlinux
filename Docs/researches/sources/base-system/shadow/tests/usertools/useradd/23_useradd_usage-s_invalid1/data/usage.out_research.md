# Research: sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/data/usage.out

Source group: `group-007788-81e24c180d36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/data/usage.out`

**Purpose**
- Stores the expected diagnostic output for a negative `useradd` test case (`-s` invalid shell scenario).

**Important symbols / configuration**
- Exact expected message: `useradd: invalid shell '/home/no:body'`.
- The literal shell value `'/home/no:body'` is the key test input artifact.
- Prefix format (`useradd: ...`) implies strict string matching in the test harness.

**Dependencies**
- Depends on `useradd` emitting this exact wording on invalid-shell validation failure.
- Depends on test framework behavior that compares command output to `data/usage.out`.
- Potential dependency on locale/translation settings if output is not forced to `C` locale.

**Integration role**
- Acts as a golden-output file for regression testing CLI error handling in Shadow’s `useradd` utility tests.
- Verifies user-facing error clarity and stable failure behavior for invalid `-s` argument values.

**Risks**
- Brittle to message text changes (punctuation, quoting, capitalization).
- Brittle to localization differences if test environment is not locale-pinned.
- If validation rules evolve, this expected output can become stale even when behavior is still correct.

**Study notes**
- This file alone confirms expected stderr content, but not invocation details; those must be read from the companion test script/data files.
- Likely useful as part of a matrix of invalid shell argument tests (format/path/policy validation).

