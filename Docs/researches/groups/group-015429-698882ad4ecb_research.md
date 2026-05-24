## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P49/ibm49i01.dtd`

**Purpose**
- Defines a deliberately invalid DTD case for XML 1.0 Production 49 (`choice` groups), targeting VC: Proper Group/PE Nesting.

**Important symbols/configuration**
- Element declarations:
  - `a` is `EMPTY`
  - `b` is mixed content `(#PCDATA|c)*`
  - `c` is `ANY`
- Parameter entities:
  - `%choice1` = `"(a|b"`
  - `%choice2` = `"|c)"`
- Invalid construction:
  - `<!ELEMENT child1 %choice1;%choice2; >`
  - Group delimiters are split across PE boundaries, which this test marks as invalid nesting behavior.

**Dependencies**
- Consumed by `ibm49i01.xml` via external subset `SYSTEM "ibm49i01.dtd"`.

**Integration role**
- Fixture input for Qt `qxmlstream` conformance tests under `invalid/P49`.
- Expected to trigger parser validity failure around PE/group nesting rules.

**Risks**
- Parser implementations may differ on strictness if they mishandle PE expansion timing or boundary checks.
- Easy to misread as syntactically recoverable unless VC rule enforcement is explicit.

**Study notes**
- Focus on how validators apply VC checks *after* PE substitution while still enforcing proper group/PE nesting constraints.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P49/ibm49i01.xml`

**Purpose**
- XML instance that activates the invalid DTD test for P49 nesting constraints.

**Important symbols/configuration**
- DOCTYPE:
  - External subset: `ibm49i01.dtd`
  - Internal subset adds `<!ELEMENT root (a,b)>`
- Document body: `<root><a/><b><c></c>...text...</b></root>`.

**Dependencies**
- Hard dependency on `ibm49i01.dtd` for the invalidity trigger.
- Internal subset defines `root`; external subset defines `a`, `b`, `c`, `child1`.

**Integration role**
- Runtime test artifact fed to XML parser; expected result is invalid/failed validity due to DTD rule violation, not instance content shape.

**Risks**
- If tests run in non-validating mode or without external subset loading, failure may not reproduce.
- Outcome depends on whether harness checks VC-level validity vs only well-formedness.

**Study notes**
- The instance itself is mostly normal; the negative signal comes from DTD processing path.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P49/ibm49i02.xml`

**Purpose**
- Second XML driver for the same VC category (`Proper Group/PE Nesting in P49`), likely paired with a separate invalid DTD variant.

**Important symbols/configuration**
- DOCTYPE references external subset `SYSTEM "ibm49i02.dtd"`.
- Internal subset again defines `root (a,b)`.
- Body structure mirrors `ibm49i01.xml`.

**Dependencies**
- Critical dependency on `ibm49i02.dtd` (not included in provided material), so exact invalid mechanism cannot be confirmed here.

**Integration role**
- Companion negative test input in the same invalid/P49 suite; intended to exercise another PE/group nesting failure pattern.

**Risks**
- Missing external DTD context prevents precise rule-path attribution.
- Same harness-mode risk: non-validating parsing could mask intended failure.

**Study notes**
- Compare with `ibm49i01.xml` to isolate what changes in `ibm49i02.dtd`; the XML payload is effectively a stable driver while DTD encodes the violation.
