# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/errata-2e/testcases.dtd

Source group: `group-015381-cf2048863d2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `E14.dtd`
- **Purpose:** Defines a deliberately mis-nested parameter-entity expansion inside an `ATTLIST` declaration (Errata E14).
- **Important symbols/config:** `%e` expands to `bar CDATA #IMPLIED>`; then used in `<!ATTLIST foo %e;` causing declaration-boundary confusion.
- **Dependencies:** Consumed by `E14.xml` as external DTD.
- **Integration role:** Negative DTD-grammar test for qxmlstream/XML conformance harness.
- **Risks:** Parsers may treat this as fatal WF error vs validity error (noted by suite description); behavior can differ by validation mode.
- **Study notes:** Focus on PE expansion timing and whether parser reports this under validity/error buckets.

### `E14.xml`
- **Purpose:** Minimal instance that triggers parsing of `E14.dtd`.
- **Important symbols/config:** `<!DOCTYPE foo SYSTEM "E14.dtd">`.
- **Dependencies:** External DTD `E14.dtd`.
- **Integration role:** Entry point test document for Errata E14.
- **Risks:** Outcome depends on whether external subset is read and parser strictness.
- **Study notes:** Instance body is trivial; all signal comes from DTD parsing path.

### `E15a.xml`
- **Purpose:** Tests that `EMPTY` content cannot include an entity reference.
- **Important symbols/config:** `<!ELEMENT foo EMPTY>`, entity `empty` with empty replacement, usage `<foo>&empty;</foo>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Invalid test for Errata E15 content-model clarifications.
- **Risks:** Some implementations may incorrectly allow zero-length entity in `EMPTY`.
- **Study notes:** Key distinction is syntactic presence of reference, not replacement length.

### `E15b.xml`
- **Purpose:** Tests comment inside `EMPTY` element content.
- **Important symbols/config:** `<!ELEMENT foo EMPTY>` with `<foo><!-- comment --></foo>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Invalid E15 case.
- **Risks:** Parsers that ignore comment placement constraints in content models may pass incorrectly.
- **Study notes:** Comments are not element content in `EMPTY` model.

### `E15c.xml`
- **Purpose:** Tests processing instruction inside `EMPTY` content.
- **Important symbols/config:** `<foo><?pi xxx?></foo>` against `<!ELEMENT foo EMPTY>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Invalid E15 case.
- **Risks:** Similar to comments; non-validating behavior may vary.
- **Study notes:** PI allowed between markup in document, but not as element content for `EMPTY`.

### `E15d.xml`
- **Purpose:** Tests whitespace text node inside `EMPTY`.
- **Important symbols/config:** `<foo> </foo>` with `<!ELEMENT foo EMPTY>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Invalid E15 case.
- **Risks:** Parsers that collapse/discard whitespace too early may miss validity error.
- **Study notes:** Even single space violates `EMPTY`.

### `E15e.xml`
- **Purpose:** Validates that element-content model may contain an entity reference whose replacement is whitespace.
- **Important symbols/config:** `<!ELEMENT foo (foo*)>`, `<!ENTITY space " ">`, usage between child `foo` elements.
- **Dependencies:** Internal subset entity expansion.
- **Integration role:** Valid E15 positive counterpart.
- **Risks:** Incorrect distinction between literal whitespace vs entity-derived whitespace.
- **Study notes:** This case must pass though similar char-ref cases fail.

### `E15f.xml`
- **Purpose:** Similar to E15e, but whitespace comes from char ref in entity literal.
- **Important symbols/config:** `<!ENTITY space "&#32;">`, then `&space;`.
- **Dependencies:** Internal entity + char-ref normalization.
- **Integration role:** Valid E15 case.
- **Risks:** Parser may treat this like direct character reference in content (which would be invalid here).
- **Study notes:** Tests replacement-text semantics after entity declaration processing.

### `E15g.xml`
- **Purpose:** Ensures direct character reference to whitespace is not allowed in pure element content `(foo*)`.
- **Important symbols/config:** `<foo><foo/>&#32;<foo/></foo>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Invalid E15 case.
- **Risks:** Implementations that normalize before validation may accidentally accept.
- **Study notes:** Contrasts with E15e/f to verify nuanced rules.

### `E15h.xml`
- **Purpose:** Ensures entity that expands to literal text `&#32;` (not actual space char) is invalid in element content.
- **Important symbols/config:** `<!ENTITY space "&#38;#32;">` then `&space;`.
- **Dependencies:** Entity replacement and escaping behavior.
- **Integration role:** Invalid E15 edge case.
- **Risks:** Double-expansion bugs could incorrectly convert into allowed whitespace.
- **Study notes:** Critical for “included in literal” vs runtime replacement interpretation.

### `E15i.xml`
- **Purpose:** Validates comments are allowed in element-content model `(foo*)`.
- **Important symbols/config:** `<foo><foo/><!-- comment --><foo/></foo>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Valid E15 case.
- **Risks:** Over-strict validators may reject markup separators.
- **Study notes:** Distinguishes `EMPTY` restrictions from non-empty element-content models.

### `E15j.xml`
- **Purpose:** Validates PI allowed in element-content model `(foo*)`.
- **Important symbols/config:** `<foo><foo/><?pi xxx?><foo/></foo>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Valid E15 case.
- **Risks:** Similar to E15i.
- **Study notes:** Confirms PI/comment handling symmetry in this context.

### `E15k.xml`
- **Purpose:** Confirms comments allowed in mixed content.
- **Important symbols/config:** `<!ELEMENT foo (PCDATA|foo)*>`.
- **Dependencies:** Internal subset only.
- **Integration role:** Valid E15 mixed-content case.
- **Risks:** Low; mostly regression guard.
- **Study notes:** Mixed-content baseline behavior.

### `E15l.xml`
- **Purpose:** Confirms PI allowed in mixed content.
- **Important symbols/config:** Same mixed model, PI between child elements.
- **Dependencies:** Internal subset only.
- **Integration role:** Valid E15 mixed-content case.
- **Risks:** Low; parser event handling consistency check.
- **Study notes:** Pairs with E15k.

### `E18-ent`
- **Purpose:** External text payload used to verify base-URI resolution across nested external PE expansion.
- **Important symbols/config:** Raw string `entity from main dir, right!`.
- **Dependencies:** Referenced indirectly from `E18.xml` via PE chain.
- **Integration role:** Expected entity content in E18 output comparison.
- **Risks:** Relative path/base URI mishandling breaks lookup.
- **Study notes:** File name has no extension; resolution behavior is intentional.

### `E18.xml`
- **Purpose:** Tests that system identifiers inside externally sourced declarations resolve against correct base URI.
- **Important symbols/config:** External `%pe` from `subdir1/E18-pe`; then `%intpe;`; instance uses `&ent;`.
- **Dependencies:** `subdir1/E18-pe` and further referenced resources including `E18-ent`.
- **Integration role:** Valid E18 test with expected canonical output.
- **Risks:** Entity loader base-URI bugs, especially with nested external parameter entities.
- **Study notes:** This is a path-resolution and declaration-origin test, not content-model test.

### `E19.dtd`
- **Purpose:** Tests “included in literal” rules for PE/char refs vs bypassed general entities.
- **Important symbols/config:** `%pe` = `hello`; `ent` contains `%pe; &#33; &forward;`; `forward` declared later.
- **Dependencies:** Used by `E19.xml`.
- **Integration role:** Core DTD for E19 validity behavior.
- **Risks:** If parser eagerly expands `&forward;` at declaration time, false error occurs.
- **Study notes:** Declaration-order handling is the heart of this case.

### `E19.xml`
- **Purpose:** Instance that exercises `E19.dtd` expansion semantics.
- **Important symbols/config:** `<foo>&ent;</foo>`.
- **Dependencies:** External DTD `E19.dtd`.
- **Integration role:** Valid E19 test with output check.
- **Risks:** Requires entity expansion behavior aligned with spec nuances.
- **Study notes:** Simple document; all complexity is in DTD processing.

### `E20.xml`
- **Purpose:** Validity test for `NMTOKENS` normalization/separation rules.
- **Important symbols/config:** `bar NMTOKENS`; attribute value `"abc&#9;xyz"`.
- **Dependencies:** Internal DTD only.
- **Integration role:** Invalid E20 case.
- **Risks:** Parser may normalize tab to space and incorrectly accept as separated token list.
- **Study notes:** Errata expects tokens separated by actual space after normalization constraints.

### `E22.xml`
- **Purpose:** Tests UTF-8 BOM acceptance at start of entity/document.
- **Important symbols/config:** Leading BOM before XML declaration.
- **Dependencies:** Internal subset only.
- **Integration role:** Valid E22 case.
- **Risks:** BOM handling differences across readers/byte streams.
- **Study notes:** Useful for codec-front-end coverage in qxmlstream.

### `E24.xml`
- **Purpose:** Tests legal `]]>`-adjacent greater-than representation using entity/char-ref.
- **Important symbols/config:** Entity `gt` as `">"`; text uses `]]&gt;` and `]]&#62;`.
- **Dependencies:** Internal entity declaration.
- **Integration role:** Valid E24 lexical edge case.
- **Risks:** Tokenizer may over-trigger CDATA close pattern checks in normal character data.
- **Study notes:** Ensures scanner distinguishes markup delimiters from escaped forms.

### `E27.xml`
- **Purpose:** Not-well-formed UTF-8 irregular sequence test.
- **Important symbols/config:** Contains replacement-like invalid byte sequence in content (`������` as shown).
- **Dependencies:** Encoding validation path.
- **Integration role:** `not-wf` E27 case.
- **Risks:** If file got transcoded by tooling, intended invalid bytes may be lost.
- **Study notes:** Must verify raw bytes in repository if failures are inconsistent.

### `E29.xml`
- **Purpose:** Tests acceptance of 3-letter `xml:lang` codes.
- **Important symbols/config:** `xml:lang` declared as `NMTOKEN`; values `nds`, `art-lojban`.
- **Dependencies:** Internal DTD.
- **Integration role:** Valid E29 case.
- **Risks:** Parser/application layers may enforce outdated RFC constraints.
- **Study notes:** Primarily standards-update regression test.

### `E2a.xml`
- **Purpose:** Invalid test for duplicate token in enumerated attribute type.
- **Important symbols/config:** `bar (one|one)`.
- **Dependencies:** Internal DTD only.
- **Integration role:** E2 negative syntax/validity check.
- **Risks:** Non-validating parsers may not surface this.
- **Study notes:** Baseline grammar strictness test.

### `E2b.xml`
- **Purpose:** Invalid test for duplicate token in `NOTATION` attribute enumeration.
- **Important symbols/config:** `<!ATTLIST foo bar NOTATION (one|one) #IMPLIED>`.
- **Dependencies:** Declared notation `one`.
- **Integration role:** E2 negative notation-attr case.
- **Risks:** Similar to E2a; notation-specific code path coverage.
- **Study notes:** Confirms duplicate detection also for NOTATION types.

### `E34.xml`
- **Purpose:** Tests non-deterministic content model error detection even if unused.
- **Important symbols/config:** `<!ELEMENT bar (foo|foo)>`.
- **Dependencies:** Internal DTD only.
- **Integration role:** TYPE `error` E34 case.
- **Risks:** Lazy validators may skip checking unused element declarations.
- **Study notes:** DTD compilation completeness test.

### `E36.dtd`
- **Purpose:** External ATTLIST declaration used for standalone normalization test.
- **Important symbols/config:** `bar NMTOKENS #IMPLIED`.
- **Dependencies:** Loaded by `E36.xml`.
- **Integration role:** Supports Errata E36.
- **Risks:** External subset loading policy affects result.
- **Study notes:** Pairs with internal attribute containing newline.

### `E36.xml`
- **Purpose:** Tests standalone document with external ATTLIST where normalization outcome should be unchanged.
- **Important symbols/config:** `standalone="yes"`, external DTD, attribute value with line break.
- **Dependencies:** `E36.dtd`.
- **Integration role:** Valid E36 case.
- **Risks:** Incorrect standalone constraint implementation may reject.
- **Study notes:** Compare normalization with/without external declaration.

### `E38.ent`
- **Purpose:** External parsed entity declared as XML 1.1.
- **Important symbols/config:** `<?xml version="1.1" encoding="utf-8"?>`.
- **Dependencies:** Referenced by `E38.xml`.
- **Integration role:** Triggers version-mismatch WF failure.
- **Risks:** Entity reader may ignore text declaration version.
- **Study notes:** Cross-version entity compatibility guard.

### `E38.xml`
- **Purpose:** XML 1.0 doc referencing XML 1.1 external general entity.
- **Important symbols/config:** `<!ENTITY e SYSTEM "E38.ent">`, `<foo>&e;</foo>`.
- **Dependencies:** `E38.ent`.
- **Integration role:** `not-wf` E38 case.
- **Risks:** Parsers with permissive version handling may accept incorrectly.
- **Study notes:** Version negotiation behavior is key.

### `E41.xml`
- **Purpose:** Tests that empty `xml:lang` value is allowed.
- **Important symbols/config:** `xml:lang CDATA #IMPLIED`, instance `xml:lang=""`.
- **Dependencies:** Internal DTD.
- **Integration role:** Valid E41 case.
- **Risks:** App-layer validators might reject empty values despite XML-level validity.
- **Study notes:** Distinguish XML validity from language-tag policy.

### `E48.xml`
- **Purpose:** Confirms `ANY` content model accepts character data.
- **Important symbols/config:** `<!ELEMENT foo ANY>`, content `hello`.
- **Dependencies:** Internal DTD.
- **Integration role:** Valid E48 baseline.
- **Risks:** Low; sanity check.
- **Study notes:** Good control case for validator behavior.

### `E50.xml`
- **Purpose:** XML 1.1 line-end normalization test in non-ASCII encoding context.
- **Important symbols/config:** `version="1.1" encoding="iso-8859-1"` and odd separator in start tag (`foo�bar` as displayed).
- **Dependencies:** Encoding/line-end handling pipeline.
- **Integration role:** Valid E50 case per manifest note.
- **Risks:** Text rendering may obscure actual byte intended (likely NEL-related); file corruption/normalization by editors can invalidate test intent.
- **Study notes:** Requires byte-level inspection when debugging failures.

### `E55.xml`
- **Purpose:** Tests that unparsed entity reference inside entity value is an error category (not outright forbidden declaration), unless referenced.
- **Important symbols/config:** `<!ENTITY e "an &unparsed; entity">` with `unparsed` declared `NDATA gif`.
- **Dependencies:** Notation declaration and unparsed entity declaration.
- **Integration role:** TYPE `error` E55 case.
- **Risks:** Parser may escalate to fatal or silently ignore depending on validation/reporting mode.
- **Study notes:** This is about error classification/reportability.

### `E57.xml`
- **Purpose:** Tests invalid `xml:space` value handling.
- **Important symbols/config:** `xml:space="discard-all-but-the-first-three-spaces"`.
- **Dependencies:** None beyond namespace-reserved attr semantics.
- **Integration role:** TYPE `error` E57 case.
- **Risks:** Non-validating parsers may not report this constraint.
- **Study notes:** Legal values are only `default`/`preserve`.

### `E60.ent`
- **Purpose:** External parameter-entity payload containing conditional sections.
- **Important symbols/config:** `<![INCLUDE[...]]>` with `ATTLIST` plus `<![IGNORE[...]]>`.
- **Dependencies:** Included through `%e;` in `E60.xml`.
- **Integration role:** Content for E60 conditional-section placement test.
- **Risks:** Conditional-section parsing in PE context is a known edge case.
- **Study notes:** Verifies that external PE referenced from internal subset may legally contain these sections.

### `E60.xml`
- **Purpose:** Tests acceptance of conditional sections in external PE referenced by internal subset.
- **Important symbols/config:** `%e SYSTEM "E60.ent"` then `%e;`.
- **Dependencies:** `E60.ent`.
- **Integration role:** Valid E60 case.
- **Risks:** If parser restricts conditional sections to external subset only, false rejection.
- **Study notes:** DTD inclusion context rules are central.

### `E61.xml`
- **Purpose:** Tests fatal mismatch between declared encoding and actual initial byte stream compatibility.
- **Important symbols/config:** Declares `encoding="UTF-16"` with ASCII-visible declaration text.
- **Dependencies:** Encoding auto-detection/verification logic.
- **Integration role:** `not-wf` E61 case.
- **Risks:** Reader heuristics may mask error if BOM/probing behavior differs.
- **Study notes:** Ensure parser checks encoding declaration consistency with transport bytes.

### `E9a.xml`
- **Purpose:** Valid case where unused default for `ENTITY` attribute need only be syntactically correct.
- **Important symbols/config:** Default `"undeclared"` on `bar ENTITY`, instance supplies `bar="declared"` where `declared` exists.
- **Dependencies:** Notation/entity declarations in DTD.
- **Integration role:** Valid E9a case.
- **Risks:** Over-eager validation might wrongly require default target to be declared even when unused.
- **Study notes:** Highlights “unused default” rule boundary.

### `E9b.xml`
- **Purpose:** Invalid case where attribute default itself is syntactically invalid.
- **Important symbols/config:** `bar ENTITY "7"` default is illegal entity name form.
- **Dependencies:** Same declaration context as E9a.
- **Integration role:** Invalid E9b case.
- **Risks:** Parsers may skip checking defaults if attribute not used.
- **Study notes:** Ensures declaration-time syntax validation.

### `errata2e.xml`
- **Purpose:** Manifest of Errata 2e test cases with expected outcomes and metadata.
- **Important symbols/config:** `<TEST>` entries include `ID`, `URI`, `TYPE`, optional `ENTITIES`, `OUTPUT`, `VERSION`.
- **Dependencies:** `testcases.dtd` schema; referenced sample files and optional expected outputs.
- **Integration role:** Primary driver list used by harness to classify pass/fail expectations.
- **Risks:** Any mismatch between declared `TYPE` and harness interpretation causes false results; comments note intentionally untestable errata.
- **Study notes:** Best single source for intent of each `E*.xml` file.

### `testcases.dtd`
- **Purpose:** Defines metadata grammar for XML conformance test manifests.
- **Important symbols/config:** `TESTSUITE`, `TESTCASES`, `TEST`; `TYPE` enum (`valid|invalid|not-wf|error`); `ENTITIES` policy flags.
- **Dependencies:** Used by `xmlconf.xml` and per-suite manifests like `errata2e.xml`.
- **Integration role:** Contract between test data and runner/parser tooling.
- **Risks:** Legacy assumptions (IE5 note, historical semantics) may diverge from modern harness behavior.
- **Study notes:** Critical to interpret expected parser obligations by test type.

### `xmlconf.xml`
- **Purpose:** Top-level suite aggregator for this errata set.
- **Important symbols/config:** DOCTYPE to `testcases.dtd`; external entity `eduni-errata2e` includes `errata2e.xml`; root `TESTSUITE`.
- **Dependencies:** `testcases.dtd`, `errata2e.xml`, and by transitive closure all referenced tests.
- **Integration role:** Entry document for loading the entire Richard Tobin errata-2e profile.
- **Risks:** Requires external entity processing enabled for manifest inclusion.
- **Study notes:** Integration pivot file; if this fails, entire subgroup is invisible to runner.

