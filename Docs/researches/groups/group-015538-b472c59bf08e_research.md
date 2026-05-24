### `ibm44n01.xml` — Missing element name in `EmptyElemTag`
- **Purpose:** Negative well-formedness case for XML production `EmptyElemTag` (`< />`), verifying parser rejects an empty-element start without a `Name`.
- **Important symbols/configuration:**
  - Internal DTD defines `root` as `EMPTY`.
  - Attributes `attr1`/`attr2` declared as optional CDATA.
  - Instance uses `< />`, which is syntactically invalid regardless of DTD validity.
- **Dependencies:** Consumed by XML conformance harness under Qt `qxmlstream` tests; depends on parser’s tokenization/grammar checks, not schema-level logic.
- **Integration role:** Guards that lexer/parser enforce required element-name token before `/>`.
- **Risks:** A permissive parser might skip whitespace and incorrectly accept this as an empty tag shell.
- **Study notes:** Isolates pure syntax failure; DTD is mostly scaffolding to mirror realistic documents.

### `ibm44n02.xml` — Name/attribute order swapped
- **Purpose:** Negative case ensuring attributes cannot appear before element name in an empty-element tag.
- **Important symbols/configuration:**
  - Same DTD scaffold as above.
  - Invalid instance: `<attr1="any" root/>` (attribute-like token appears where `Name` must be).
- **Dependencies:** Same qxmlstream conformance path; tests grammar order constraints in start-tag parsing.
- **Integration role:** Verifies parser enforces XML token sequence for `EmptyElemTag` and reports structural error early.
- **Risks:** Parser recovery heuristics could misclassify `attr1` as element name and produce misleading diagnostics.
- **Study notes:** Good discriminator between strict grammar parsing and liberal HTML-like parsing behavior.

### `ibm44n03.xml` — Invalid empty-element closing sequence
- **Purpose:** Negative syntax case for malformed terminator in empty-element tag.
- **Important symbols/configuration:**
  - DTD unchanged.
  - Invalid instance: `<root attr1="any"\>` uses `\>` instead of required `/>`.
- **Dependencies:** Relies on low-level character scanning and delimiter recognition in XML tokenizer.
- **Integration role:** Ensures only exact `/>` is accepted for `EmptyElemTag` closure.
- **Risks:** Escaping/backslash handling bugs could accidentally normalize or overlook malformed close sequence.
- **Study notes:** Focused delimiter test; useful for regression around parser state transitions near tag end.

### `ibm44n04.xml` — Duplicate attribute name in empty element
- **Purpose:** Negative well-formedness case for repeated attribute name in a single tag.
- **Important symbols/configuration:**
  - DTD declares `attr1` and `attr2` optional.
  - Invalid instance: `<root attr1="any1" attr1="any2"/>` duplicates `attr1`.
- **Dependencies:** Requires attribute table/duplicate-detection logic beyond basic tokenization.
- **Integration role:** Confirms parser enforces XML well-formedness rule: no attribute name may appear more than once on the same element.
- **Risks:** Last-write-wins behavior in attribute maps could hide the error if duplicate checks are missing.
- **Study notes:** Distinguishes grammar acceptance from semantic well-formedness checks performed during attribute accumulation.
