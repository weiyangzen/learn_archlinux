### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P69/ibm69v01.dtd`
- **Purpose**: External DTD fragment for a valid P69 (`VC: Entity Declared`) case using both general entity and parameter entity references.
- **Important symbols/config**:
  - `<!ENTITY ge1 "abcdef">` declares a general entity.
  - `<!ELEMENT a EMPTY>` and `<!ATTLIST a attr1 CDATA "&ge1;">` define element `a` and a default attribute value containing an entity reference.
  - `%pe1;` invokes a parameter entity expected to be declared elsewhere.
- **Dependencies**: Requires `%pe1` declaration from the XML document’s internal subset (`ibm69v01.xml`).
- **Integration role**: Exercises cross-subset entity declaration handling when parsing DTD declarations used by qxmlstream conformance tests.
- **Risks**: Parsers with strict/incorrect PE scope or declaration-order handling can reject this even though test is marked valid.
- **Study notes**: Focus on how the parser resolves `%pe1` when referenced in external subset but declared in internal subset.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P69/ibm69v01.xml`
- **Purpose**: Main valid XML test document for P69 with `standalone="no"` and mixed internal/external DTD usage.
- **Important symbols/config**:
  - DOCTYPE references `SYSTEM "ibm69v01.dtd"`.
  - Internal subset declares `%pe1` as a comment and expands it.
  - Defines `root` content model `(#PCDATA|a)*`; instance uses `<a attr1="xyz"/>`.
- **Dependencies**: Depends on `ibm69v01.dtd`; DTD in turn depends on `%pe1` declared internally here.
- **Integration role**: Valid corpus input to verify entity-declared VC behavior in qxmlstream test harness.
- **Risks**: If external DTD loading is disabled, behavior may differ from intended conformance path.
- **Study notes**: Attribute default from DTD (`"&ge1;"`) is present but overridden in instance (`"xyz"`), so this case is mainly about declaration validity, not default-value application.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P69/ibm69v02.ent`
- **Purpose**: External parameter-entity file used to test P69 validity through an external PE boundary.
- **Important symbols/config**:
  - Declares `ge1`, element `a`, and `a@attr1` default using `&ge1;`.
  - Declares `%epe1` as comment text, then expands `%epe1;`.
- **Dependencies**: Loaded as external PE via `%pe1 SYSTEM "ibm69v02.ent"` from `ibm69v02.xml`.
- **Integration role**: Moves declarations into an external PE to test entity declaration/expansion in that context.
- **Risks**: External PE fetch/parse issues or PE recursion/ordering bugs can cause false failures.
- **Study notes**: Compare with `ibm69v01.dtd`: same core declarations, but packaged as an external parameter entity instead of a direct external subset file.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P69/ibm69v02.xml`
- **Purpose**: Valid P69 test where the DTD declarations are pulled in through an external parameter entity file.
- **Important symbols/config**:
  - Internal DOCTYPE subset defines `root (#PCDATA)*`.
  - Declares `%pe1 SYSTEM "ibm69v02.ent"` and expands `%pe1;`.
  - `standalone='no'` aligns with external declaration usage.
- **Dependencies**: Requires `ibm69v02.ent` for full DTD declarations.
- **Integration role**: Companion to `ibm69v01.xml`; validates parser behavior for PE declarations in external parameter entities.
- **Risks**: Non-resolving external entities or security-restricted parsers may not execute the intended conformance path.
- **Study notes**: This variant isolates PE-in-external-entity handling, while document content stays minimal to keep failure attribution focused on DTD/entity processing.
