### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P76/ibm76i01.xml`

**Purpose**
- Invalid XML conformance test targeting XML 1.0 validity constraint **“Notation Declared”** (comment notes: `test P76 VC: Notation Declared`).
- Verifies that a validating parser rejects an unparsed entity whose notation is undeclared.

**Important symbols / configuration**
- `<!ELEMENT root (#PCDATA)>` and `<!ATTLIST root att CDATA #IMPLIED>`: baseline element/attribute declarations.
- Parameter entity:
  - `%pe1` expands to an `ATTLIST` declaration for `root att2` with default `&ge1;`.
- General entity:
  - `ge1 = "attdefaultvalue"` (used inside `%pe1` expansion).
- Failing construct:
  - `<!ENTITY ge2 SYSTEM "image.jpg" NDATA JPGformat>`
  - `JPGformat` notation is never declared via `<!NOTATION ...>`, which triggers the VC violation.

**Dependencies**
- DTD-aware XML parser with:
  - Internal subset parsing
  - Parameter/general entity expansion
  - Validity checking for unparsed entities and notation declarations.

**Integration role in suite**
- Located under IBM `invalid/P76`, so it is a negative test input for `qxmlstream`/XML conformance harness.
- Expected harness behavior: parse/validation should fail specifically for undeclared notation, not for generic syntax.

**Risks / pitfalls**
- Non-validating mode may not report this as an error, causing false pass/fail depending on test harness expectations.
- Implementations with incomplete DTD validity checks may miss the `NDATA` notation rule.
- Entity expansion timing bugs can obscure the intended failure signal.

**Study notes**
- Core rule to review: unparsed entity declarations using `NDATA` must reference a previously declared notation.
- Useful to confirm test assertions check for the specific validity category (notation declaration), not just “any error.”
