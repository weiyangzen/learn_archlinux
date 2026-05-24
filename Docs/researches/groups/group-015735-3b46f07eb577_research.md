### `ibm32v01.xml`
**Purpose**
- Minimal valid XML fixture with an empty `animal` element and one normal attribute (`color="yellow"`).
- Likely serves as an expected-output (“golden”) file for XML conformance checks in Qt’s `qxmlstream` test suite (`.../valid/P32/out`).

**Important symbols / configuration**
- Root element: `animal`
- Attribute: `color="yellow"`
- Explicit start/end form (`<animal ...></animal>`) instead of self-closing syntax.

**Dependencies**
- XML 1.0 well-formedness rules for element and attribute syntax.
- Test harness that compares parser output against this exact structure.

**Integration role**
- Baseline case for attribute parsing and empty-element handling in serialization/round-trip behavior.

**Risks**
- Test fragility if harness treats `<animal/>` and `<animal></animal>` differently when semantic equivalence is expected.
- Attribute normalization/ordering assumptions could cause false negatives.

**Study notes**
- Good control case before testing special characters or whitespace behavior.


### `ibm32v02.xml`
**Purpose**
- Valid text-content fixture: `animal` element containing plain character data.

**Important symbols / configuration**
- Element text: `This is a yellow tiger`
- No attributes; no child elements.

**Dependencies**
- Character data tokenization and text node preservation by XML stream reader/writer.

**Integration role**
- Verifies basic content parsing and output stability for simple element text.

**Risks**
- Whitespace collapsing by downstream comparators (if they normalize unexpectedly) could hide regressions in text preservation.

**Study notes**
- Useful as a baseline paired with mixed-content and whitespace-preservation cases.


### `ibm32v03.xml`
**Purpose**
- Valid attribute-value edge case: punctuation character `)` in `class` attribute.

**Important symbols / configuration**
- Attribute: `class=")"`
- Demonstrates non-alphanumeric attribute value acceptance.

**Dependencies**
- XML attribute value grammar and escaping rules (no escaping needed for `)`).

**Integration role**
- Confirms parser does not over-restrict attribute values to identifier-like tokens.

**Risks**
- Overly strict validation layers (outside core XML rules) may reject legal punctuation values.
- Could be confused with language-specific semantics of `class` (not relevant to XML validity).

**Study notes**
- Good candidate for distinguishing XML validity from application-level schema constraints.


### `ibm32v04.xml`
**Purpose**
- Whitespace-sensitive and mixed-content fixture using `xml:space="preserve"` plus character references and child element.

**Important symbols / configuration**
- `xml:space="preserve"`: requests preservation of whitespace in element content.
- Character references: `&#10;` (line feed) around content.
- Mixed content: text + child element `<a></a>` + text.

**Dependencies**
- Built-in XML namespace semantics for `xml:*` attributes.
- Correct decoding of numeric character references.
- Mixed-content handling in stream parsing/serialization.

**Integration role**
- Critical conformance case for whitespace preservation and text/element boundary handling in `qxmlstream`.

**Risks**
- Common regression area: unintended trimming, normalization, or reflow of whitespace/newlines.
- Serializer may alter indentation/newline placement and fail strict golden comparisons.

**Study notes**
- High-value file for validating exact text node boundaries and preservation guarantees under `xml:space="preserve"`.
