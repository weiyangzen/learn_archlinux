### `ibm50n01.xml`
- **Purpose:** Negative XML WF test for malformed DTD sequence syntax (P50 `seq` production).
- **Key symbols/config:** Internal subset declares `aElement (,)`, i.e., sequence separator with no content particles (`cp`) on either side.
- **Dependencies:** XML parser must parse internal DTD subset grammar from `<!DOCTYPE ... [ ... ]>`.
- **Integration role:** Ensures `QXmlStream`-related conformance tests reject structurally empty sequence models.
- **Risks:** Parsers that under-parse/ignore DTD grammar could incorrectly accept document.
- **Study notes:** Check failure is triggered on `aElement` declaration parsing, not instance document body.

### `ibm50n02.xml`
- **Purpose:** Negative test for trailing separator misuse in a sequence.
- **Key symbols/config:** `aElement (a,a,)+` has extra trailing comma before `)`; quantifier `+` follows malformed group.
- **Dependencies:** DTD content model parser handling of `seq` and occurrence indicators.
- **Integration role:** Verifies strict enforcement that each comma in `seq` must separate two valid `cp` terms.
- **Risks:** Recovery-oriented parsers may tolerate trailing delimiter and mask conformance bug.
- **Study notes:** Confirm parser reports WF error even though element instances are never used.

### `ibm50n03.xml`
- **Purpose:** Negative test for mixed separators inside one parenthesized sequence.
- **Key symbols/config:** `aElement (a,a|b)` combines `,` and `|` at same group level without proper grouping.
- **Dependencies:** XML DTD grammar distinction between `seq` and `choice`.
- **Integration role:** Guards against ambiguous/invalid operator mixing acceptance.
- **Risks:** Parser precedence hacks may incorrectly reinterpret as valid expression.
- **Study notes:** Expect rejection at model-token level when `|` appears where `, cp` is required.

### `ibm50n04.xml`
- **Purpose:** Negative test for illegal separator token in sequence.
- **Key symbols/config:** `aElement (a . b)*` uses `.` instead of valid `,` or `|`.
- **Dependencies:** DTD lexer/tokenizer for content model operators.
- **Integration role:** Validates lexical strictness for DTD operator set.
- **Risks:** Lenient tokenization could skip/normalize unexpected punctuation.
- **Study notes:** Useful for checking precise error localization around unexpected `.`.

### `ibm50n05.xml`
- **Purpose:** Negative test for duplicate separator in sequence.
- **Key symbols/config:** `aElement ((a|b),,a)?` contains `,,` (missing `cp` between separators).
- **Dependencies:** Nested group parsing and `seq` repetition rules.
- **Integration role:** Confirms parser does not accept empty slot in sequence after grouped choice.
- **Risks:** Some implementations may collapse repeated delimiters during recovery.
- **Study notes:** Verify error remains WF-level DTD syntax failure, independent of optional `?`.

### `ibm50n06.xml`
- **Purpose:** Negative test for missing separator between adjacent groups.
- **Key symbols/config:** `aElement ((a|b) (b|a))` has two grouped particles with no `,`/`|` between them.
- **Dependencies:** Content model parser requiring explicit combinators.
- **Integration role:** Ensures no implicit concatenation is accepted in DTD models.
- **Risks:** Parsers borrowing regex-like concatenation semantics could mis-accept.
- **Study notes:** Check parser flags boundary between `)(` as invalid in this grammar.

### `ibm50n07.xml`
- **Purpose:** Negative test for mismatched closing delimiter in sequence.
- **Key symbols/config:** `aElement (a, b]*` closes with `]` instead of `)` before `*`.
- **Dependencies:** Bracket matching in internal subset parser.
- **Integration role:** Confirms robust delimiter validation in DTD content models.
- **Risks:** Error recovery may drift and produce misleading diagnostics or late failure.
- **Study notes:** Good case to verify earliest-failure behavior at unexpected `]`.
