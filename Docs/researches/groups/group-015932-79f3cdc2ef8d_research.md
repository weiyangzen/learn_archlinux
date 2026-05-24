### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/valid/P04/ibm04v01.xml`

**Purpose**
- XML 1.1 **validity/conformance sample** that checks whether parsers accept element names starting with specific non-ASCII and boundary Unicode characters.
- Located under `valid/P04`, so expected outcome is successful parse (and DTD acceptance) in XML 1.1 mode.

**Important symbols / configuration**
- XML declaration: `<?xml version="1.1" encoding="UTF-8"?>` (critical: XML 1.1 rules, UTF-8 decoding).
- Internal DTD subset declares many element types whose names begin with edge characters (examples: `:`, `À`, `Ͱ`, `΀`, `‌`/U+200C, `‍`/U+200D, `⿯`, `、`, `퟿`, `更`).
- Document body instantiates each declared element as empty tags under `<LegalNameStartChar>...</LegalNameStartChar>`.
- Inline comment records code-point boundary intent for legal name characters.

**Dependencies**
- XML 1.1 name-tokenization rules (especially `NameStartChar` handling).
- UTF-8 decoder correctness for multi-byte and compatibility-range characters.
- DTD parsing/validation support in the test harness.

**Integration role**
- Acts as a regression guard in Qt `qxmlstream` conformance coverage for Unicode name handling.
- Complements other XML-Test-Suite cases by stressing parser behavior at character-range edges rather than structure complexity.

**Risks / failure modes**
- Namespace-aware implementations may treat leading `:` differently than plain XML name parsing.
- Zero-width characters (`U+200C`, `U+200D`) can be mishandled by sanitization or normalization layers.
- Off-by-one bugs in Unicode range checks can incorrectly reject/accept boundary code points.
- Tooling/editors may silently alter invisible characters, corrupting the test.

**Study notes**
- This file is primarily about **lexical name legality**, not business semantics.
- Useful when debugging “invalid name” parser errors: compare failures against exact characters used here.
- Preserve file encoding and exact glyphs when copying/modifying; prefer code-point-aware inspection tools.
