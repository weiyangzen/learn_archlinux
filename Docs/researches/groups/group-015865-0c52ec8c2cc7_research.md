## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P68/ibm68v01.dtd`

- **Purpose**: External DTD subset for a validity test of XML 1.0 VC `Entity Declared` (P68).
- **Important symbols/config**:
  - `<!ENTITY ge1 "abcdef">` declares general entity `ge1`.
  - `<!ELEMENT a EMPTY>` declares element `a`.
  - `<!ATTLIST a attr1 CDATA "&ge1;">` uses `ge1` inside an attribute default value.
- **Dependencies**: Referenced by `ibm68v01.xml` via `SYSTEM "ibm68v01.dtd"`.
- **Integration role**: Provides declarations that the XML parser/validator must load and check for entity-declaration correctness.
- **Risks**:
  - If external DTD loading is disabled, the test cannot validate intended behavior.
  - Mishandling entity refs in default attribute values can cause false invalid/valid outcomes.
- **Study notes**: This file tests declaration correctness even when defaulted attribute is not used by instance data (or overridden).

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P68/ibm68v01.xml`

- **Purpose**: Valid XML instance using external DTD; exercises P68 with a concrete document.
- **Important symbols/config**:
  - `<!DOCTYPE root SYSTEM "ibm68v01.dtd" [ ... ]>` mixes external subset plus internal element declaration for `root`.
  - `root` content model: `(#PCDATA|a)*`.
  - Instance uses `<a attr1="xyz"/>`, so explicit value overrides any DTD default.
- **Dependencies**: Requires `ibm68v01.dtd`; requires validator behavior that reads DTD declarations.
- **Integration role**: Positive conformance sample in Qt’s bundled XML test suite data.
- **Risks**:
  - Non-validating mode may parse but not assert VC behavior.
  - Test harness differences around DTD handling can mask conformance issues.
- **Study notes**: Useful contrast case: entity appears in DTD attribute default, but runtime attribute value is explicit (`xyz`), so focus is declaration legality, not default application.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P68/ibm68v02.ent`

- **Purpose**: External parameter-entity payload containing declarations used by another XML test.
- **Important symbols/config**:
  - Repeats declaration pattern from `v01`: `ge1`, element `a`, and `attr1` default referencing `&ge1;`.
- **Dependencies**: Included through parameter entity `%pe1;` from `ibm68v02.xml`.
- **Integration role**: Tests that declarations imported via PE still satisfy `Entity Declared`.
- **Risks**:
  - Parser PE expansion differences can affect whether declarations become visible.
  - External entity resolution policy may block file load.
- **Study notes**: Demonstrates indirection path (PE include) rather than direct external subset file reference in DOCTYPE `SYSTEM`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P68/ibm68v02.xml`

- **Purpose**: Valid XML test where relevant declarations arrive via external parameter entity.
- **Important symbols/config**:
  - `standalone='no'` aligns with reliance on external declarations.
  - Internal subset declares `%pe1` as `SYSTEM "ibm68v02.ent"` then expands `%pe1;`.
  - `root` model is `(#PCDATA)*`; no `a` element instance appears.
- **Dependencies**: Requires `ibm68v02.ent`; requires PE expansion and DTD processing.
- **Integration role**: Complements `v01` by verifying same VC under PE-based declaration import path.
- **Risks**:
  - If external entity loading is off (security or parser flags), validity expectations diverge.
  - Some parsers treat non-validating mode differently for external subset/PE reading.
- **Study notes**: Pair with `v01` to isolate one variable: declaration transport mechanism (direct DTD vs `%pe1` include).
