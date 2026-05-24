# Research: sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/data/usage.out

Source group: `group-007724-6e98e8a70bda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/data/usage.out`

**Purpose**
- Golden-output fixture for a `useradd` test case validating invalid `-b` (base directory) handling.
- Captures the exact stderr text expected when base directory is provided as `home/nobody` (missing leading `/`).

**Important symbols / configuration**
- Literal expected line:
  - `useradd: invalid base directory 'home/nobody'`
- Encodes argument semantics indirectly: base directory must be an acceptable path format (this case is rejected).

**Dependencies**
- Consumed by the test harness under `shadow/tests/usertools/useradd/...` for output comparison.
- Depends on stable `useradd` diagnostic wording and punctuation.

**Integration role**
- Acts as an assertion artifact in regression testing for CLI validation behavior.
- Helps ensure invalid input is rejected with a clear, specific error.

**Risks**
- Brittle to upstream message-text changes (wording, quoting, punctuation).
- Potential locale/i18n sensitivity if tests are not forced to `C` locale.
- Minor formatting mismatches (newline handling) can cause false failures.

**Study notes**
- This file is data-only, no executable logic.
- Nearby test metadata/scripts (not shown here) likely define invocation and comparison mode; review those to confirm whether matching is exact/full-line and locale-controlled.

