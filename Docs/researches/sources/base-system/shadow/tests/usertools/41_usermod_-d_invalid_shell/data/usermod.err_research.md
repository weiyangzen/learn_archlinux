# Research: sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/data/usermod.err

Source group: `group-007473-646cd8a5ceae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/data/usermod.err`

**Purpose**
- Captures the expected stderr output for a Shadow `usermod` test case involving an invalid field value (`sh:ell`).
- Acts as a golden file to verify exact error messaging behavior.

**Important symbols / configuration**
- Literal expected line: `usermod: invalid field 'sh:ell'`
- Key detail is the colon in `sh:ell`, which appears to violate field format constraints being tested.

**Dependencies**
- Consumed by the surrounding test harness under `shadow/tests/usertools/...`.
- Depends on `usermod` emitting this exact wording (including punctuation/quoting) on stderr.

**Integration role**
- Provides assertion data for regression testing of input validation in `usermod`.
- Helps ensure invalid structured fields are rejected and surfaced with a deterministic error string.

**Risks**
- Brittle to message-text changes (wording, quoting, localization, prefix changes).
- If stderr formatting differs across versions/build options, test may fail despite correct functional rejection.

**Study notes**
- Treat as fixture data, not executable logic.
- When debugging related test failures, compare actual stderr byte-for-byte against this file first.
- If upstream intentionally changes diagnostics, this fixture must be updated in lockstep with test expectations.

