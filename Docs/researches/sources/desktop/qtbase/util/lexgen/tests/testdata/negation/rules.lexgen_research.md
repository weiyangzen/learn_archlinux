# Research: sources/desktop/qtbase/util/lexgen/tests/testdata/negation/rules.lexgen

Source group: `group-017479-55ba027c6383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/util/lexgen/tests/testdata/negation/input`

- **Purpose**: Test input stream for a `lexgen` negation-pattern fixture.
- **Important content**: Single line `aycabd`, which can be segmented as `ayc` + `abd`.
- **Dependencies**: Consumed alongside `rules.lexgen`; expected behavior is validated against `output`.
- **Integration role**: Provides deterministic tokenization data for the negation test case in QtBase `util/lexgen` tests.
- **Risks / edge sensitivity**:
  - No whitespace/newline complexity; this only validates contiguous matching behavior.
  - Very narrow coverage (single sample), so regressions in broader negation semantics may not be caught here.
- **Study notes**: Useful as a minimal reproduction for “negated character class + following literal token” interaction.

### FILE: `sources/desktop/qtbase/util/lexgen/tests/testdata/negation/output`

- **Purpose**: Golden expected tokenization result for the paired input/rules fixture.
- **Important symbols/configuration**:
  - `TOK_A|ayc`
  - `TOK_B|abd`
- **Dependencies**: Must align exactly with `rules.lexgen` token definitions and matching order/engine semantics.
- **Integration role**: Assertion target in test harness; verifies lexer emits both token type and matched lexeme.
- **Risks / edge sensitivity**:
  - If token precedence or greedy behavior changes, this file will fail even if parsing still appears plausible.
  - Format coupling (`TOKEN|lexeme`) implies harness-specific parsing assumptions.
- **Study notes**: Confirms that `a[^b]c` accepts `ayc` and does not consume `abd`, leaving it for `TOK_B`.

### FILE: `sources/desktop/qtbase/util/lexgen/tests/testdata/negation/rules.lexgen`

- **Purpose**: Defines token rules for the negation test scenario.
- **Important symbols/configuration**:
  - `[Tokens]` section
  - `TOK_A = a[^b]c` (character-class negation: middle char must not be `b`)
  - `TOK_B = abd` (literal token)
- **Dependencies**: Interpreted by `lexgen` rule parser and regex-like pattern engine; validated via fixture input/output files.
- **Integration role**: Exercises support for negated character classes and interaction with another concrete token.
- **Risks / edge sensitivity**:
  - Semantics of `[^b]` can vary by engine if character class handling changes.
  - Rule ordering may matter in other contexts; this fixture implicitly relies on current matching strategy to produce expected split.
- **Study notes**: Minimal but high-signal test for negation correctness; good anchor when debugging regex class handling in lexer generation.

