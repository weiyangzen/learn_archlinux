### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P49/ibm49v01.dtd`

**Purpose**
- External DTD for an XML conformance test focused on **parameter entity (PE) expansion inside grouped content models** (P49, Proper Group/PE Nesting).

**Important symbols/configuration**
- Element declarations:
  - `a` is `EMPTY`
  - `b` is mixed content `(#PCDATA|c)*`
  - `c` is `ANY`
- Parameter entities:
  - `%choice1` = `"(a|b|c)"` (includes parentheses in replacement text)
  - `%choice2` = `"a|b"`
- Test declarations using PEs:
  - `child1` content model `(a ,%choice1;,c )`
  - `child2` content model `(%choice2;|c)`

**Dependencies**
- Consumed by XML instance via `SYSTEM "ibm49v01.dtd"`.
- Requires parser support for DTD parsing and correct PE substitution rules.

**Integration role**
- Acts as the grammar stressor in Qt’s `qxmlstream` XML-Test-Suite import, validating that legal PE nesting/group replacement is accepted.

**Risks / edge cases**
- PE replacement with embedded parentheses can expose parser bugs in tokenization/grouping.
- Declarations `child1`/`child2` are structural conformance checks even if not instantiated in the XML document.
- `c ANY` is permissive and can mask stricter-model issues if reused elsewhere.

**Study notes**
- Key conformance point is not element instance complexity, but correctness of DTD content-model construction after PE expansion.


### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P49/ibm49v01.xml`

**Purpose**
- Valid XML instance paired with `ibm49v01.dtd` to confirm acceptance under VC: Proper Group/PE Nesting (P49 case).

**Important symbols/configuration**
- DOCTYPE includes:
  - External subset: `SYSTEM "ibm49v01.dtd"`
  - Internal subset: `<!ELEMENT root (a,b)>`
- Instance structure:
  - `<root><a/><b><c></c>content of b element</b></root>`

**Dependencies**
- Depends on external DTD for `a`, `b`, `c` declarations.
- Internal subset supplies `root` declaration absent from external DTD.

**Integration role**
- Serves as the “valid” sample document for parser validation in Qt’s XML stream test corpus.

**Risks / edge cases**
- Mixed content in `b` (`c` element + text) specifically checks compliance with `(#PCDATA|c)*`.
- Validation behavior can vary if DTD processing is disabled or external subset loading is blocked.

**Study notes**
- Internal+external subset combination is intentional: root model is local, child element models come from external DTD.
- This case is useful when diagnosing whether failures are from PE handling vs. general well-formedness.
