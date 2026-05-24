# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P13/student.dtd

Source group: `group-015657-ca6e1cd4c6ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P13/ibm13v01.xml`

**Purpose**
- Valid XML conformance test case targeting XML 1.0 public identifier handling (`P13` bucket in this suite path).
- Specifically exercises a `PUBLIC` identifier literal containing a broad set of allowed `PubidChar` characters.

**Important symbols / configuration**
- XML declaration: `<?xml version="1.0"?>`.
- DOCTYPE with external ID:
  - Root name: `student`
  - Public literal: `"#x20 #xD #xA abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ -'()+,./:=?;!*#@$_% "`
  - System literal: `"student.dtd"`
- Instance content: `<student>My Name is SnowMan. </student>`

**Dependencies**
- External DTD file: `student.dtd` in the same directory.
- XML parser behavior for:
  - DOCTYPE parsing
  - `PUBLIC` literal character validation
  - External subset resolution (if enabled in test harness)

**Integration role**
- Feeds Qt’s `qxmlstream` auto-tests via the embedded XML Test Suite corpus.
- Acts as a positive/valid case: parser should accept this document without conformance errors.

**Risks / edge cases**
- Public literal starts with tokens like `#x20 #xD #xA`; parser must treat them as literal text in the pubid string, not character references.
- Trailing spaces/newlines in document may reveal whitespace-handling differences in strict validators.
- If external entity loading is disabled by policy, test harness must still define expected behavior (pass/fail mode) consistently.

**Study notes**
- Useful specimen for verifying exact allowed `PubidChar` set behavior in DOCTYPE `PUBLIC` IDs.
- Good companion to invalid `P13` cases to confirm boundary enforcement.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P13/student.dtd`

**Purpose**
- Minimal DTD backing file for the `student` test documents in this folder.

**Important symbols / configuration**
- XML text declaration-like header: `<?xml encoding="utf-8"?>` (DTD file begins with an XML declaration form).
- Single element declaration: `<!ELEMENT student (#PCDATA)>`.

**Dependencies**
- Consumed by XML instance documents referencing `"student.dtd"` via system identifier.
- Depends on parser support for external DTD subset parsing.

**Integration role**
- Supplies the root element grammar required for `ibm13v01.xml` to remain valid when DTD is processed.
- Keeps test focus on public-id lexical validity rather than complex content models.

**Risks / edge cases**
- Some parsers differ in tolerance/handling of declaration forms at start of external DTD text; test environment must align with XML rules implemented in `qxmlstream`.
- Extremely minimal grammar means it does not stress attribute/default/entity behaviors.

**Study notes**
- Baseline DTD intentionally simple; primary test signal is in DOCTYPE public identifier, not DTD semantics.

