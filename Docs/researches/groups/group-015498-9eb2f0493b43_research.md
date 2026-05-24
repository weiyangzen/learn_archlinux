## `ibm18n01.xml` — invalid CDATA end marker without start
**Purpose**
- Negative XML conformance case (`not-wf`, production 18 / CDATA section area): checks parser behavior when `]]>` appears in character data without a preceding `<![CDATA[`.

**Important symbols / configuration**
- XML declaration: `<?xml version="1.0"?>`
- Internal DTD subset:
  - `<!ELEMENT student (#PCDATA)>`
- Payload:
  - `<student>My Name is SnowMan. This is <normal> text]]></student>`
- Key invalid token sequence: stray `]]>` in normal content.

**Dependencies**
- Consumed by Qt `qxmlstream` XML test harness via XML-Test-Suite corpus.
- Semantics depend on XML 1.0 well-formedness rules for CDATA delimiters.

**Integration role**
- Acts as a regression guard for tokenizer/state-machine handling of CDATA terminators.
- Expected outcome: parser reports well-formedness error (must not accept as normal text).

**Risks**
- If parser accepts this input, it indicates delimiter handling bugs and potential downstream parse-state corruption.
- Declared content model `(#PCDATA)` plus embedded `<normal>` also conflicts structurally; test intent is primarily malformed CDATA syntax, so failures may be multi-cause.

**Study notes**
- Useful for verifying exact error location and message around unmatched `]]>`.
- Compare with valid CDATA and with missing-end variant (`ibm18n02.xml`) to ensure distinct diagnostics.

## `ibm18n02.xml` — CDATA start without end marker
**Purpose**
- Negative XML conformance case for unterminated CDATA: `<![CDATA[` is opened but `]]>` is missing before document end / closing tag context.

**Important symbols / configuration**
- XML declaration: `<?xml version="1.0"?>`
- Internal DTD subset:
  - `<!ELEMENT student (#PCDATA)>`
- Payload:
  - `<student>My Name is SnowMan. <![CDATA[This is <normal> text </student>`
- Key invalid condition: missing CDATA terminator `]]>`.

**Dependencies**
- Parsed by Qt XML streaming parser tests from XML-Test-Suite.
- Relies on XML 1.0 CDATA section termination requirements.

**Integration role**
- Ensures parser correctly detects EOF/structure errors while inside CDATA mode.
- Expected outcome: hard well-formedness failure, not partial recovery as valid element markup.

**Risks**
- Incorrect handling can cause parser to treat following markup as CDATA indefinitely, masking structural errors.
- Like the first file, DTD `(#PCDATA)` and apparent markup text are secondary; primary target is CDATA closure logic.

**Study notes**
- Validate parser state transition on entering CDATA and mandatory close condition.
- Pair with `ibm18n01.xml` to test both unmatched-end and missing-end CDATA failure paths.
