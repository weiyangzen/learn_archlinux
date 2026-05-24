# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/valid/required00.xml

Source group: `group-015956-d94f11b89cae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `dtd00.xml`
- **Purpose:** Minimal valid internal DTD test for element declarations.
- **Important symbols/config:** `root EMPTY`, `x (#PCDATA)`, `y (#PCDATA)*`, instance `<root/>`.
- **Dependencies:** None external.
- **Integration role:** Baseline “accept simple DTD grammar” case for `QXmlStream` conformance.
- **Risks/study notes:** Exercises parser acceptance of unused declarations (`x`, `y`) without requiring use in document body.

### `dtd01.xml`
- **Purpose:** Validates parameter-entity declaration syntax and comment handling.
- **Important symbols/config:** `%PE` internal parameter entity; comment containing `%...;` text that must stay inert.
- **Dependencies:** None external.
- **Integration role:** Checks tokenizer does not treat comment text as active PE references.
- **Risks/study notes:** Over-eager parsers may incorrectly scan comment content.

### `dtdtest.dtd`
- **Purpose:** Shared DTD for content-model equivalence tests (optional vs repetition forms).
- **Important symbols/config:** Elements `once`, `twice`, multiple `%once-or-twice-*` and `%once-or-more-*` parameter entities expanding to equivalent grammars.
- **Dependencies:** Used by `optional.xml`.
- **Integration role:** Drives validator behavior on normalized content model parsing.
- **Risks/study notes:** Includes comments with intentionally “bad” examples; parser must ignore comment text and accept only declared forms.

### `element.xml`
- **Purpose:** Valid element-content and mixed-content coverage.
- **Important symbols/config:** `EMPTY`, `(#PCDATA)`, `(#PCDATA)*`, and `(#PCDATA|empty)*`; examples with CDATA, escaped chars, and child elements.
- **Dependencies:** Internal subset only.
- **Integration role:** Confirms legal combinations of text/CDATA/children for each content model.
- **Risks/study notes:** Good reference for subtle distinctions between pure character data vs mixed models.

### `ext01.ent`
- **Purpose:** External parsed entity payload.
- **Important symbols/config:** XML text declaration with UTF-8; multiple top-level elements and text.
- **Dependencies:** Referenced by `ext01.xml`.
- **Integration role:** Tests expansion of external general entities into document content.
- **Risks/study notes:** Comment says content is ASCII despite UTF-8 declaration; parser should still accept.

### `ext01.xml`
- **Purpose:** External entity inclusion test, including empty external entity.
- **Important symbols/config:** `<!ENTITY root SYSTEM "ext01.ent">`, `<!ENTITY null SYSTEM "null.ent">`, body expands both twice.
- **Dependencies:** `ext01.ent`, `null.ent`.
- **Integration role:** Validates repeated expansion, concatenation, and benign empty-entity handling.
- **Risks/study notes:** Requires resolver/file access behavior consistent with test harness.

### `ext02.xml`
- **Purpose:** External entity encoding handling test via UTF-16 resources.
- **Important symbols/config:** Entities `utf16b` and `utf16l` inserted under `<foo>`.
- **Dependencies:** `../invalid/utf16b.xml`, `../invalid/utf16l.xml`.
- **Integration role:** Verifies parser entity loader/decoder path (byte-order/endian variants).
- **Risks/study notes:** Path crosses into `invalid/`; interpretation depends on suite design, so avoid assuming semantic “invalidity” from folder name alone.

### `not-sa01.xml`
- **Purpose:** Non-standalone document case (`standalone='no'`) with external DTD.
- **Important symbols/config:** External subset `sa.dtd`; ignorable/meaningful whitespace around child content.
- **Dependencies:** `sa.dtd`.
- **Integration role:** Checks parser accepts cases disallowed for `standalone='yes'`.
- **Risks/study notes:** Anchors XML standalone constraints around external markup declarations.

### `not-sa02.xml`
- **Purpose:** Non-standalone attribute-normalization/defaulting stress case.
- **Important symbols/config:** External DTD plus internal entity `internal`; many typed attributes with whitespace/entity forms needing normalization.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Confirms acceptance when normalization relies on external declarations.
- **Risks/study notes:** Useful contrast with `sa02.xml`/`sa03.xml` standalone-positive variants.

### `not-sa03.xml`
- **Purpose:** “Almost standalone” negative/edge case marked `standalone='no'`.
- **Important symbols/config:** Explicit pre-normalized values and explicit defaulted attr, but uses external entity refs requiring normalization.
- **Dependencies:** `sa.dtd`.
- **Integration role:** Tests subtle standalone boundary conditions with entity normalization source.
- **Risks/study notes:** Easy place for parser disagreement if standalone rules are incompletely implemented.

### `not-sa04.xml`
- **Purpose:** Non-standalone case with internal redeclarations plus remaining normalization/default impacts.
- **Important symbols/config:** Internal `ATTLIST` and entities override pieces of `sa.dtd`; PI at end.
- **Dependencies:** `sa.dtd`.
- **Integration role:** Validates that `standalone='no'` permits reliance on external declarations even when partially shadowed internally.
- **Risks/study notes:** Also checks parser tolerates trailing PI after root.

### `notation01.dtd`
- **Purpose:** Notation declaration fixture.
- **Important symbols/config:** `<!NOTATION GIF PUBLIC "...">`, `<!ELEMENT test (#PCDATA)>`.
- **Dependencies:** Used by `notation01.xml`.
- **Integration role:** Enables unparsed-entity (`NDATA`) validity checks.
- **Risks/study notes:** PUBLIC identifier parsing and multiline literal handling are core focus.

### `notation01.xml`
- **Purpose:** Valid unparsed external entity declaration usage.
- **Important symbols/config:** `applydsssl` declared `SYSTEM ... NDATA GIF`.
- **Dependencies:** `notation01.dtd` (defines `GIF` notation).
- **Integration role:** Confirms parser/validator supports notation binding rules.
- **Risks/study notes:** Non-validating processors may skip full checks; suite intent is validity conformance.

### `null.ent`
- **Purpose:** Empty external entity resource.
- **Important symbols/config:** Zero-length content.
- **Dependencies:** Used by `ext01.xml`.
- **Integration role:** Ensures empty entity expansion is handled without spurious text/events/errors.
- **Risks/study notes:** Good sentinel for resolver I/O edge cases.

### `optional.xml`
- **Purpose:** Exhaustive instance document for `dtdtest.dtd` optionality/repetition forms.
- **Important symbols/config:** Exercises all `once-or-twice-*` and `once-or-more-*` elements with 1..4 `<e/>`.
- **Dependencies:** `dtdtest.dtd`.
- **Integration role:** Runtime counterpart to DTD equivalence definitions; validates accepted cardinalities.
- **Risks/study notes:** Strong regression target for content-model compiler/parser changes.

### `pe00.dtd`
- **Purpose:** Parameter entity expansion example from XML spec section 4.5.
- **Important symbols/config:** `%pub`, `rights`, `book` with character references and nested entity use.
- **Dependencies:** Used by `pe00.xml`.
- **Integration role:** Validates proper PE/general entity expansion order in DTD declarations.
- **Risks/study notes:** Includes non-ASCII char ref and `%` expansion inside another entity value.

### `pe00.xml`
- **Purpose:** Instance using `&book;` from external DTD.
- **Important symbols/config:** External subset `pe00.dtd`, content `<root>&book;</root>`.
- **Dependencies:** `pe00.dtd`.
- **Integration role:** End-to-end check that declared entity text materializes correctly in document content.
- **Risks/study notes:** Couples entity-expansion correctness across DTD and instance phases.

### `pe01.dtd`
- **Purpose:** Tests that merely declaring an external PE does not force illegal expansion.
- **Important symbols/config:** `%bad-pe SYSTEM "pe01.ent"` plus ordinary element/attlist declarations.
- **Dependencies:** `pe01.ent`, used by `pe01.xml`.
- **Integration role:** Parser should accept doc if `%bad-pe;` is never referenced.
- **Risks/study notes:** Eager-loading parsers may incorrectly fail by parsing `pe01.ent` anyway.

### `pe01.ent`
- **Purpose:** Intentionally non-markup text, illegal as PE replacement for markupdecl context.
- **Important symbols/config:** Plain prose content.
- **Dependencies:** Target of `%bad-pe` in `pe01.dtd`.
- **Integration role:** Negative payload supporting lazy-PE-use behavior test.
- **Risks/study notes:** Should be harmless unless incorrectly expanded.

### `pe01.xml`
- **Purpose:** Document using `pe01.dtd` to verify validity despite unused bad PE.
- **Important symbols/config:** `<root/>` only.
- **Dependencies:** `pe01.dtd` (and transitively `pe01.ent` declaration).
- **Integration role:** Confirms parser behavior around unused external parameter entities.
- **Risks/study notes:** Distinguishes declaration-time vs use-time PE constraints.

### `pe02.xml`
- **Purpose:** Spec Appendix D trick with escaped `%` and injected declaration.
- **Important symbols/config:** `%xx` -> `&#37;zz;`, `%zz` -> literal `<!ENTITY tricky ...>`, then `%xx;` to create `tricky`.
- **Dependencies:** Internal subset only.
- **Integration role:** Tests recursive/indirect PE expansion and character-reference timing in DTD.
- **Risks/study notes:** Classic edge case for entity expansion order bugs.

### `pe03.xml`
- **Purpose:** Spec Appendix D example on escaping ampersands in entity text.
- **Important symbols/config:** General entity `example` containing markup-like text and nested escapes.
- **Dependencies:** Internal subset only.
- **Integration role:** Verifies proper decoding of numeric/entity escapes during replacement text parsing.
- **Risks/study notes:** Sensitive to double-escaping mistakes.

### `required00.xml`
- **Purpose:** Basic required-attribute validity success case.
- **Important symbols/config:** `req CDATA #REQUIRED` and `<root req="foo"/>`.
- **Dependencies:** Internal DTD subset only.
- **Integration role:** Baseline positive for attribute constraint enforcement.
- **Risks/study notes:** Minimal sanity check; useful as control in larger validity batches.

### `sa.dtd`
- **Purpose:** External DTD fixture for standalone and attribute-normalization tests.
- **Important symbols/config:** Element/attribute declarations for typed attrs, internal entities needing normalization, notations, unparsed entities.
- **Dependencies:** Referenced by `sa*.xml` and `not-sa*.xml`.
- **Integration role:** Central shared config that drives standalone=yes/no validity distinctions.
- **Risks/study notes:** Combines many XML 1.0 rules (2.9, 3.3.3, notation/unparsed entities), so parser coverage gaps surface here.

### `sa01.xml`
- **Purpose:** Standalone positive case with all declarations internal.
- **Important symbols/config:** `standalone='yes'`, internal DTD for `root/child`.
- **Dependencies:** None external.
- **Integration role:** Demonstrates whitespace around child is fine when no external DTD dependency exists.
- **Risks/study notes:** Comparator against `not-sa01.xml`.

### `sa02.xml`
- **Purpose:** Standalone positive with complex declarations entirely internal.
- **Important symbols/config:** Internal equivalents of `sa.dtd` declarations plus normalization-heavy attribute values.
- **Dependencies:** None external.
- **Integration role:** Ensures standalone validity even with normalization/default rules when declarations are local.
- **Risks/study notes:** Good parser test for typed attribute normalization in standalone mode.

### `sa03.xml`
- **Purpose:** Standalone positive using external DTD plus internal overrides to avoid external-normalization dependence.
- **Important symbols/config:** External `sa.dtd`; internal `internal`/`number` entities; explicit `token`.
- **Dependencies:** `sa.dtd`.
- **Integration role:** Tests nuanced standalone rule: external subset allowed if required standalone-sensitive declarations are internalized/pre-normalized.
- **Risks/study notes:** Subtle interpretation area; validator rigor matters.

### `sa04.xml`
- **Purpose:** Another standalone positive with selective internal redeclarations and trailing PI.
- **Important symbols/config:** Internal redefinition of `token`/`notation` ATTLIST pieces and entities.
- **Dependencies:** `sa.dtd`.
- **Integration role:** Verifies standalone compliance under partial shadowing of external declarations.
- **Risks/study notes:** Also probes document-structure handling of PI after root element.

### `sa05.xml`
- **Purpose:** Standalone positive using external DTD where surrounding whitespace constraint is respected.
- **Important symbols/config:** Compact `<root><child>...</child></root>` layout to avoid extra whitespace outside declared content model expectations.
- **Dependencies:** `sa.dtd`.
- **Integration role:** Counterexample to non-standalone whitespace-sensitive cases.
- **Risks/study notes:** Useful for confirming parser treatment of element-content whitespace under standalone rules.

### `sgml01.xml`
- **Purpose:** Valid XML case that reuses token names across different enumerations.
- **Important symbols/config:** `final` appears in multiple attribute enumerations.
- **Dependencies:** Internal subset only.
- **Integration role:** Ensures XML parser accepts constructs discouraged in SGML/interoperability guidance.
- **Risks/study notes:** Guards against SGML-biased validator restrictions leaking into XML behavior.

### `v-lang01.xml`
- **Purpose:** Valid `xml:lang` basic language tag case.
- **Important symbols/config:** `xml:lang="en"` with DTD-declared attribute.
- **Dependencies:** Internal subset only.
- **Integration role:** Baseline positive for language tag acceptance.
- **Risks/study notes:** Checks parser doesn’t overconstrain beyond XML rules.

### `v-lang02.xml`
- **Purpose:** Valid `xml:lang` with region subtag.
- **Important symbols/config:** `xml:lang="en-IN"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Tests hyphenated primary-region form acceptance.
- **Risks/study notes:** Case/format handling should remain permissive per historical XML language-id rules.

### `v-lang03.xml`
- **Purpose:** Valid `xml:lang` IANA-style `i-` private/grandfathered form.
- **Important symbols/config:** `xml:lang="i-klingon-whorf"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Covers legacy/extended language tag patterns.
- **Risks/study notes:** Prevents simplistic validator regexes from rejecting uncommon-but-valid tags.

### `v-lang04.xml`
- **Purpose:** Valid `xml:lang` private-use `x-` form.
- **Important symbols/config:** `xml:lang="x-dialect-valleygirl"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Confirms private-use prefixes are accepted.
- **Risks/study notes:** Another guard against over-restrictive language-tag validation.

### `v-lang05.xml`
- **Purpose:** Valid uppercase language code handling.
- **Important symbols/config:** `xml:lang="DE"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Ensures case-insensitive acceptance semantics.
- **Risks/study notes:** Useful for normalization vs strict-casing regressions.

### `v-lang06.xml`
- **Purpose:** Valid uppercase private-use prefix variant.
- **Important symbols/config:** `xml:lang="X-Java"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Final coverage for case handling in private-use tags.
- **Risks/study notes:** Complements `v-lang04.xml`; catches parsers that only allow lowercase `x-`.

