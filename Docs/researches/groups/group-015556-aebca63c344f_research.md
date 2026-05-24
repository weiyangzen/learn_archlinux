### `ibm53n01.xml`
- **Purpose:** Negative XML conformance case for XML 1.0 production **[53] AttDef** (`Name S AttType S DefaultDecl`), under `not-wf/P53`.
- **Key construct:** `<!ATTLIST a attr1 CDATA >` omits `DefaultDecl` entirely after `CDATA`.
- **Dependencies / integration role:** Used by Qt `qxmlstream` XML-Test-Suite ingestion to verify DTD attribute-list syntax errors are rejected.
- **Risks / study notes:** Parser may emit generic DTD error rather than precise “missing DefaultDecl”; still should fail as not well-formed.

### `ibm53n02.xml`
- **Purpose:** Negative test for required whitespace separation in `AttDef`.
- **Key construct:** `<!ATTLIST a attr1 (abc|def)"def">` has no space between `AttType` and `DefaultDecl`.
- **Dependencies / integration role:** Exercises tokenizer/grammar boundary handling in internal subset parsing.
- **Risks / study notes:** Good for catching permissive lexers that accidentally accept adjacency between enumeration and quoted default.

### `ibm53n03.xml`
- **Purpose:** Negative test for missing `AttType` in `AttDef`.
- **Key construct:** `<!ATTLIST a attr1 #IMPLIED>` jumps from name to default declaration.
- **Dependencies / integration role:** Confirms parser enforces full `AttDef` field sequence.
- **Risks / study notes:** Error may be reported as unexpected `#IMPLIED`; expected outcome remains parse failure.

### `ibm53n04.xml`
- **Purpose:** Negative whitespace test between `Name` and `AttType`.
- **Key construct:** `<!ATTLIST a attr1(abc|def) "abc" >` omits required space before enumeration type.
- **Dependencies / integration role:** Validates lexical split between attribute name token and type token.
- **Risks / study notes:** Useful against parsers that greedily recover from missing separator and continue.

### `ibm53n05.xml`
- **Purpose:** Negative test for missing attribute `Name` in `AttDef`.
- **Key construct:** `<!ATTLIST a (abc|def) "def" >` starts with type where name is required.
- **Dependencies / integration role:** Ensures grammar order enforcement, not just token presence.
- **Risks / study notes:** Could be misdiagnosed as “invalid AttType”; semantically it is missing `Name`.

### `ibm53n06.xml`
- **Purpose:** Negative test targeting separator rules across multiple `AttDef` entries.
- **Key construct:** `<!ATTLIST a attr1 CDATA "default"attr2 ID #required>` lacks whitespace between first default value and second attribute name (`"default"attr2`).
- **Dependencies / integration role:** Stresses iterative parsing of multiple attribute definitions in one `ATTLIST`.
- **Risks / study notes:** Contains potentially compounding issue (`#required` lowercase vs `#REQUIRED`); primary intent is missing whitespace before next `Name`.

### `ibm53n07.xml`
- **Purpose:** Negative ordering test for `AttDef` components.
- **Key construct:** `<!ATTLIST a (abc|def) attr1 "abc">` places enumeration before attribute name.
- **Dependencies / integration role:** Verifies strict positional parsing in DTD attribute declarations.
- **Risks / study notes:** Good guard against parsers that reorder/reinterpret tokens heuristically.

### `ibm53n08.xml`
- **Purpose:** Another negative ordering case in `AttDef`.
- **Key construct:** `<!ATTLIST a "default" CDATA attr1 >` places default literal first, then type, then name.
- **Dependencies / integration role:** Confirms parser does not accept scrambled `Name/AttType/DefaultDecl` order.
- **Risks / study notes:** Helps ensure consistent fatal error handling for malformed DTD internals, not silent normalization.
