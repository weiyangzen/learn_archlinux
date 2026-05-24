# Research: sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack1/rules.lexgen

Source group: `group-017474-3dfab848fb93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack1/input`

- **Purpose**: Test input fixture containing the raw source text `LETX` for a lexgen lexer test case named `backtrack1`.
- **Important symbols/configuration**: Single lexeme candidate string `LETX`.
- **Dependencies**: Paired with `rules.lexgen` (token definitions) and expected `output` (golden result).
- **Integration role**: Feeds the lexer generator test harness to validate matching behavior when input partially overlaps token patterns.
- **Risks**: Minimal fixture can hide edge cases (e.g., longer tails, whitespace boundaries, multi-token streams).
- **Study notes**: The `LETX` value is intentionally close to `LET`/`LETXX`; this strongly suggests a backtracking or longest-match boundary test.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack1/output`

- **Purpose**: Golden expected tokenization result for the corresponding `input`.
- **Important symbols/configuration**: `TOK_LET|LET` indicates token kind `TOK_LET` with matched text `LET` (separator `|` appears to encode `TOKEN|LEXEME`).
- **Dependencies**: Must align with token names and regex/literal rules from `rules.lexgen`.
- **Integration role**: Assertion target in automated tests; verifies lexer behavior when full `LETXX` is not present in `LETX`.
- **Risks**: If output format contract (`TOKEN|TEXT`) changes globally, this fixture can fail noisily despite correct matching logic.
- **Study notes**: Expected truncation to `LET` implies lexer should not force-match `LETXX`; likely validates rollback from a failed longer candidate.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/backtrack1/rules.lexgen`

- **Purpose**: Defines token rules used by this test scenario.
- **Important symbols/configuration**:
  - `[Tokens]` section.
  - `TOK_LET = LET`
  - `TOK_LETXX = LETXX`
- **Dependencies**: Consumed by lexgen tooling/test harness; coupled with `input` and `output` fixtures.
- **Integration role**: Creates an overlap hierarchy where one token literal is a prefix of another, enabling backtracking/priority behavior testing.
- **Risks**:
  - Prefix-overlap rules are sensitive to matching policy (longest match vs first match vs recover/backtrack).
  - Rule order and engine semantics could change expected output if generator behavior evolves.
- **Study notes**: This is a minimal ambiguity fixture; useful for verifying that an attempted longer match (`LETXX`) can fail on trailing character and still yield shorter valid token (`LET`).

