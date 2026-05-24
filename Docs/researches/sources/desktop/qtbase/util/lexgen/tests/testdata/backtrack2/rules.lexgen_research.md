# Research: sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack2/rules.lexgen

Source group: `group-017475-1a6ed9366d10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack2/input`

- **Purpose**: Provides the test input string `LETXTRA` for the `backtrack2` lexgen test case.
- **Important symbols/configuration**: Single contiguous lexeme; no separators/newlines used to force boundary behavior in tokenization.
- **Dependencies**: Interpreted together with `rules.lexgen`; expected behavior validated against `output`.
- **Integration role**: Drives a regression-style lexer test where token matching order/rollback behavior is exercised.
- **Risks**: Minimal fixture can hide edge cases (whitespace, EOF behavior, alternative prefixes).
- **Study notes**: The joined string strongly suggests testing split into two tokens rather than one failed longer-prefix path.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack2/output`

- **Purpose**: Declares expected tokenization result:
  - `TOK_LET|LET`
  - `TOK_XTRA|XTRA`
- **Important symbols/configuration**: Output format appears `TOKEN_NAME|matched_text`, one token per line.
- **Dependencies**: Must align exactly with `rules.lexgen` token definitions and the input text.
- **Integration role**: Oracle for automated test assertion in lexgen test harness.
- **Risks**: Strict textual comparison means formatting drift (extra spaces/newlines) can fail tests even if logic is correct.
- **Study notes**: Confirms lexer should back off from non-viable longer match path and emit `LET` then `XTRA`.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack2/rules.lexgen`

- **Purpose**: Defines token rules used by this test case.
- **Important symbols/configuration**:
  - `TOK_LET = LET`
  - `TOK_LETXX = LETXX`
  - `TOK_XTRA = XTRA`
- **Dependencies**: Consumed by lexgen rule compiler/generator; paired with `input` and validated via `output`.
- **Integration role**: Encodes overlapping-prefix scenario (`LET` vs `LETXX`) that requires correct matching/backtracking behavior.
- **Risks**: If matcher incorrectly commits too early or handles fallback poorly, `LETXTRA` may fail or tokenize incorrectly.
- **Study notes**: Presence of `TOK_LETXX` without matching input suffix is the key probe: lexer must still recover to `TOK_LET` and continue scanning.

