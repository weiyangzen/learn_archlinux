# Research: sources/base-system/shadow/tests/log/faillog/41_faillog-l_invalid/data/faillog.err

Source group: `group-006455-d35736168ea4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/41_faillog-l_invalid/data/faillog.err`

### Purpose
Golden stderr fixture for a negative test case: validates that `faillog` rejects a non-numeric value for `-l` and emits the expected error text.

### Important symbols / configuration
- Command/tool under test: `faillog`
- Invalid input token: `'bad'`
- Expected diagnostic string (exact-match sensitive): `invalid numeric argument`

### Dependencies
- Test harness that compares produced stderr against this fixture.
- Stable CLI message formatting from the `shadow`/`faillog` implementation.
- Likely locale-sensitive behavior (message language must match fixture language).

### Integration role
Part of test case `41_faillog-l_invalid`; this file is the expected error output data used to assert correct argument validation behavior.

### Risks
- Brittle to wording/punctuation changes in upstream error messages.
- Can fail under non-C locales if diagnostics are translated.
- Minor formatting changes (quotes/newline) can break exact-output tests.

### Study notes
- Treat as a strict output contract for this test.
- If test flakes across environments, verify locale settings and stderr normalization first.

