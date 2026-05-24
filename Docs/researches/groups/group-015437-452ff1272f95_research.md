## `ibm51i01.dtd`
**Purpose**
- Defines DTD element declarations used by an IBM XML Conformance invalid test for XML 1.0 Production 51 (mixed-content validity constraints).

**Important symbols / configuration**
- Element declarations: `a`, `b`, `c`, `d`, `e`, `f`, `g`, `h`.
- Parameter entities:
  - `%mixed1` = `"(#PCDATA|"`
  - `%mixed2` = `"c|b|a)*"`
- Key declaration under test: `<!ELEMENT e %mixed1;%mixed2; >` (PE expansion inside mixed-content grammar).
- Inline comments indicate intended failure mode: improper PE/group nesting and malformed parenthesis balance.

**Dependencies**
- Consumed by `ibm51i01.xml` via external DOCTYPE system identifier.
- Relies on XML parser’s DTD parser and validity-constraint checks.

**Integration role**
- Negative conformance fixture in Qt’s bundled XML-Test-Suite (`qxmlstream` auto tests), used to verify rejection of invalid DTD constructs tied to P51 constraints.

**Risks**
- Comments and declarations suggest more than one possible grammar issue; parser error classification may vary across implementations.
- Whitespace variability in mixed-content declarations can expose tokenizer edge cases.

**Study notes**
- Focus on VC expectations around mixed-content form and PE expansion boundaries.
- Useful to compare whether parser reports “proper group/PE nesting” vs generic DTD syntax error.

---

## `ibm51i01.xml`
**Purpose**
- Minimal instance document that references `ibm51i01.dtd` to trigger invalid DTD handling.

**Important symbols / configuration**
- External DTD reference: `SYSTEM "ibm51i01.dtd"`.
- Internal subset adds `<!ELEMENT root ANY>` so document structure is otherwise permissive.
- Instance content uses `<a>` and `<b>` only.

**Dependencies**
- Depends on external DTD file and parser setting that processes DTDs/validity checks.

**Integration role**
- Driver document for the `ibm51i01.dtd` invalid-case test in the conformance suite.

**Risks**
- If parser runs in non-validating or DTD-disabled mode, intended failure may not surface.
- Internal subset + external subset interaction can affect diagnostic order.

**Study notes**
- Expected outcome is invalid due to DTD issues, not instance element-content mismatch.
- Good fixture for checking whether `qxmlstream` test harness correctly flags invalid external DTD parsing.

---

## `ibm51i03.dtd`
**Purpose**
- Placeholder external DTD file for companion invalid test `ibm51i03.xml`.

**Important symbols / configuration**
- Contains only XML declaration and blank lines; no declarations.

**Dependencies**
- Not referenced in `ibm51i03.xml` (which uses only internal subset), so effectively inert for this case.

**Integration role**
- Likely present for naming/layout consistency in suite directories; no active semantic role in this specific test execution.

**Risks**
- Can confuse maintenance/readers into assuming external subset participation when none exists.

**Study notes**
- Treat as non-contributing artifact for this test vector unless harness explicitly loads file by convention.

---

## `ibm51i03.xml`
**Purpose**
- Invalid XML DTD test targeting P51 validity constraint “No Duplicate Types” in mixed-content declaration.

**Important symbols / configuration**
- Internal DOCTYPE subset defines:
  - `root`, `a`, `b`, `c`, `d`
  - Invalid mixed-content declaration: `<!ELEMENT e (#PCDATA|a|a|b|c)* >` (duplicate `a`).
- Comments explicitly label intended invalid condition.

**Dependencies**
- Self-contained internal DTD subset; no effective external DTD dependency for the tested rule.

**Integration role**
- Negative conformance case ensuring parser rejects mixed-content models with duplicate element names.

**Risks**
- Some parsers may emit broad DTD validity errors without specific duplicate-type messaging.
- If only well-formedness (not validity constraints) is checked, failure may be missed.

**Study notes**
- Clear, focused P51 case: duplicate tokens in `(#PCDATA|...)*`.
- Good for asserting strict VC enforcement behavior in Qt XML test harness.
