### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P35/ibm35v01.xml`

**Purpose**
- Minimal **valid XML** test case for DTD attribute declaration/usage of `xml:lang`.
- Verifies that a required `xml:lang` attribute declared in DTD is present on the root element.

**Important symbols / configuration**
- `<!DOCTYPE book [...]>`: Internal DTD subset is embedded in the document.
- `<!ELEMENT book ANY>`: Declares `book` element content model as unconstrained (`ANY`).
- `<!ATTLIST book xml:lang CDATA #REQUIRED>`: Declares `xml:lang` as required, type `CDATA`.
- `<book xml:lang="en">...`: Instance satisfies the required attribute rule.

**Dependencies**
- XML 1.0 DTD-aware validation behavior (attribute declaration + requiredness).
- Parser behavior around reserved `xml:*` attributes (`xml:lang`) in DTD declarations.

**Integration role**
- Part of QtBase `qxmlstream` XML conformance inputs (IBM XML test suite subset).
- Likely consumed by automated tests that classify inputs as valid/invalid and compare parser/validator outcomes.

**Risks / edge considerations**
- `ANY` content model keeps structure checks weak; this file isolates attribute validation only.
- If a parser runs non-validating mode, required-attribute enforcement may be skipped.
- Namespace handling confusion is possible in some implementations when `xml:lang` is treated specially.

**Study notes**
- Good baseline for “required attribute present” scenario.
- Useful paired-negative variant (not in this file): same document without `xml:lang` to confirm failure path.

