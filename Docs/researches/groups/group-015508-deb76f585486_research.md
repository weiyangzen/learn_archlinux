### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P23/ibm23n01.xml`
- **Purpose:** Negative XML conformance case for XML declaration grammar (Production 23 / `XMLDecl`): declaration omits required `version`.
- **Important symbols/configuration:** `<?xml encoding="ASCII" ?>`, internal DTD with `doc` as `EMPTY`, single `<doc/>` root.
- **Dependencies:** XML parser must validate XML declaration syntax before normal document parsing.
- **Integration role:** Feeds qxmlstream/XML-Test-Suite “not-wf” bucket; expected parser outcome is **not well-formed error**.
- **Risks:** Parser might accept this if it treats `version` as optional or performs lax declaration parsing.
- **Study notes:** Isolates one fault only (missing `VersionInfo`), keeping body/DTD valid to localize failure cause.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P23/ibm23n02.xml`
- **Purpose:** Verifies rejection when `encoding` appears before `version` in XML declaration.
- **Important symbols/configuration:** `<?xml encoding='ASCII' version='1.0'?>`; valid DTD/root otherwise.
- **Dependencies:** Correct enforcement of XML declaration attribute order (`version` first).
- **Integration role:** Negative ordering test in IBM suite under P23.
- **Risks:** Implementations that parse pseudo-attributes unordered (like generic attributes) may incorrectly accept.
- **Study notes:** Good check for tokenizer/parser state machine correctness, not value validation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P23/ibm23n03.xml`
- **Purpose:** Ensures parser rejects declaration with wrong order among `encoding`, `standalone`, `version`.
- **Important symbols/configuration:** `<?xml encoding='ASCII' standalone='yes' version='1.0'?>`.
- **Dependencies:** Full XMLDecl sequence enforcement: `version` then optional `encoding` then optional `standalone`.
- **Integration role:** Stronger ordering-negative case than `ibm23n02` by misordering all three pseudo-attributes.
- **Risks:** Partial-order checks might pass this incorrectly if only some constraints are enforced.
- **Study notes:** Useful for distinguishing strict XMLDecl parser from permissive name/value collector.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P23/ibm23n04.xml`
- **Purpose:** Confirms XML declaration target is case-sensitive (`xml` required, lowercase).
- **Important symbols/configuration:** Uses `<?XML version='1.0'?>` (uppercase keyword).
- **Dependencies:** PI/XML declaration recognition logic must enforce exact literal `xml`.
- **Integration role:** Keyword-form negative case in same P23 compliance set.
- **Risks:** Case-insensitive handling in declaration detection would create standards noncompliance.
- **Study notes:** Minimal mutation makes this a precise check for lexical matching behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P23/ibm23n05.xml`
- **Purpose:** Tests malformed XML declaration termination (“wrong closing sequence”).
- **Important symbols/configuration:** `<?xml version='1.0' encoding='ASCII' standalone='yes' >` lacks proper `?>`.
- **Dependencies:** Lexer must require exact XML declaration close token.
- **Integration role:** Structural-delimiter negative test; body/DTD remain valid for isolation.
- **Risks:** Lenient scanners may treat `>` as sufficient end, masking malformed prolog handling bugs.
- **Study notes:** Good for boundary-token robustness and early prolog error reporting.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P23/ibm23n06.xml`
- **Purpose:** Tests malformed opening sequence for XML declaration.
- **Important symbols/configuration:** Starts with `<!xml ... ?>` instead of `<?xml ... ?>`.
- **Dependencies:** Prolog scanner must distinguish declaration openers (`<?`) from markup declarations (`<!`).
- **Integration role:** Companion to closing-sequence negative case (`ibm23n05`) for opener validation.
- **Risks:** Incorrect token classification could misroute parser state and produce misleading errors or false acceptance.
- **Study notes:** Useful for validating strict prolog grammar entry conditions before DTD/root parsing.
