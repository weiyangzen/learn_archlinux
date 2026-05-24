### [ibm76n01.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/ibm76n01.xml)
- **Purpose**: Negative XML test for production P76 (`NDataDecl`) with incorrect keyword case (`ndata`).
- **Important symbols/config**: Internal DTD defines `root`, `att`, notation `JPGformat`, and unparsed entity attempt: `<!ENTITY aImage SYSTEM "image.jpg" ndata JPGformat>`.
- **Dependencies**: Relies on DTD grammar for unparsed external entities and prior `<!NOTATION JPGformat ...>` declaration.
- **Integration role**: Corpus input for `qxmlstream` conformance tests; expected parser failure at entity declaration syntax.
- **Risks tested**: Case-sensitivity of `NDATA`; parser must reject lowercase keyword.
- **Study notes**: Good check that tokenizer/keyword matching is strict, not case-folded.

### [ibm76n02.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/ibm76n02.xml)
- **Purpose**: Negative P76 test with mixed-case keyword `NData`.
- **Important symbols/config**: Same DTD scaffold; malformed entity declaration uses `NData` instead of `NDATA`.
- **Dependencies**: Same notation + unparsed entity declaration rules.
- **Integration role**: Ensures parser rejects near-miss keyword spelling in DTD declarations.
- **Risks tested**: Lenient parsers might incorrectly accept mixed-case reserved words.
- **Study notes**: Complements `ibm76n01` by testing another casing variant.

### [ibm76n03.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/ibm76n03.xml)
- **Purpose**: Negative P76 test for missing required separator before `NDATA`.
- **Important symbols/config**: `<!ENTITY aImage SYSTEM "image.jpg"NDATA JPGformat>` (no space between system literal and `NDATA`).
- **Dependencies**: XML DTD token separation (`S`) requirements.
- **Integration role**: Verifies lexical boundary handling in declaration parsing.
- **Risks tested**: Parsers that auto-recover missing whitespace may accept invalid grammar.
- **Study notes**: Focus is spacing, not keyword spelling/order.

### [ibm76n04.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/ibm76n04.xml)
- **Purpose**: Negative P76 test where `NDATA` keyword is omitted entirely.
- **Important symbols/config**: `<!ENTITY aImage SYSTEM "image.jpg" JPGformat>` directly places notation name after system literal.
- **Dependencies**: Requires parser to enforce explicit `NDATA Name` tail for unparsed entities.
- **Integration role**: Confirms grammar validation beyond token presence.
- **Risks tested**: Misclassification between parsed external entity and unparsed entity forms.
- **Study notes**: Useful for checking production branching logic in entity declaration parser.

### [ibm76n05.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/ibm76n05.xml)
- **Purpose**: Negative P76 test with missing notation `Name` after `NDATA`.
- **Important symbols/config**: `<!ENTITY aImage SYSTEM "image.jpg" NDATA>` ends prematurely.
- **Dependencies**: `NDataDecl ::= 'NDATA' S Name` (requires following name token).
- **Integration role**: Ensures parser reports incomplete declaration, not partial acceptance.
- **Risks tested**: EOF/closure handling after reserved keyword.
- **Study notes**: Helps validate error location accuracy near declaration end.

### [ibm76n06.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/ibm76n06.xml)
- **Purpose**: Negative P76 test for missing separator between `NDATA` and notation name.
- **Important symbols/config**: `<!ENTITY aImage SYSTEM "image.jpg" NDATAJPGformat>`.
- **Dependencies**: Tokenization and required `S` between `NDATA` and `Name`.
- **Integration role**: Confirms parser does not split concatenated tokens heuristically.
- **Risks tested**: Overly permissive lexer behavior.
- **Study notes**: Pairs with `ibm76n03` to test both separator positions around `NDATA`.

### [ibm76n07.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/ibm76n07.xml)
- **Purpose**: Negative P76 test with wrong token order in `NDataDecl`.
- **Important symbols/config**: `<!ENTITY aImage SYSTEM "image.jpg" JPGformat NDATA>` puts notation name before keyword.
- **Dependencies**: Strict sequence requirement: `NDATA` then notation `Name`.
- **Integration role**: Validates parser’s production-order enforcement (not just token membership).
- **Risks tested**: Accepting reordered tokens due to loose parsing strategy.
- **Study notes**: Completes the variant set: case, spacing, omission, missing name, and ordering errors.
