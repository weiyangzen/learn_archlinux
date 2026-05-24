### `ibm58v01.xml`
**Purpose**
- Validity fixture for XML 1.0 **Production 58** (NOTATION attribute type syntax) in IBM XML conformance suite.
- Exercises legal whitespace/ordering variants inside NOTATION enumerations.

**Important symbols / configuration**
- Internal DTD declares elements: `test`, `one`, `two`, `three`, `four`, `five`.
- Notations declared: `this`, `that`.
- NOTATION attributes under test:
  - `one attr NOTATION (this) #IMPLIED`
  - `two attr NOTATION ( this) #IMPLIED`
  - `three attr NOTATION (this|that) #IMPLIED`
  - `four attr NOTATION (that |this) #IMPLIED`
  - `five attr NOTATION ( that ) #IMPLIED`
- Key variable: whitespace around names and `|` should not invalidate declarations.

**Dependencies**
- XML parser with DTD support and validation behavior for NOTATION type.
- Correct tokenization of `Nmtoken` list and separators per XML grammar.

**Integration role**
- Serves as a **positive/valid** baseline to ensure parser accepts multiple syntactically valid NOTATION declaration patterns.

**Risks / edge focus**
- Parsers may be too strict about whitespace around notation names or separators.
- If DTD validation is disabled, this file may not exercise intended path.

**Study notes**
- Good reference case for distinguishing lexical formatting tolerance vs. actual grammar violations in NOTATION declarations.

---

### `ibm58v02.xml`
**Purpose**
- Validity test for Production 58 verifying NOTATION attribute value constraints against declared notation names.

**Important symbols / configuration**
- Internal DTD:
  - `blob (#PCDATA)`
  - Notations: `base64`, `uuencode`, `raw`
  - Attribute: `content-encoding NOTATION (base64|uuencode|raw) #REQUIRED`
- Instance uses: `<blob content-encoding="base64"></blob>` (declared and allowed value).

**Dependencies**
- DTD-aware validation of:
  - required attribute presence (`#REQUIRED`)
  - NOTATION value membership in declared enumeration
  - prior declaration of each notation name.

**Integration role**
- Positive fixture ensuring parser accepts a valid NOTATION-typed attribute and enforces declaration consistency model.

**Risks / edge focus**
- Parser bugs around NOTATION typing can surface as false invalidation or missed checks.
- Non-validating parse mode may not enforce required/value constraints.

**Study notes**
- Complements syntax-oriented tests by targeting semantic correctness: allowed attribute value set and notation declaration linkage.
