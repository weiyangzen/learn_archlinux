## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P74/ibm74n01.xml`

### Purpose
Negative XML conformance test case for `QXmlStream` (from path: `XML-Test-Suite/.../not-wf/...`).  
It is designed to be **not well-formed** due to an invalid parameter-entity declaration in the DTD internal subset.

### Important Symbols / Configuration
- `<!DOCTYPE root [ ... ]>`: Internal DTD subset is the focus of the test.
- `<!ELEMENT root (#PCDATA)>`: Declares `root` as text-only content.
- `<!ATTLIST root att CDATA #IMPLIED>`: Optional attribute declaration (not used in instance).
- `<!NOTATION JPGformat SYSTEM "JPGFormat">`: Declares notation used by unparsed entities.
- `<!ENTITY % pImage SYSTEM "image.jpg" NDATA JPGformat>`:
  - Declares a **parameter entity** (`% pImage`).
  - Uses `NDATA`, which is only valid for **general unparsed entities**, not parameter entities.
  - Inline comment confirms intent: `wrong PEDef: NDataDecl ExternalID`.
- Document instance: `<root/>`.

### Dependencies
- XML 1.0 DTD parsing rules (especially entity declaration grammar and `NDATA` constraints).
- Test harness in Qt’s `qxmlstream` auto tests that classifies expected failures for `not-wf` suite files.

### Integration Role
Acts as a regression/standards-compliance guard: parser should reject this file as not well-formed during DTD processing, even though the XML instance body is trivial.

### Risks
- If parser accepts this declaration, it may indicate incorrect DTD grammar validation.
- Error reporting location/diagnostic can vary across parser implementations; test harness must assert failure category, not brittle message text.

### Study Notes
- Good specimen for distinguishing:
  - **Parameter entities** (`%name`) vs **general entities** (`name`).
  - When `NDATA` is legal (general external unparsed entities only).
- Useful when auditing parser behavior around internal subset validation order versus instance parsing.
