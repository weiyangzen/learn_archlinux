# Research: sources/desktop/qtbase/util/lexgen/tests/testdata/casesensitivity/rules.lexgen

Source group: `group-017476-f1819576b6a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/casesensitivity/input`

- **Purpose:** Test input stream for a lexer-generation case-sensitivity scenario.
- **Important content:** Single concatenated string `abcdAbcDABCDeFgEFGefgEfghiHIHihI` containing mixed-case variants of `ab`, `cd`, `efg`, and `hi`.
- **Dependencies:** Interpreted together with `rules.lexgen`; expected tokenization is validated against `output`.
- **Integration role:** Acts as fixture data consumed by the lexgen test harness to verify case-insensitive matching across literal and character-class rules.
- **Risks:** No separators between lexemes means matching behavior depends on deterministic longest/ordered token consumption; small rule changes can shift all downstream token boundaries.
- **Study notes:** Useful for checking whether mixed-case sequences are preserved in emitted lexeme text while token type normalization follows case-insensitive rules.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/casesensitivity/output`

- **Purpose:** Golden expected token stream for the corresponding `input` under `rules.lexgen`.
- **Important symbols/config:** `TOK_AB`, `TOK_CD`, `TOK_EFG`, `TOK_HI`; format appears `TOKEN|matched_text`.
- **Dependencies:** Must align exactly with both input character stream and lexer options/rules (`case-insensitive` in particular).
- **Integration role:** Assertion target for regression tests; validates both token classification and preserved matched substrings.
- **Risks:** Tight coupling to rule ordering and regex interpretation; any engine behavior change (case-folding, quantifier/class handling) will break fixture expectations.
- **Study notes:** Demonstrates that all case variants map to the same token kind, including regex-based tokens (`[e-g]{3}`, `[hi]{2}`), while output keeps original casing of the consumed text.

### `sources/desktop/qtbase/util/lexgen/tests/testdata/casesensitivity/rules.lexgen`

- **Purpose:** Defines lexer options and token rules used by this case-sensitivity test.
- **Important symbols/configuration:**
  - `[Options] case-insensitive`
  - `TOK_AB = ab`
  - `TOK_CD = cd`
  - `TOK_EFG = [e-g]{3}`
  - `TOK_HI = [hi]{2}`
- **Dependencies:** Consumed by lexgen tooling and test harness alongside fixture input/output files.
- **Integration role:** Core specification under test: verifies global case-insensitive option applies consistently to fixed literals and character-class regex tokens.
- **Risks:** Ambiguity potential if additional overlapping rules are introduced; behavior may depend on token precedence/order in lexgen.
- **Study notes:** Good minimal coverage set: literal tokens (`ab`, `cd`) plus bounded character classes, confirming case-insensitive behavior is not limited to plain literals.

