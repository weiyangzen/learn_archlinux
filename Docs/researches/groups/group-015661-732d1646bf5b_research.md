### `ibm14v01.xml`
**Purpose**
- Valid XML conformance case for `#PCDATA` content being empty (`<student ...></student>`), i.e., legal zero-length character data.

**Important symbols/configuration**
- Internal DTD:
  - `<!ELEMENT student (#PCDATA)>` allows text content only.
  - `<!ATTLIST student first CDATA #REQUIRED last CDATA #IMPLIED>` enforces required `first`, optional `last`.
- Instance uses only `first="Snow"` and no text nodes.

**Dependencies**
- Relies on XML 1.0 DTD parsing/validation behavior and character data rules.
- Consumed by Qt’s XML conformance test harness (`qxmlstream` test suite layout).

**Integration role**
- Baseline “empty chardata” success case in IBM valid P14 set; helps ensure parser does not reject empty text content for `#PCDATA`.

**Risks**
- If harness/test expectations collapse empty text and missing text inconsistently, false negatives/positives can occur.
- Validation must still enforce required attribute despite empty content.

**Study notes**
- Useful contrast against whitespace-only and normal text variants (`ibm14v02`, `ibm14v03`).
- Check whether reader reports an empty `Characters` token vs no token depending on API mode.

---

### `ibm14v02.xml`
**Purpose**
- Valid XML conformance case for `#PCDATA` containing only whitespace character references.

**Important symbols/configuration**
- Same internal DTD as `ibm14v01`.
- Content: `&#x0A; &#x09; &#x0D;&#x20;` (LF, TAB, CR, SPACE via char refs, plus literal spacing in markup).

**Dependencies**
- Depends on correct character reference expansion and whitespace handling in XML parser.
- Uses DTD rules identical to sibling files for controlled comparison.

**Integration role**
- Verifies that whitespace-only character data is accepted as legal `#PCDATA` and that numeric char refs decode correctly.

**Risks**
- Parsers may normalize/report whitespace differently (especially CR/LF handling), which can affect strict token/value assertions.
- Mixed literal and referenced whitespace may produce subtle expectation mismatches.

**Study notes**
- Good target for checking API behavior under whitespace-preservation settings.
- Compare decoded text output and normalization against XML 1.0 rules in the harness.

---

### `ibm14v03.xml`
**Purpose**
- Valid XML conformance case for ordinary non-empty text in `#PCDATA` (“This is a test”).

**Important symbols/configuration**
- Same DTD constraints (`student` text-only; `first` required, `last` optional).
- Instance sets both attributes: `first="Snow" last="Man"` and plain character data.

**Dependencies**
- Standard XML text parsing with DTD validation for attributes/content model.
- Part of IBM XML-Test-Suite valid corpus consumed by Qt serialization tests.

**Integration role**
- “Normal text” control case complementing empty and whitespace-only cases; confirms typical legal character data path.

**Risks**
- Low intrinsic risk; mostly serves as reference behavior.
- Any regression here likely indicates broad text tokenization/validation issues, not edge-case-specific defects.

**Study notes**
- Helps isolate whether failures are specific to empty/whitespace handling versus general `#PCDATA` support.
- Because text excludes `<`, `&`, and `]]>`, it cleanly tests baseline character data acceptance.
