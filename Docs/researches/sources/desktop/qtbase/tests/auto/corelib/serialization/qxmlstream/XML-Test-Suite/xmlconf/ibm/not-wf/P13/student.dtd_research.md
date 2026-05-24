# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P13/student.dtd

Source group: `group-015488-ee7312fd1092`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P13/ibm13n01.xml`

- **Purpose:** Negative XML well-formedness test for **Production 13 (PubidLiteral / PubidChar)** using an invalid character `{` in a `PUBLIC` identifier.
- **Important symbols/config:**
  - `<!ENTITY info PUBLIC "This is a {test} " "student.dtd">`
  - Root usage: `<student>My Name is &info;. </student>`
- **Dependencies:** References external entity system ID `student.dtd`.
- **Integration role:** Part of Qt’s imported XML conformance suite (`not-wf/P13`), expected to be rejected by parser before normal content processing.
- **Risks:** If parser accepts `{` in public IDs, it may falsely pass non-conformant input.
- **Study notes:** This case isolates one illegal pubid character while keeping document shape simple.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P13/ibm13n02.xml`

- **Purpose:** Negative well-formedness test for invalid pubid character `~` in `PUBLIC` literal.
- **Important symbols/config:**
  - `<!ENTITY info PUBLIC "This is a test~. " "student.dtd">`
  - Same entity expansion site in `<student>...&info;...</student>`
- **Dependencies:** Same external `student.dtd` reference.
- **Integration role:** Companion case to other `P13` failures; validates strict pubid character filtering.
- **Risks:** Overly permissive tokenizer/DTD parser could accept `~` and break standards compliance.
- **Study notes:** Useful for checking whether implementation validates each character class, not just delimiter syntax.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P13/ibm13n03.xml`

- **Purpose:** Negative well-formedness test for non-ASCII character `á` in `PUBLIC` identifier.
- **Important symbols/config:**
  - XML declaration includes `encoding="utf-8"`.
  - `<!ENTITY info PUBLIC "This is a test á " "student.dtd">`
- **Dependencies:** External `student.dtd`; UTF-8 decoding must occur before pubid validation.
- **Integration role:** Confirms parser enforces PubidChar restrictions even when document encoding supports the character.
- **Risks:** Parser may confuse “valid encoded character” with “valid pubid character,” causing false acceptance.
- **Study notes:** Good boundary test between encoding correctness and grammar-level validity.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P13/student.dtd`

- **Purpose:** Minimal DTD artifact used as the system identifier target for `info` external entity declarations in this group.
- **Important symbols/config:**
  - `<?xml encoding="utf-8"?>`
  - `<!ELEMENT student (#PCDATA)>`
- **Dependencies:** Consumed indirectly by `ibm13n01.xml` / `02` / `03` via `PUBLIC ... "student.dtd"`.
- **Integration role:** Keeps external reference resolvable so failures can focus on `PUBLIC` identifier legality.
- **Risks:** In these tests, parser may fail before loading this file; reliance is mostly structural.
- **Study notes:** This file provides baseline grammar for `student` element, but main assertions are in the XML files’ DOCTYPE entity declarations.

