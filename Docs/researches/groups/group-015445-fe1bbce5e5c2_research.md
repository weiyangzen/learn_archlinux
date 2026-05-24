## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P58/ibm58i01.xml`

### Purpose
Negative XML validity fixture for **Production 58** (NOTATION attribute type constraints).  
It targets the rule that a NOTATION-typed attribute value must be one of the names listed in its declaration.

### Important symbols / configuration
- DTD declarations:
  - `<!NOTATION base64 ...>`
  - `<!NOTATION uuencode ...>`
  - `<!NOTATION raw ...>`
- Attribute declaration:
  - `<!ATTLIST blob content-encoding NOTATION (base64|uuencode) #REQUIRED>`
- Instance value:
  - `<blob content-encoding="raw">`

### Dependencies
- Depends on DTD-aware XML validity checking (NOTATION declarations + ATTLIST enforcement).
- No external entity/network dependency; all relevant declarations are internal subset.

### Integration role
- Serves as an **invalid** corpus input in Qt’s bundled XML conformance suite (`xmlconf/ibm/invalid/P58`).
- Useful to verify rejection of NOTATION attribute values outside the declared enumeration.

### Risks / edge cases
- Document is likely well-formed but invalid; tests must distinguish validity vs well-formedness behavior.
- Comment text has minor typo/formatting issues; should not affect parser behavior.

### Study notes
- Key failure condition: `raw` is declared as a NOTATION, but **not included** in the attribute’s allowed list `(base64|uuencode)`.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P58/ibm58i02.xml`

### Purpose
Negative XML validity fixture for **Production 58**, targeting the rule that all names in a NOTATION attribute enumeration must be declared via `<!NOTATION ...>`.

### Important symbols / configuration
- DTD declarations:
  - Declared: `base64`, `uuencode`
  - Not declared: `raw`, `ascii`
- Attribute declaration:
  - `<!ATTLIST blob content-encoding NOTATION (base64|uuencode|raw|ascii) #REQUIRED>`
- Instance value:
  - `<blob content-encoding="raw">`

### Dependencies
- Requires validator support for DTD validity constraints on NOTATION type.
- Internal subset only; no outside resource needed.

### Integration role
- Invalid conformance sample in IBM XML test subset for P58.
- Verifies parser/validator flags undeclared notation names appearing in NOTATION enumeration.

### Risks / edge cases
- If a harness checks only well-formedness, this case may incorrectly pass.
- Human-readable explanatory text includes typos; semantically still indicates undeclared-notation failure intent.

### Study notes
- This differs from `ibm58i01.xml`: here value is in the enumeration, but the enumeration itself is invalid because some listed names (`raw`, `ascii`) are undeclared.
