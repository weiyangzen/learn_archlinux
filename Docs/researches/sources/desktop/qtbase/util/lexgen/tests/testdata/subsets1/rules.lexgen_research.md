# Research: sources/desktop/qtbase/util/lexgen/tests/testdata/subsets1/rules.lexgen

Source group: `group-017483-08776a256af7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/subsets1/input`

- **Purpose**: Minimal test input string (`abaf`) used to validate tokenization behavior for overlapping token rules.
- **Important symbols/configuration**: Raw character stream only; no inline directives.
- **Dependencies**: Interpreted by the `lexgen` test harness together with `rules.lexgen`, and compared against the `output` fixture.
- **Integration role**: Drives a deterministic lexer test case where the scanner must split one input into two tokens (`ab` then `af`).
- **Risks**: Very small coverage surface; does not test separators, whitespace, invalid chars, or ambiguity resolution beyond this exact sequence.
- **Study notes**: The string is intentionally constructed so both matches begin with `a`, exercising subset-like rule interactions (`ab` vs `a[a-z]`).

### `sources/desktop/qtbase/util/lexgen/tests/testdata/subsets1/output`

- **Purpose**: Expected tokenization result for the paired input/rules fixture.
- **Important symbols/configuration**:
  - `TOK_AB|ab`
  - `TOK_AZ|af`
  Format appears to be `TOKEN_NAME|lexeme` per line.
- **Dependencies**: Must match scanner output produced from `input` under `rules.lexgen`.
- **Integration role**: Golden file for regression checking in lexgen tests.
- **Risks**: Assumes stable output formatting and token ordering; if lexer policy changes (e.g., precedence/greediness formatting), this fixture will fail.
- **Study notes**: Confirms that `ab` is recognized as `TOK_AB`, while `af` falls through to the broader class token `TOK_AZ`.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/subsets1/rules.lexgen`

- **Purpose**: Defines token rules for this subset/overlap test scenario.
- **Important symbols/configuration**:
  - `[Tokens]` section declares token regex patterns.
  - `TOK_AB = ab` (exact literal)
  - `TOK_AZ = a[a-z]` (prefix `a` plus lowercase letter class)
- **Dependencies**: Parsed by `lexgen`; semantics depend on lexgen’s rule-priority and longest-match behavior (not shown in this snippet).
- **Integration role**: Core configuration under test; designed to verify correct handling where one rule is a strict subset/specific case of another pattern family.
- **Risks**: Ambiguity potential if rule precedence is unclear; changes in regex engine/class interpretation could alter outcomes.
- **Study notes**: Good micro-fixture for validating deterministic precedence behavior; useful baseline before adding harder overlap cases (e.g., equal-length competing patterns, non-lowercase chars).

