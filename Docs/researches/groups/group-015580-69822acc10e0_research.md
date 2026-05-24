### `ibm65n01.dtd`
**Purpose**
- Negative DTD fixture for XML 1.0 *Production 65* (conditional sections), intended to be **not well-formed**.

**Important symbols / configuration**
- Uses conditional section start: `<![IGNORE[ ... ]]>`.
- Injects illegal trailing content: `]]> this is illegal`.
- Contains malformed nested markup-like sequence:
  - standalone `<![` block,
  - extra `]]>` delimiters,
  - unbalanced/invalid conditional-section delimiter usage.

**Dependencies**
- Referenced by `ibm65n01.xml` via `<!DOCTYPE animal SYSTEM "ibm65n01.dtd">`.

**Integration role**
- Supplies parser-failure input for Qt `qxmlstream` conformance tests under `not-wf/P65`.

**Risks**
- Easy to misread because multiple delimiter patterns (`<![`, `]]>`) are intentionally broken.
- Failure mode may vary by parser strictness if test harness does not assert exact error class/location.

**Study notes**
- Focus on conditional-section delimiter balancing rules and where `]]>` is legal.
- Compare parser behavior between DTD-context tokenization and general document parsing.

---

### `ibm65n01.xml`
**Purpose**
- Test document that triggers loading of malformed external subset `ibm65n01.dtd`.

**Important symbols / configuration**
- DOCTYPE with external DTD system identifier.
- Internal subset defines `<!ELEMENT animal ANY>` (valid locally), but external subset is expected to break parsing.
- Body text includes “Illegal sequence of ']]'” as descriptive test annotation.

**Dependencies**
- Hard dependency on sibling file `ibm65n01.dtd`.

**Integration role**
- Entrypoint file used by XML test runner; expected result is parser rejection due to DTD well-formedness error.

**Risks**
- If external entity loading is disabled in a given test mode, this case may not exercise intended failure path.

**Study notes**
- Confirm harness configuration enables external subset parsing for this case.
- Error should originate from DTD parsing, not element content.

---

### `ibm65n02.dtd`
**Purpose**
- Second negative DTD fixture for Production 65, targeting illegal `<![` usage/partial markup in ignored section context.

**Important symbols / configuration**
- Starts `<![IGNORE[ ...` and then includes raw `<![` sequences inside content.
- Comment states this is illegal because it is partial markup.
- Includes additional nested-looking `<![` before an element declaration; delimiter structure intentionally invalid.

**Dependencies**
- Referenced by `ibm65n02.xml` as external subset.

**Integration role**
- Distinct malformed-pattern case in same rule family (`P65`) to ensure parser catches different delimiter/token errors.

**Risks**
- Similar surface structure to `ibm65n01.dtd`; can be conflated unless test IDs are tracked.
- Ambiguity in exactly where parser reports first fatal error (first illegal `<![` vs later imbalance).

**Study notes**
- Treat as “illegal conditional-section opening token sequence” case.
- Useful for verifying tokenizer does not accept partial markup starts in ignored-section text.

---

### `ibm65n02.xml`
**Purpose**
- Wrapper XML document that imports `ibm65n02.dtd` to execute second malformed-conditional-section test.

**Important symbols / configuration**
- External DTD reference: `SYSTEM "ibm65n02.dtd"`.
- Internal subset element declaration is valid; expected failure still comes from external subset.

**Dependencies**
- Depends on `ibm65n02.dtd`.

**Integration role**
- Test-suite driver input under `XML-Test-Suite/xmlconf/ibm/not-wf/P65`; expected parser outcome is fatal not-well-formed error.

**Risks**
- Same as paired file: test is ineffective if external DTD processing is skipped by parser settings.

**Study notes**
- Validate that this case and `ibm65n01` fail for different lexical reasons to avoid redundant coverage.
