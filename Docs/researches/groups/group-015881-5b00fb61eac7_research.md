## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P79/ibm79v01.ent`

### Purpose
External entity file used by the XML test case to inject element declarations into the internal DTD subset via a parameter entity reference.

### Important symbols / configuration
- `<!ELEMENT name (#PCDATA)>`
- `<!ELEMENT notebook (#PCDATA)>`

These declarations define `name` and `notebook` as text-only elements.

### Dependencies
- Consumed by `ibm79v01.xml` through:
  - `<!ENTITY % epe SYSTEM "ibm79v01.ent" >`
  - `%epe;`

### Integration role
- Verifies that the parser resolves and expands an external **parameter entity** inside the DTD and incorporates declarations from that file.

### Risks
- Relative system identifier resolution must be correct; test can fail if working directory/base URI handling is wrong.
- If external entity loading is disabled by parser settings, this case may fail despite well-formed input.

### Study notes
- `notebook` is declared here as an **element**, while `notebook` is also used as an **attribute name** in the XML’s `ATTLIST`; XML allows this (different namespaces: element type names vs attribute names).

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P79/ibm79v01.xml`

### Purpose
Valid XML conformance test (IBM P79) exercising DTD internal subset + external parameter entity inclusion.

### Important symbols / configuration
- XML declaration: `<?xml version="1.0"?>`
- DOCTYPE internal subset:
  - `<!ELEMENT book ANY>`
  - `<!ATTLIST notebook att CDATA #IMPLIED>`
  - External parameter entity declaration and expansion:
    - `<!ENTITY % epe SYSTEM "ibm79v01.ent" >`
    - `%epe;`
- Document instance:
  - `<book><name>XML Handbook</name> This is a book</book>`

### Dependencies
- Depends on `ibm79v01.ent` for `name` and `notebook` element declarations.
- Depends on parser support for external DTD subset retrieval and parameter-entity expansion.

### Integration role
- Part of Qt `qxmlstream` XML test suite under `valid/P79`; likely used to confirm acceptance of this grammar construction as valid input.
- Tests coexistence of:
  - `book` declared as `ANY`
  - child element `name`
  - trailing character data inside `book`

### Risks
- Security-hardening modes (no external entity loading) can alter expected behavior.
- `book ANY` is permissive; this test does not constrain content-model validation tightly.
- Network/filesystem resolution policies may affect `SYSTEM` entity lookup.

### Study notes
- This case is “valid” specifically because the DTD declarations become complete after `%epe;` expansion.
- Mixed content in `book` works here because `ANY` allows element and character content.
