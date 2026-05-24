# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/errata-3e/testcases.dtd

Source group: `group-015389-255baa74ff82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `E05a.xml`
- **Purpose:** Validates erratum E05: CDATA sections are legal inside **mixed content** models.
- **Important symbols/config:** `<!ELEMENT foo (#PCDATA|foo)*>` and embedded `<![CDATA[...]]>` in `<foo>`.
- **Dependencies:** XML 1.0 DTD content-model parsing; CDATA tokenization in element content.
- **Integration role:** Positive conformance sample for validating/nonvalidating parsers in this suite.
- **Risks:** Parsers that incorrectly restrict CDATA to element-only contexts may reject valid input.
- **Study notes:** Useful for checking that lexical CDATA handling is independent from content model type.

### `E05b.xml`
- **Purpose:** Validates E05 for `ANY` content: CDATA, comments, and processing instructions are all allowed.
- **Important symbols/config:** `<!ELEMENT foo ANY>`, `<![CDATA[...]]>`, `<!-- ... -->`, `<?processing instruction?>`.
- **Dependencies:** Correct scanner handling of markup constructs in element content.
- **Integration role:** Broader positive case than E05a; ensures parser accepts all three constructs together.
- **Risks:** Overzealous validators may mis-handle PI/comment placement in `ANY`.
- **Study notes:** Good stress case for mixed token stream inside one element.

### `E06a.xml`
- **Purpose:** Invalid test for E06: default `IDREF` must match `Name`; default `"34"` is syntactically wrong.
- **Important symbols/config:** `<!ATTLIST foo a IDREF "34">`.
- **Dependencies:** DTD attribute-default validity checks at declaration time (or equivalent validation phase).
- **Integration role:** Negative conformance for attribute default lexical constraints.
- **Risks:** Parser may incorrectly defer/skip checking invalid defaults.
- **Study notes:** Instance sets `a="g0034"` explicitly; invalidity comes from DTD default declaration itself.

### `E06b.xml`
- **Purpose:** Invalid E06 case: default `ENTITY` value must be `Name`; `"34"` is invalid.
- **Important symbols/config:** `<!ATTLIST foo a ENTITY "34">`, plus unparsed entity/notation declarations.
- **Dependencies:** ENTITY-typed attribute rules, notation/entity declaration machinery.
- **Integration role:** Negative test for DTD default lexical form, not entity existence resolution.
- **Risks:** Implementations may only verify when default is used, missing declaration-level invalidity.
- **Study notes:** Document provides explicit `a="ent"` but DTD default still violates syntax.

### `E06c.xml`
- **Purpose:** Invalid E06 case: `IDREFS` default must match `Names`; `"34"` invalid.
- **Important symbols/config:** `<!ATTLIST foo a IDREFS "34">`.
- **Dependencies:** Token-list lexical validation for `Names`.
- **Integration role:** Ensures plural reference types are checked like singular counterparts.
- **Risks:** Parser may treat default as plain CDATA and miss `Names` grammar.
- **Study notes:** Similar pattern to E06a, but multi-token attribute type.

### `E06d.xml`
- **Purpose:** Invalid E06 case: `ENTITIES` default must match `Names`; `"34"` invalid.
- **Important symbols/config:** `<!ATTLIST foo a ENTITIES "34">` with unparsed entity declarations present.
- **Dependencies:** ENTITIES lexical grammar and DTD validation logic.
- **Integration role:** Completes coverage for entity-list typed defaults.
- **Risks:** Confusion between lexical validity and semantic declaration lookup.
- **Study notes:** Even with valid runtime value `a="ent"`, DTD default makes document invalid.

### `E06e.xml`
- **Purpose:** Invalid E06 case: `NMTOKEN` default must satisfy `Nmtoken`; `"34+"` is invalid here.
- **Important symbols/config:** `<!ATTLIST foo a NMTOKEN "34+">`.
- **Dependencies:** `Nmtoken` grammar enforcement for default literals.
- **Integration role:** Tests token-class lexical checks beyond name/reference types.
- **Risks:** Parsers that accept punctuation too broadly in NMTOKEN defaults.
- **Study notes:** Instance overrides with `a="34"`; declaration default is still the failing point.

### `E06f.xml`
- **Purpose:** Invalid E06 case: `NMTOKENS` default must satisfy `Nmtokens`; `"34+"` invalid tokenization.
- **Important symbols/config:** `<!ATTLIST foo a NMTOKENS "34+">`.
- **Dependencies:** List-of-NMTOKEN parsing for defaults.
- **Integration role:** Pair to E06e for plural form behavior.
- **Risks:** Implementations may skip validation for non-used defaults.
- **Study notes:** Confirms consistency between singular/plural token attribute types.

### `E06g.xml`
- **Purpose:** Invalid E06 case: `NOTATION` default must be one of the declared enumeration values.
- **Important symbols/config:** `<!ATTLIST foo a NOTATION (not) "not2">` with both notations declared.
- **Dependencies:** NOTATION attribute enumeration consistency checks.
- **Integration role:** Distinguishes “declared notation exists” from “allowed by this attribute enumeration”.
- **Risks:** Parser may incorrectly accept default if notation is declared globally.
- **Study notes:** Subtle but important: `not2` is declared yet still illegal as default for this attribute.

### `E06h.xml`
- **Purpose:** Invalid E06 case: enumerated attribute default must be in `(one|two|three)`; default `"four"` invalid.
- **Important symbols/config:** `<!ATTLIST foo a (one|two|three) "four">`.
- **Dependencies:** Enumeration default membership validation.
- **Integration role:** Generic enumerated-attribute counterpart to NOTATION-specific E06g.
- **Risks:** Weak DTD validators may only check instance values, not defaults.
- **Study notes:** Instance uses legal value `one`; invalidity remains in declaration.

### `E06i.xml`
- **Purpose:** Valid E06 nuance: non-syntactic validity issues in defaults matter only when default is actually used.
- **Important symbols/config:** Defaults `ref="undef"` (`IDREF`) and `ent="undef"` (`ENTITY`) are invalid semantically, but instance overrides with valid explicit values.
- **Dependencies:** Correct distinction between defaulted vs explicitly specified attributes.
- **Integration role:** Guards against over-reporting validity errors for unused defaults.
- **Risks:** Overeager validators may flag undeclared/defaulted references even when not applied.
- **Study notes:** Critical behavioral edge-case for conformance and interoperability.

### `E12.xml`
- **Purpose:** `not-wf` test for E12: attribute defaults must not contain references to **external** entities.
- **Important symbols/config:** External general entity `ent` and default `a CDATA "contains &ent; reference"`.
- **Dependencies:** Well-formedness constraints around entity references in attribute default values.
- **Integration role:** Ensures parser can classify this as well-formedness failure (not merely validity).
- **Risks:** Misclassification as validity-only error; improper entity expansion policy in DTD context.
- **Study notes:** Instance sets `a` explicitly, but WFC is violated by the declaration itself.

### `E13.xml`
- **Purpose:** Invalid (not not-wf) test: with an internal parameter entity in DTD, undeclared entity use can downgrade to validity error context.
- **Important symbols/config:** `%pe;` expands to declare `ent1`; document uses undeclared `&ent2;`.
- **Dependencies:** DTD parsing mode, parameter-entity expansion, error classification logic.
- **Integration role:** Exercises subtle boundary between WF and validity diagnostics from errata E13.
- **Risks:** Parser may still report WF fatal error instead of validity error per erratum intent.
- **Study notes:** This is mainly about **error class semantics**, not successful entity resolution.

### `errata3e.xml`
- **Purpose:** Manifest of errata-3e test cases and expected outcomes.
- **Important symbols/config:** `<TEST>` entries with `RECOMMENDATION`, `SECTIONS`, `URI`, `ID`, `TYPE` (`valid|invalid|not-wf`).
- **Dependencies:** `testcases.dtd` schema for structure/attributes.
- **Integration role:** Central index mapping each XML sample to expected conformance category.
- **Risks:** Harnesses that ignore `TYPE` semantics may misjudge pass/fail criteria.
- **Study notes:** Explicitly documents scope (XML 1.0 3rd-edition errata) and links to XML 1.1 relation.

### `testcases.dtd`
- **Purpose:** Defines the metadata schema for XML conformance test catalogs.
- **Important symbols/config:** Elements `TESTSUITE`, `TESTCASES`, `TEST`, `EM`, `B`; `TEST` attributes like `TYPE`, `URI`, `ID`, `ENTITIES`, `SECTIONS`, `OUTPUT/OUTPUT3`.
- **Dependencies:** Standard DTD validation; consumers that interpret test metadata semantics.
- **Integration role:** Contract for all suite manifests (`xmlconf.xml`, `errata3e.xml`), enabling automated parsing.
- **Risks:** Some semantics (e.g., `ENTITIES`, canonical output expectations) require harness support beyond XML parsing.
- **Study notes:** Comments are informative and important: they define expected parser obligations per `TYPE`.

### `xmlconf.xml`
- **Purpose:** Top-level suite wrapper that assembles the errata-3e testcase set.
- **Important symbols/config:** DOCTYPE `TESTSUITE SYSTEM "testcases.dtd"` and entity include `<!ENTITY eduni-errata3e SYSTEM "errata3e.xml">`.
- **Dependencies:** `testcases.dtd` and external entity file `errata3e.xml`.
- **Integration role:** Entry document a harness loads to discover the full test set.
- **Risks:** External entity resolution must be enabled/controlled; secure parser settings may block includes.
- **Study notes:** Acts as composition glue rather than test logic; useful first file for suite ingestion.

