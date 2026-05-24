### FILE: `ibm56n01.xml`
- Purpose: Negative XML conformance case for Production 56 (`TokenizedType`) in `ATTLIST`; checks that lowercase `id` is rejected.
- Important symbols/configuration: Internal DTD subset defines `root`, `a`, then `<!ATTLIST a attr id #REQUIRED>` (invalid tokenized type spelling/case).
- Dependencies: Requires DTD parsing and strict keyword matching for XML tokenized attribute types.
- Integration role: Part of `xmlconf/ibm/not-wf/P56`; should trigger a not-well-formed/parsing error in qxmlstream conformance runs.
- Risks: Parsers that are lenient or non-validating-but-still-permissive on DTD keywords may wrongly accept it.
- Study notes: Valid form is `ID` (uppercase), not `id`.

### FILE: `ibm56n02.xml`
- Purpose: Verifies case sensitivity for `IDREF` by using invalid `Idref`.
- Important symbols/configuration: `<!ATTLIST a attr Idref #REQUIRED>` inside internal subset.
- Dependencies: DTD lexer/parser must enforce exact reserved token spelling.
- Integration role: Ensures Production 56 rejection path is covered for mixed-case `IDREF`.
- Risks: Case-folding implementations could incorrectly pass this file.
- Study notes: Valid token is exactly `IDREF`.

### FILE: `ibm56n03.xml`
- Purpose: Negative case for `IDREFS` using invalid `IdRefs`.
- Important symbols/configuration: `<!ATTLIST a attr IdRefs #REQUIRED>`.
- Dependencies: Same Production 56 tokenized type recognition rules.
- Integration role: Adds plural-IDREF keyword coverage in malformed-case matrix.
- Risks: Partial normalization logic might accidentally accept mixed-case plural form.
- Study notes: Valid token is exactly `IDREFS`.

### FILE: `ibm56n04.xml`
- Purpose: Negative case for `ENTITY` using invalid `EntitY`.
- Important symbols/configuration: `<!ATTLIST a attr EntitY #REQUIRED>`.
- Dependencies: DTD parsing of tokenized/enumerated attribute type grammar.
- Integration role: Confirms entity-type keyword case sensitivity in parser conformance.
- Risks: Non-strict keyword scanners may treat this as `ENTITY`.
- Study notes: Valid token is exactly `ENTITY`.

### FILE: `ibm56n05.xml`
- Purpose: Negative case for `NMTOKEN` using invalid `nmTOKEN`.
- Important symbols/configuration: `<!ATTLIST a attr nmTOKEN #REQUIRED>`.
- Dependencies: Exact-match handling for tokenized type names.
- Integration role: Covers NMTOKEN branch of Production 56 invalid-case tests.
- Risks: Case-insensitive comparisons would hide this defect.
- Study notes: Valid token is exactly `NMTOKEN`.

### FILE: `ibm56n06.xml`
- Purpose: Negative case for `NMTOKENS` using invalid `NMtokens`.
- Important symbols/configuration: `<!ATTLIST a attr NMtokens #REQUIRED>`.
- Dependencies: DTD grammar and case-sensitive reserved-word recognition.
- Integration role: Completes NMTOKENS malformed-case coverage in IBM not-wf set.
- Risks: Incorrect tolerance for mixed-case plural tokenized type.
- Study notes: Valid token is exactly `NMTOKENS`.

### FILE: `ibm56n07.xml`
- Purpose: Negative syntax case for tokenized type by using illegal leading `#` (`#ID`).
- Important symbols/configuration: `<!ATTLIST a attr #ID #REQUIRED>`; `#` is valid for default declarations (`#REQUIRED`, etc.), not type names.
- Dependencies: Parser must distinguish attribute type grammar from default-decl grammar.
- Integration role: Ensures lexical/grammar boundary errors are caught in `ATTLIST`.
- Risks: Weak token boundary handling could misparse `#ID` and produce unclear diagnostics.
- Study notes: Valid type is `ID`; `#` prefixes belong to defaulting keywords, not `TokenizedType`.
