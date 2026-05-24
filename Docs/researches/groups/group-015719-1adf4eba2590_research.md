## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P28/out/ibm28v01.xml`

### Purpose
Minimal valid XML output fixture: a single empty element with explicit start/end tags (`<animal></animal>`). It likely serves as a baseline conformance case for parsing/serialization correctness.

### Important Symbols / Configuration
- Root element: `animal`
- No XML declaration, DTD, attributes, namespaces, text, or child elements.

### Dependencies
- Depends only on XML 1.0 well-formedness/validity rules for element structure.
- In test context, consumed by Qt `qxmlstream` XML conformance harness and comparison logic.

### Integration Role
- Acts as a “lowest-complexity valid document” control case within IBM XML test suite subset (`valid/P28/out`).
- Useful for verifying parser behavior when no prolog/DTD/PI/content complications exist.

### Risks
- Very low coverage by itself; can pass even if parser has issues with declarations, entities, DTDs, or mixed content.
- If whitespace handling bugs exist, this fixture won’t expose them.

### Study Notes
- Treat as sanity-check fixture.
- Compare against richer P28 cases (like `ibm28v02.xml`) to understand incremental feature coverage.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P28/out/ibm28v02.xml`

### Purpose
Valid XML output fixture combining processing instruction, internal DTD subset with notation declaration, numeric character references, nested elements, attributes, and empty elements. It exercises multiple XML constructs in one document.

### Important Symbols / Configuration
- Processing instruction: `<?sound "This is a PI" ?>`
- DOCTYPE: `<!DOCTYPE animal [ ... ]>`
- Notation declaration: `<!NOTATION animal_class SYSTEM 'ibm28v02.txt'>`
- Root element: `animal`
- Child elements: `cat`, `tiger`, `cat` (empty), `leopard` with `small` and `big`
- Attribute: `tiger color="white"`
- Character references: `&#10;` used for line breaks in serialized form.

### Dependencies
- XML parser support for:
  - Processing instructions
  - Internal DTD subset parsing
  - NOTATION declarations
  - Character reference decoding/round-trip
  - Element/attribute parsing and nesting
- External system identifier string (`ibm28v02.txt`) appears in notation declaration; as notation metadata, it may not require fetching during non-validating parse.

### Integration Role
- Mid-complexity conformance sample for `qxmlstream` behavior under “valid” IBM test suite cases.
- Helps validate that serializer/parser preserves structural correctness across prolog + DTD + body content.

### Risks
- Potential parser differences around PI spacing/format retention (lexical vs semantic comparison).
- DTD/notation handling may vary between validating and non-validating modes.
- Character reference normalization (`&#10;` vs literal newline) can cause fragile string-based expected-output checks.

### Study Notes
- Distinguish semantic equivalence from byte-exact serialization when interpreting failures.
- If test fails, inspect:
  1. PI tokenization
  2. DOCTYPE/internal subset retention
  3. Entity/char-ref normalization
  4. Empty-element serialization form (`<cat></cat>` vs `<cat/>`)
