## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/valid/P07/ibm07v01.xml`

### Purpose
Valid XML 1.1 conformance sample for `NMTOKEN` attribute value handling. It exercises whether a parser accepts a wide set of legal `NameChar` code points inside `NMTOKEN` values (per test comment “in P07”).

### Important symbols / configuration
- XML declaration: `version="1.1"`, `encoding="UTF-8"`.
- Internal DTD:
  - Element: `NMtokenName` with content model `ANY`.
  - Attributes: `thistoken0` … `thistoken37`, each declared as `NMTOKEN #IMPLIED`.
- Instance document:
  - Single `NMtokenName` element with all 38 attributes populated.
  - Attribute values are mostly single-character boundary/probe characters (Latin extended, Greek/Coptic range edges, punctuation, CJK symbols, ZWNJ/ZWJ, private-use-like glyphs, `_`, `.`, digit `0`, middle dot, etc.).

### Dependencies
- Depends on XML 1.1 parsing rules for `NMTOKEN` lexical validity.
- Depends on DTD-aware attribute type checking (the `NMTOKEN` declarations are in the internal subset).
- UTF-8 decoding must preserve non-ASCII code points correctly.

### Integration role
- Part of Qt’s `qxmlstream` XML-Test-Suite corpus under `valid/P07`.
- Serves as a positive (must-accept) regression case: parser should accept these token characters without reporting well-formedness/validity errors for this file.

### Risks / edge cases
- Easy to mis-handle if parser/library applies XML 1.0 `NameChar` rules instead of XML 1.1.
- Unicode boundary characters can expose normalization or character-class table bugs.
- Rendering/editor display may obscure exact code points; visual similarity can hide corruption.

### Study notes
- Focus review on `NMTOKEN` character-class implementation, not element/attribute *names* (only values are being stressed).
- Verify behavior with and without DTD processing enabled in the test harness, since `NMTOKEN` typing comes from the DTD.
- Useful as a targeted fixture when debugging Unicode class tables in stream parsers.
