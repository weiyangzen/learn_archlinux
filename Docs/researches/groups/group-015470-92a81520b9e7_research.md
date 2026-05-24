### `ibm01n01.xml` — missing document element
- **Purpose**: Negative XML well-formedness case: file has XML declaration + DOCTYPE, but no root element instance.
- **Important symbols/configuration**:
  - `<?xml version="1.0"?>`
  - Internal subset: `<!ELEMENT book ANY>`
  - Comment `<!-- element is missing -->` indicates intentional defect.
- **Dependencies**: Relies only on XML 1.0 parser rules for document structure (prolog + exactly one document element).
- **Integration role**: In Qt’s `qxmlstream` XML-Test-Suite set under `not-wf/P01`, this should force parser error/end-state indicating missing root element.
- **Risks**:
  - Parsers that accept empty document content after DOCTYPE would incorrectly pass.
  - Error position/reporting may vary by implementation.
- **Study notes**: Useful for verifying strict enforcement of “one root element required,” independent of DTD validity.

### `ibm01n02.xml` — prolog appears after document element
- **Purpose**: Negative case for illegal ordering: document element appears first, then XML declaration and DOCTYPE.
- **Important symbols/configuration**:
  - Starts with `<doc>...`
  - Then `<?xml version="1.0"?>` and `<!DOCTYPE doc [...]>`
  - DTD declares `doc` as `ANY`, but declaration order is the real failure.
- **Dependencies**: XML grammar constraints on prolog placement (XML declaration/DOCTYPE must precede root element).
- **Integration role**: Ensures `QXmlStreamReader` rejects late prolog constructs instead of treating them as normal processing content.
- **Risks**:
  - Lenient parsers may recover and continue, masking conformance bugs.
  - Some harnesses may classify as generic syntax error rather than specific ordering violation.
- **Study notes**: Good edge case for parser state machine transitions from prolog to content; once root starts, declaration constructs must be disallowed.

### `ibm01n03.xml` — extra top-level content after root
- **Purpose**: Negative case for invalid document composition: content exists after the main document element closes.
- **Important symbols/configuration**:
  - Prolog + DOCTYPE with `doc` and `title` declarations.
  - Root element: `<doc>Wrong combination!</doc>`
  - Followed by `<?PI after document element?>`, `<title>...`, and another PI.
- **Dependencies**: XML well-formedness rule requiring exactly one top-level document element; no additional element content allowed after it (aside from allowed misc positioning constraints).
- **Integration role**: Validates stream reader termination rules and rejection of trailing top-level element/PI sequence in `not-wf/P01`.
- **Risks**:
  - Implementations may permit trailing processing instructions/comments in some modes; this file checks strict document-level handling when extra element also appears.
  - Error might be reported at first PI or at `<title>` depending on parser behavior.
- **Study notes**: Distinguishes DTD declaration correctness from document well-formedness; declarations are fine, document structure is not.
