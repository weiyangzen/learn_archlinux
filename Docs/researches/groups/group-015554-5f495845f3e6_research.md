## `ibm52n01.xml`
- **Purpose:** Negative XML conformance case for DTD `AttlistDecl` syntax (P52): declaration is malformed and should be rejected as not well-formed.
- **Important symbols/configuration:** `<!ATTLIST attr1 CDATA #IMPLIED>` is missing the required **element name** immediately after `ATTLIST`.
- **Dependencies:** XML parser path that reads internal subset in `<!DOCTYPE ... [ ... ]>` and validates DTD declaration grammar.
- **Integration role:** Part of Qt `qxmlstream` XML-Test-Suite `ibm/not-wf/P52`; verifies parser emits an error for malformed attribute-list declarations.
- **Risks:** If accepted, parser is too permissive in DTD grammar, reducing standards compliance and potentially masking malformed input.
- **Study notes:** Compare against valid form `<!ATTLIST elementName attrName CDATA #IMPLIED>`.

## `ibm52n02.xml`
- **Purpose:** Negative test for tokenization around `ATTLIST` keyword.
- **Important symbols/configuration:** `<!ATTLISTa ...>` lacks required whitespace after `ATTLIST`; keyword and name are incorrectly merged.
- **Dependencies:** Lexer/parser handling of markup declaration open + keyword boundaries.
- **Integration role:** Ensures `qxmlstream` rejects malformed `AttlistDecl` starts in internal DTD subset.
- **Risks:** Lenient keyword parsing may accept invalid declarations and diverge from XML conformance.
- **Study notes:** Check whether error location points at `ATTLISTa` boundary (useful for diagnostics quality).

## `ibm52n03.xml`
- **Purpose:** Negative test for ordering/structure of `AttlistDecl` contents.
- **Important symbols/configuration:** `<!ATTLIST attr1 CDATA "defaultAttValue" a attr2 ...>` uses wrong order (starts with attribute-like tokens instead of element name, then mixes fields).
- **Dependencies:** Grammar enforcement for `AttlistDecl` and repeated `AttDef` sequence.
- **Integration role:** Confirms parser does not recover by reinterpreting scrambled declaration components.
- **Risks:** Incorrect recovery could produce wrong DTD model and downstream attribute default behavior.
- **Study notes:** Validate parser distinguishes element-name slot vs. attribute-definition slots strictly.

## `ibm52n04.xml`
- **Purpose:** Negative test for case-sensitive keyword handling.
- **Important symbols/configuration:** `<!Attlist ...>` uses wrong case; XML markup keywords are case-sensitive, expected `ATTLIST`.
- **Dependencies:** Parser’s exact keyword matching in DTD declarations.
- **Integration role:** Guards against case-insensitive parsing bugs in declaration dispatch.
- **Risks:** Case-insensitive acceptance would violate XML spec and allow non-conformant documents.
- **Study notes:** Useful paired check with other declaration keywords (`ELEMENT`, `ENTITY`) for consistent case rules.

## `ibm52n05.xml`
- **Purpose:** Negative test for incomplete `AttlistDecl`.
- **Important symbols/configuration:** Starts `<!ATTLIST a` but never completes required attribute definitions nor proper declaration close before other DTD content.
- **Dependencies:** Parser state machine for multi-token declaration completion and end-delimiter handling.
- **Integration role:** Ensures parser detects premature/incomplete declaration in internal subset.
- **Risks:** Bad state recovery here can cascade into misleading errors for following declarations.
- **Study notes:** Error messaging quality matters; primary failure should be unfinished/malformed `ATTLIST` declaration, not only later tokens.

## `ibm52n06.xml`
- **Purpose:** Negative test for invalid declaration opening sequence.
- **Important symbols/configuration:** Uses `<ATTLIST ...>` instead of required `<!ATTLIST ...>` (missing `!` in markup declaration opener).
- **Dependencies:** Core tokenizer for markup declaration start recognition in DTD context.
- **Integration role:** Verifies strict recognition of declaration syntax in `qxmlstream` conformance suite.
- **Risks:** Misclassification as element markup or permissive fallback could hide DTD syntax errors.
- **Study notes:** Good check for clear distinction between normal tags (`<name>`) and declarations (`<!...>`).
