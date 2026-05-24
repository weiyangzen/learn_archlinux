## CHUNK Notes: `xmlconf-20031030.htm` (chunk 3bb5225cd13f-00003-of-00009)

### Purpose
This chunk is a **catalog segment** of XML conformance cases, not parser code. It documents many test entries used to validate processor behavior, especially:
- **Invalid XML Documents** (validity-constraint failures; recoverable for validating processors).
- Beginning of **Not Well-Formed Documents** (fatal well-formedness failures).

### Important symbols / configuration fields
Each test row follows a stable metadata schema:
- `Sections [Rules]`: XML spec section / production / errata reference.
- `Test ID`: unique case key (e.g., `ibm-invalid-P56-ibm56i01.xml`, `o-p24pass1`, `rmt-ns10-023`).
- `RECOMMENDATION`: target spec profile (`XML1.0`, `XML1.1`, `XML1.0-errata2e`, `NS1.1`).
- `Collection`: upstream suite source (IBM, OASIS/NIST, Sun, James Clark, Richard Tobin).
- Description paragraph: expected condition and failure mode.
- Some entries add: “There is an output test associated with this input file.”

### Dependencies
This HTML depends on external test corpora and linked input/output artifacts:
- Richard Tobin XML/XML Namespaces suites.
- OASIS/NIST tests.
- Sun Microsystems XML tests.
- IBM XML Conformance Test Suite.
- James Clark XMLTEST cases.
The chunk references IDs and filenames that must resolve elsewhere in the test tree.

### Integration role
In `qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf`, this acts as a **human-readable manifest** for expected conformance semantics. It helps map raw test files to:
- spec rule coverage,
- expected validity/well-formedness outcome,
- XML 1.0 vs 1.1 vs namespace-version behavior.

### Risks / pitfalls
- **Parser-expectation sensitivity**: many cases distinguish validity vs well-formedness; misclassification can produce false failures.
- **Version split risk**: XML 1.0 vs 1.1 (NEL/LSEP, namechar) can invert expectations.
- **Catalog-driven tooling fragility**: HTML scraping can break on formatting quirks/typos; this is not a strict machine schema.
- **Large repetitive sets** (e.g., illegal char series) can hide duplicates or inconsistent diagnostics.

### Study notes
- This chunk heavily covers VC families: standalone declaration, element validity/content models, attribute tokenized types (`ID/IDREF/ENTITY/NMTOKEN`), notation/enumeration, PE nesting constraints.
- It explicitly states processor conformance expectations (validating processors must report recoverable errors for invalid docs; all processors must fatal on not-well-formed docs, with external-entity caveat).
- The tail transitions into not-well-formed cases, including namespace misuse and many illegal character tests in comments, useful for fatal-error path verification.
