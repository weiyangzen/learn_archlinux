### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P82/ibm82v01.xml`

**Purpose**
- Validity test input for XML parser conformance (IBM XML Test Suite, P82/P83 area).
- Verifies handling of `PUBLIC` identifier in a `NOTATION` declaration and correct use of an unparsed entity via an `ENTITY`-typed attribute.

**Important symbols / configuration**
- `<!DOCTYPE root [...]>` internal subset defines all constraints.
- `<!ELEMENT root (#PCDATA)>`: `root` contains text only.
- `<!ATTLIST root att CDATA #IMPLIED>`: optional CDATA attribute (unused in instance).
- `<!ATTLIST root entatt1 ENTITY #REQUIRED>`: required attribute whose value must name an unparsed entity.
- `<!NOTATION JPGformat PUBLIC "-//image//notreal">`: notation with a public identifier.
- `<!ENTITY unparsed1 SYSTEM "image.jpg" NDATA JPGformat>`: unparsed entity bound to notation `JPGformat`.
- Instance: `<root entatt1="unparsed1">...` correctly references that unparsed entity.

**Dependencies**
- Depends on DTD-aware validation behavior (declarations must be read from internal subset).
- Logical external reference: `image.jpg` system ID for unparsed entity metadata (not parsed as XML content).

**Integration role**
- Acts as a **valid** fixture in `qxmlstream`/serialization XML conformance tests.
- Ensures parser accepts ENTITY attribute usage tied to a declared unparsed entity + notation/public ID.

**Risks / edge concerns**
- Non-validating parsers may ignore parts of DTD semantics, causing false pass/fail differences.
- Implementations that mishandle notation/public ID or ENTITY-typed attributes could reject valid input.
- File availability of `image.jpg` should not affect basic well-formedness parsing, but may affect strict resolver behavior in some harnesses.

**Study notes**
- Key conformance point: ENTITY attribute value must be a declared unparsed entity name.
- `PUBLIC` in `NOTATION` is central here; this case is intentionally minimal to isolate declaration semantics.
- Comment indicates paired coverage intent for production/tests labeled P82 and P83.
