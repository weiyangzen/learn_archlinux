# Research: sources/desktop/qtbase/util/lexgen/tests/testdata/dot/rules.lexgen

Source group: `group-017478-6721f8720b7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/util/lexgen/tests/testdata/dot/input`
- **Purpose**: Test input string for a `lexgen` lexer test case named `dot`.
- **Important content**: Contains one token stream candidate: `afbcxd`.
- **Dependencies**: Interpreted together with [`rules.lexgen`](sources/desktop/qtbase/util/lexgen/tests/testdata/dot/rules.lexgen) and validated against expected [`output`](sources/desktop/qtbase/util/lexgen/tests/testdata/dot/output).
- **Integration role**: Exercises regex patterns using `.` (single-character wildcard) in token definitions.
- **Risks**: Minimal by itself; ambiguity risk exists if multiple token rules could match overlapping spans, depending on lexer priority/longest-match policy (not shown here).
- **Study notes**: The string appears structured to produce two matches in sequence: `afb` then `cxd`, leaving no unmatched characters.

### FILE: `sources/desktop/qtbase/util/lexgen/tests/testdata/dot/output`
- **Purpose**: Golden expected tokenization result for the `dot` test.
- **Important symbols/configuration**:
  - `TOK_AB|afb`
  - `TOK_CD|cxd`
  - Format implies `TOKEN_NAME|matched_lexeme` per line.
- **Dependencies**: Must correspond exactly to lexer behavior from [`rules.lexgen`](sources/desktop/qtbase/util/lexgen/tests/testdata/dot/rules.lexgen) applied to [`input`](sources/desktop/qtbase/util/lexgen/tests/testdata/dot/input).
- **Integration role**: Verifies that wildcard-dot patterns capture middle characters (`f`, `x`) as intended.
- **Risks**: If output format contract changes (separator, ordering, newline handling), test may fail even if matching logic is correct.
- **Study notes**: Confirms deterministic split into two 3-char tokens, suggesting contiguous scanning and full consumption.

### FILE: `sources/desktop/qtbase/util/lexgen/tests/testdata/dot/rules.lexgen`
- **Purpose**: Token rule definitions used by the `dot` test fixture.
- **Important symbols/configuration**:
  - `[Tokens]` section defines token regexes.
  - `TOK_AB = a.b` matches `a` + any single char + `b`.
  - `TOK_CD = c.d` matches `c` + any single char + `d`.
- **Dependencies**: Consumed by `lexgen` test harness; behavior validated via paired input/output files.
- **Integration role**: Targets correctness of `.` wildcard semantics in generated/scanned lexer logic.
- **Risks**: Dot semantics can vary if escaping, newline rules, or engine mode differs; this fixture only covers simple single-line behavior.
- **Study notes**: Good minimal case for wildcard support; does not cover edge cases like literal dot (`\.`), multi-byte chars, or precedence conflicts.

