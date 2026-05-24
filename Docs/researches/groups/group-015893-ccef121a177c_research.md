## `ibm86v01.xml` (P86 valid ideographic-name test)

**Purpose**
- Validity/conformance case for XML Production 86 (historically `Ideographic` in XML 1.0), embedded in an internal DTD subset.
- Verifies that specific CJK ideographic code points/ranges are accepted in a `Name` context (here, a PI target token).

**Important symbols/configuration**
- XML declaration: `version="1.0"` and `encoding="UTF-8"`.
- Internal DOCTYPE subset with:
  - `<!ELEMENT book ANY>`
  - A PI-like construct with target text containing ideographic characters and annotated range endpoints:
    - `4E00-9FA5` samples (`一`, `龥`)
    - discrete `3007` sample (`〇`)
    - `3021-3029` samples (`〡`, `〩`)
    - additional in-range examples (`盒`, `〥`)

**Dependencies**
- UTF-8-capable XML parser.
- Parser behavior aligned with the XML conformance edition this IBM test suite targets (Production 86 semantics).
- Test harness that treats this file as **valid** input.

**Integration role**
- Part of Qt `qxmlstream` conformance corpus (`xmlconf/ibm/valid/P86`).
- Acts as a regression guard for non-ASCII name-character acceptance in DTD/internal-subset tokenization and PI target parsing.

**Risks / edge considerations**
- Spec-edition mismatch risk: character-class definitions differ across XML editions; parser may fail/pass differently if bound to another edition profile.
- Unicode handling risk: incorrect code-point classification or UTF-8 decoding can produce false invalidation.
- Tokenization risk: PI target/name parsing bugs around non-Latin characters.

**Study notes**
- Useful when diagnosing failures involving `NameStartChar`/ideographic classification in XML parsers.
- Keep focus on character-class acceptance, not document structure (`<book/>` is intentionally minimal).
