# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/invalid/required02.xml

Source group: `group-015952-9b41a981f8fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attr01.xml`
- **Purpose:** Negative validity case for `ENTITY`-typed attribute value.
- **Symbols/config:** `<!ATTLIST root affiliated ENTITY #REQUIRED>` with instance `affiliated="food"`.
- **Dependencies:** Internal DTD subset only; no matching `<!ENTITY food ...>`.
- **Integration role:** Invalid corpus input for DTD attribute validation.
- **Risks:** Non-validating parsers (or validators skipping ENTITY checks) may accept it.
- **Study notes:** Targets VC “Entity Name / entity declared” for `ENTITY`.

### `attr02.xml`
- **Purpose:** Negative case for `ENTITIES` list containing undeclared entity name.
- **Symbols/config:** `affiliated ENTITIES #REQUIRED`, value `"apple apple food"`, only `apple` declared as unparsed entity.
- **Dependencies:** Internal notation/entity declarations (`fruit`, `apple`).
- **Integration role:** Validates per-token entity declaration checks in ENTITIES lists.
- **Risks:** Parser may only check first token or ignore undeclared tail token.
- **Study notes:** Focus is undeclared `food` in ENTITIES value.

### `attr03.xml`
- **Purpose:** Invalid `NOTATION` attribute value not in declared enumeration.
- **Symbols/config:** `type NOTATION (fruit | vegetable) #REQUIRED`; instance uses `type="candy"`.
- **Dependencies:** `fruit`, `vegetable`, and `candy` notations declared.
- **Integration role:** Tests “Notation Attributes” VC: value must match declaration list.
- **Risks:** Parser may wrongly accept any declared notation, not just enumerated ones.
- **Study notes:** `candy` being declared does not make it legal here.

### `attr04.xml`
- **Purpose:** Invalid `NOTATION` attribute declaration with undeclared notation token.
- **Symbols/config:** `type NOTATION (fruit | vegetable) #REQUIRED`; only `fruit` notation declared.
- **Dependencies:** Internal subset; missing `<!NOTATION vegetable ...>`.
- **Integration role:** Declaration-time validity test for notation attribute definitions.
- **Risks:** Validator might only check runtime value (`fruit`) and miss declaration defect.
- **Study notes:** Tests “all notation names in declaration must be declared”.

### `attr05.xml`
- **Purpose:** Invalid `NMTOKEN` lexical value.
- **Symbols/config:** `token NMTOKEN #REQUIRED`; instance `token="dev@null"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Name-token lexical constraint coverage.
- **Risks:** Loose tokenization may allow illegal punctuation.
- **Study notes:** `@` violates `Nmtoken` production.

### `attr06.xml`
- **Purpose:** Invalid token lexical case (comment says NMTOKENS, declaration is `NMTOKEN`).
- **Symbols/config:** `token NMTOKEN #REQUIRED`; value `"now is the time!?"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Stresses lexical validation and robustness to misleading comments.
- **Risks:** Whitespace/punctuation may be normalized incorrectly instead of rejected.
- **Study notes:** Invalid for `NMTOKEN`; comment/declaration mismatch is itself informative.

### `attr07.xml`
- **Purpose:** Invalid enumerated attribute value outside allowed set.
- **Symbols/config:** `type (fruit | vegetable) "fruit"`; instance `type="money"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Enumeration VC runtime value check.
- **Risks:** Parser may treat enum attributes as plain CDATA.
- **Study notes:** Default is irrelevant once explicit invalid value appears.

### `attr08.xml`
- **Purpose:** Invalid override of `#FIXED` attribute default.
- **Symbols/config:** `xmlns CDATA #FIXED "http://java.sun.com/historical"`; instance uses different URI.
- **Dependencies:** Internal subset only.
- **Integration role:** Fixed-default enforcement test.
- **Risks:** Namespace-like name `xmlns` can trigger special-case behavior in some parsers.
- **Study notes:** Strictly a DTD fixed-value violation.

### `attr09.xml`
- **Purpose:** Invalid “attribute default legal” case for `IDREF` default.
- **Symbols/config:** `value IDREF "42"` default; instance has undeclared `name` attribute.
- **Dependencies:** Internal subset with `identified`/`id` declarations.
- **Integration role:** Default-value lexical legality test (plus extra undeclared-attribute noise).
- **Risks:** Multiple errors may mask primary failure source.
- **Study notes:** `IDREF` default must be `Name`; `"42"` is illegal.

### `attr10.xml`
- **Purpose:** Invalid default for `IDREFS`.
- **Symbols/config:** `value IDREFS "i-am-not-a-number 42"`; second token invalid `Name`.
- **Dependencies:** Internal subset; `identified id ID #REQUIRED`.
- **Integration role:** Multi-token default lexical validation.
- **Risks:** Validator may stop after first valid token and miss later invalid token.
- **Study notes:** Also contains undeclared `name` attribute on `identifier`.

### `attr11.xml`
- **Purpose:** Invalid default for `ENTITY`.
- **Symbols/config:** `value ENTITY "2orldbook"`; starts with digit.
- **Dependencies:** Notation `encyclopaedia`; entities `brittannica` (unparsed), `worldbook` (parsed external).
- **Integration role:** ENTITY default lexical legality test.
- **Risks:** Confusion between declared entities and legal name syntax.
- **Study notes:** Invalid even before checking whether entity exists.

### `attr12.xml`
- **Purpose:** Invalid default list for `ENTITIES`.
- **Symbols/config:** `value ENTITIES "brittannica 2orldbook"`.
- **Dependencies:** Same notation/entity setup as `attr11`.
- **Integration role:** ENTITIES default token-by-token lexical validation.
- **Risks:** Parser may validate only first token.
- **Study notes:** Second token violates `Name` grammar.

### `attr13.xml`
- **Purpose:** Invalid `NMTOKEN` default value.
- **Symbols/config:** `value NMTOKEN "alpha/beta"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Default-value legality at declaration time.
- **Risks:** Slash may be incorrectly tolerated by lax implementations.
- **Study notes:** `NMTOKEN` lexical set excludes `/`.

### `attr14.xml`
- **Purpose:** Invalid `NMTOKENS` default list.
- **Symbols/config:** `value NMTOKENS "alpha beta $gamma"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Multi-token default lexical legality.
- **Risks:** `$` may slip through if parser treats as CDATA-like text.
- **Study notes:** Third token invalidates declaration.

### `attr15.xml`
- **Purpose:** Invalid `NOTATION` default not in enumeration.
- **Symbols/config:** `source NOTATION (brittannica | worldbook) "encarta"`.
- **Dependencies:** Notations `brittannica`, `worldbook` declared.
- **Integration role:** Declaration-time default legality check for NOTATION attrs.
- **Risks:** Runtime instance value (`brittannica`) can hide bad default if not checked.
- **Study notes:** Default must be one of enumerated symbols.

### `attr16.xml`
- **Purpose:** Invalid default for plain enumerated attribute.
- **Symbols/config:** `value (brittannica | worldbook) "encarta"`.
- **Dependencies:** Internal subset only.
- **Integration role:** Enumeration default legality test.
- **Risks:** Validator may defer checks until attribute omitted in instance.
- **Study notes:** Invalid even though instance supplies legal explicit value.

### `dtd01.xml`
- **Purpose:** Invalid mixed-content model syntax.
- **Symbols/config:** `<!ELEMENT y (#PCDATA|x|x)*>` repeats `x`.
- **Dependencies:** Internal subset.
- **Integration role:** DTD grammar validation case.
- **Risks:** Parser may canonicalize alternation and ignore duplicate token defect.
- **Study notes:** Mixed-content alternation names must be unique.

### `dtd02.xml`
- **Purpose:** Invalid unparsed entity declaration missing notation declaration.
- **Symbols/config:** `<!ENTITY Brittannica SYSTEM "... " NDATA Encyclopaedia>` with no `<!NOTATION Encyclopaedia ...>`.
- **Dependencies:** Internal subset.
- **Integration role:** Entity/notation cross-reference validity.
- **Risks:** Parser may accept NDATA blindly.
- **Study notes:** Unparsed entities require declared notation.

### `dtd03.xml`
- **Purpose:** Invalid instance content vs declared sequence.
- **Symbols/config:** Declared `violation (a,a,a,b)`; instance has only two `a` then `b`.
- **Dependencies:** Internal subset element declarations.
- **Integration role:** Classic element-content model enforcement case.
- **Risks:** Non-validating mode will not catch it.
- **Study notes:** Missing one required `a`.

### `dtd06.xml`
- **Purpose:** Invalid reference to undefined parameter entity.
- **Symbols/config:** `%undefined;` in internal subset.
- **Dependencies:** None providing that PE.
- **Integration role:** DTD entity-resolution failure case.
- **Risks:** Parser may downgrade to recoverable warning.
- **Study notes:** Fails before document element validation.

### `el01.xml`
- **Purpose:** Invalid use of undeclared element type.
- **Symbols/config:** Only `root` declared; instance contains `<undeclared/>`.
- **Dependencies:** Internal subset.
- **Integration role:** Element-type declaration completeness test.
- **Risks:** Parsers that don’t validate DTD may pass it.
- **Study notes:** `ANY` on parent does not permit undeclared element names.

### `el02.xml`
- **Purpose:** Invalid non-empty content for `EMPTY` element.
- **Symbols/config:** `<!ELEMENT root EMPTY>` but instance nests `<root/>` inside `<root>`.
- **Dependencies:** Internal subset.
- **Integration role:** EMPTY-content enforcement.
- **Risks:** Tree-building may succeed while validity check omitted.
- **Study notes:** Any child/text under `EMPTY` is invalid.

### `el03.xml`
- **Purpose:** Invalid child element against mixed model.
- **Symbols/config:** `root (#PCDATA|root)*`; instance inserts `<exception>`.
- **Dependencies:** `exception` is declared, but not allowed in `root` model.
- **Integration role:** Distinguishes “declared element” from “allowed here”.
- **Risks:** Parser may conflate declaration existence with content-model acceptance.
- **Study notes:** Content-model membership is context-specific.

### `el04.xml`
- **Purpose:** Invalid duplicate element declaration.
- **Symbols/config:** `<!ELEMENT exception (#PCDATA)>` appears twice.
- **Dependencies:** Internal subset.
- **Integration role:** DTD declaration uniqueness test.
- **Risks:** Last-one-wins behavior would be non-conformant.
- **Study notes:** Element type may be declared only once.

### `el05.xml`
- **Purpose:** Invalid mixed-content declaration with repeated name token.
- **Symbols/config:** `(#PCDATA|repeat-till-done|repeat-till-done)*`.
- **Dependencies:** Internal subset.
- **Integration role:** Mixed-content grammar constraint coverage.
- **Risks:** Duplicate alternative may be ignored silently.
- **Study notes:** Same rule pattern as `dtd01`, different symbol names.

### `el06.xml`
- **Purpose:** Invalid text content inside `EMPTY`, using predefined entity.
- **Symbols/config:** `<!ELEMENT root EMPTY>` with `<root>&amp;</root>`.
- **Dependencies:** Built-in entity expansion.
- **Integration role:** Guards against parser special-casing predefined entities.
- **Risks:** If `&amp;` handling bypasses content-model checks, false pass.
- **Study notes:** Expanded text still counts as character data.

### `empty.xml`
- **Purpose:** Edge invalidity/robustness case around element-only content and empty/space entities/CDATA.
- **Symbols/config:** `foo (a+)`, entities `empty ''` and `space ' '`, interleaved with `<a/>` and CDATA.
- **Dependencies:** Internal subset only.
- **Integration role:** Stress test for validator treatment of entity-expanded and CDATA text in element content.
- **Risks:** Different parsers may classify whitespace/empty expansions differently; potential interoperability variance.
- **Study notes:** Keep this as a “behavioral probe” test, not a simple single-rule failure.

### `id01.xml`
- **Purpose:** Invalid lexical form for `ID` attribute value.
- **Symbols/config:** External DTD (`../valid/sa.dtd`); instance `id="42a"`.
- **Dependencies:** `sa.dtd` defines `attributes` element and `id` type.
- **Integration role:** ID name-production enforcement.
- **Risks:** Without external DTD loading, invalidity is invisible.
- **Study notes:** `ID` must match `Name` (cannot start with digit).

### `id02.xml`
- **Purpose:** Invalid duplicate `ID` value in one document.
- **Symbols/config:** Two `<attributes id="a42"/>`.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Global uniqueness constraint for IDs.
- **Risks:** Incremental parsers may miss cross-element uniqueness.
- **Study notes:** ID uniqueness is document-wide, not per-element.

### `id03.xml`
- **Purpose:** Invalid element type having more than one `ID` attribute declaration.
- **Symbols/config:** Internal subset adds `id2 ID` to `attributes` likely already containing an ID in `sa.dtd`.
- **Dependencies:** External `sa.dtd` + internal subset merge.
- **Integration role:** Composite DTD constraint across external/internal subsets.
- **Risks:** Parser that doesn’t combine subsets correctly may miss this.
- **Study notes:** Rule applies per element type, across all declarations.

### `id04.xml`
- **Purpose:** Invalid default declaration form for `ID` attribute.
- **Symbols/config:** `id2 ID "x23"` literal default.
- **Dependencies:** Internal subset.
- **Integration role:** ID declaration constraint test.
- **Risks:** Validator may enforce only lexical checks, not declaration-form checks.
- **Study notes:** `ID` defaults must be `#IMPLIED` or `#REQUIRED`.

### `id05.xml`
- **Purpose:** Invalid `ID` attribute declared with `#FIXED`.
- **Symbols/config:** `id2 ID #FIXED "x23"`.
- **Dependencies:** Internal subset.
- **Integration role:** Same declaration-form rule as `id04`, alternate shape.
- **Risks:** Some parsers may allow `#FIXED` incorrectly.
- **Study notes:** `#FIXED` is forbidden for `ID` type.

### `id06.xml`
- **Purpose:** Invalid `IDREF` lexical value.
- **Symbols/config:** `idref="36d"`.
- **Dependencies:** Internal subset declares `id`/`idref`.
- **Integration role:** IDREF `Name`-production check.
- **Risks:** Parser may postpone/refuse lexical validation without DTD mode.
- **Study notes:** Starts with digit => invalid `Name`.

### `id07.xml`
- **Purpose:** Invalid `IDREFS` list with one malformed token.
- **Symbols/config:** `idrefs="d36 36d"`.
- **Dependencies:** Internal subset.
- **Integration role:** Tokenized list lexical validation.
- **Risks:** Partial acceptance if parser validates only first token.
- **Study notes:** Every token must be a legal `Name`.

### `id08.xml`
- **Purpose:** Invalid unresolved `IDREF`.
- **Symbols/config:** `idref="d36d"` with no matching `id`.
- **Dependencies:** Internal subset.
- **Integration role:** Cross-reference resolution constraint.
- **Risks:** Single-pass parsers may mishandle forward/back references.
- **Study notes:** This is semantic (resolution), not just lexical.

### `id09.xml`
- **Purpose:** Invalid `IDREFS` with at least one unresolved reference.
- **Symbols/config:** `idrefs="d36 ee38"` and only `id="d36"` exists.
- **Dependencies:** Internal subset.
- **Integration role:** Multi-reference resolution test.
- **Risks:** Parser might stop checking after first resolved reference.
- **Study notes:** All listed IDs must resolve.

### `not-sa01.xml`
- **Purpose:** Invalid `standalone='yes'` claim requiring external declarations for proper interpretation.
- **Symbols/config:** External `sa.dtd`; content includes whitespace around child text/element.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Standalone document declaration conformance tests.
- **Risks:** Parsers often ignore standalone VC in non-validating mode.
- **Study notes:** Whitespace significance/defaulting from external subset is key theme.

### `not-sa02.xml`
- **Purpose:** Broad standalone violation via normalization/defaulting dependencies.
- **Symbols/config:** Many typed attributes (`NOTATION`, `NMTOKEN(S)`, `ID/IDREF(S)`, `ENTITY(IES)`) with values needing normalization; internal entity used.
- **Dependencies:** `../valid/sa.dtd` plus internal entity `internal`.
- **Integration role:** Comprehensive standalone VC stress case.
- **Risks:** Multi-error file; difficult to attribute failures to one rule.
- **Study notes:** Good for parser coverage breadth, not precision diagnostics.

### `not-sa04.xml`
- **Purpose:** Standalone violation due to attribute defaulting from external DTD.
- **Symbols/config:** `<attributes/>` relies on DTD-provided defaults.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Minimal standalone/defaulting negative case.
- **Risks:** If external subset is skipped, parser may report false success.
- **Study notes:** PI after root is likely incidental here.

### `not-sa05.xml`
- **Purpose:** Standalone violation tied to token normalization.
- **Symbols/config:** `token=" c "` expects DTD-driven normalization.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Isolates normalization class: token/enum-like attribute.
- **Risks:** Parser may normalize but not enforce standalone semantics.
- **Study notes:** Compare against similar series `not-sa06`..`13`.

### `not-sa06.xml`
- **Purpose:** Standalone violation from `NOTATION` attribute normalization.
- **Symbols/config:** `notation=" nonce "` with surrounding whitespace.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Typed-attribute normalization under standalone constraints.
- **Risks:** Confusion between namespace-style names and DTD notation types.
- **Study notes:** Keeps `token="b"` stable to isolate `notation`.

### `not-sa07.xml`
- **Purpose:** Standalone violation from `NMTOKEN` normalization.
- **Symbols/config:** `nmtoken=" this-gets-normalized "`.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Single-type normalization case.
- **Risks:** Parser may trim value but miss standalone-invalid status.
- **Study notes:** Useful for per-type normalization matrix.

### `not-sa08.xml`
- **Purpose:** Standalone violation from `NMTOKENS` whitespace normalization.
- **Symbols/config:** Value includes CR/LF/tab/space escapes.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Multi-token normalization handling under standalone rules.
- **Risks:** Inconsistent whitespace canonicalization across implementations.
- **Study notes:** Good case for testing character reference normalization path.

### `not-sa09.xml`
- **Purpose:** Standalone violation from `ID` normalization.
- **Symbols/config:** `id="	cindy "` (leading/trailing whitespace).
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** ID type normalization + standalone semantics.
- **Risks:** Parser may reject/normalize lexically but not tie to standalone VC.
- **Study notes:** Distinct from pure lexical-invalid ID tests.

### `not-sa10.xml`
- **Purpose:** Standalone violation from `IDREF` normalization.
- **Symbols/config:** `id="id43"` and `idref=" id43\n    "`.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Reference type normalization with known matching ID.
- **Risks:** Resolution may pass after normalization, obscuring standalone defect.
- **Study notes:** Good control where semantic reference itself is satisfiable.

### `not-sa11.xml`
- **Purpose:** Standalone violation from `IDREFS` normalization.
- **Symbols/config:** Repeated spaced/newline/tab-separated `date28`.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** List-reference normalization under standalone constraints.
- **Risks:** Token collapsing differences can change reported diagnostics.
- **Study notes:** Emphasizes whitespace collapsing across token lists.

### `not-sa12.xml`
- **Purpose:** Standalone violation from `ENTITY` normalization.
- **Symbols/config:** `entity=" unparsed-1 "`.
- **Dependencies:** `../valid/sa.dtd` entity declarations.
- **Integration role:** Unparsed entity name normalization with standalone check.
- **Risks:** May be skipped if parser doesn’t process unparsed entity attrs fully.
- **Study notes:** Complements `not-sa13` ENTITIES-list variant.

### `not-sa13.xml`
- **Purpose:** Standalone violation from `ENTITIES` list normalization.
- **Symbols/config:** Multi-line spaced list containing `unparsed-1`, `unparsed-2`.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** ENTITIES whitespace normalization and standalone VC.
- **Risks:** Token-splitting bugs may hide standalone-related failures.
- **Study notes:** Good for regression on newline-heavy attribute values.

### `not-sa14.xml`
- **Purpose:** Standalone violation analogous to `not-sa01`, with CDATA-wrapped whitespace.
- **Symbols/config:** CDATA before/after `<child>` around whitespace text.
- **Dependencies:** `../valid/sa.dtd`.
- **Integration role:** Ensures CDATA path triggers same standalone semantics as literal text.
- **Risks:** Parser may treat CDATA whitespace differently from character data.
- **Study notes:** Designed to prove CDATA is not a standalone loophole.

### `optional01.xml`
- **Purpose:** Invalid content occurrence count for element `once`.
- **Symbols/config:** `<once></once>` under external `dtdtest.dtd`.
- **Dependencies:** `../valid/dtdtest.dtd` (required to know exact model).
- **Integration role:** Optional/occurrence quantifier negative case.
- **Risks:** Exact failure reason depends on unseen DTD details.
- **Study notes:** Name suggests `once` should contain exactly one required child.

### `optional02.xml`
- **Purpose:** Invalid over-occurrence in `once`.
- **Symbols/config:** `<once><e/><e/></once>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Boundary test at upper side of exact-once model.
- **Risks:** Without DTD load, looks structurally fine and may pass.
- **Study notes:** Likely “too many `e`” counterpart to `optional01`.

### `optional03.xml`
- **Purpose:** Invalid under-occurrence for `twice`.
- **Symbols/config:** `<twice></twice>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Lower-bound count failure.
- **Risks:** Model unknown here; inference based on element name.
- **Study notes:** Likely expects exactly two `e` children.

### `optional04.xml`
- **Purpose:** Invalid over-occurrence for `twice`.
- **Symbols/config:** `<twice><e/><e/><e/></twice>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Upper-bound count failure.
- **Risks:** Could overlap with sequencing constraints, not only count.
- **Study notes:** Pairs with `optional03` for min/max edge checks.

### `optional05.xml`
- **Purpose:** Invalid empty content for `once-or-twice-a`.
- **Symbols/config:** `<once-or-twice-a></once-or-twice-a>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Optional-group lower-bound failure.
- **Risks:** Exact content model variant (`a`) not visible in snippet.
- **Study notes:** Likely requires at least one `e`.

### `optional06.xml`
- **Purpose:** Invalid empty content for `once-or-twice-b`.
- **Symbols/config:** `<once-or-twice-b></once-or-twice-b>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Same rule family across alternative model shape `b`.
- **Risks:** Same as above; unseen DTD variation.
- **Study notes:** Parallel case to compare parser behavior across equivalent regex forms.

### `optional07.xml`
- **Purpose:** Invalid empty content for `once-or-twice-c`.
- **Symbols/config:** Empty `once-or-twice-c`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Additional equivalent-model negative test.
- **Risks:** Parser may handle some regex encodings but not others.
- **Study notes:** Part of `a..e` equivalence matrix.

### `optional08.xml`
- **Purpose:** Invalid empty content for `once-or-twice-d`.
- **Symbols/config:** Empty `once-or-twice-d`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Same matrix coverage.
- **Risks:** DFA/NFA construction bugs may appear only in certain forms.
- **Study notes:** Keep paired with related variants for differential diagnosis.

### `optional09.xml`
- **Purpose:** Invalid empty content for `once-or-twice-e`.
- **Symbols/config:** Empty `once-or-twice-e`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Final member of first empty-content invalid set.
- **Risks:** Same as `optional05`-`08`.
- **Study notes:** Useful when comparing false-accept rates by model spelling.

### `optional10.xml`
- **Purpose:** Invalid over-occurrence for `once-or-twice-a`.
- **Symbols/config:** Three `<e/>` children.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Upper-bound failure in variant `a`.
- **Risks:** Parser may incorrectly accept `+` where bounded repetition intended.
- **Study notes:** Counterpart to `optional05`.

### `optional11.xml`
- **Purpose:** Invalid over-occurrence for `once-or-twice-b`.
- **Symbols/config:** Three `<e/>` children.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Variant `b` upper-bound stress.
- **Risks:** Non-equivalent internal automata simplification bugs.
- **Study notes:** Should fail if model is truly “1 or 2”.

### `optional12.xml`
- **Purpose:** Invalid over-occurrence for `once-or-twice-c`.
- **Symbols/config:** Three `<e/>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Variant `c` of bounded-repeat negative case.
- **Risks:** Same as sibling files.
- **Study notes:** Helps catch parser-specific regex normalization issues.

### `optional13.xml`
- **Purpose:** Invalid over-occurrence for `once-or-twice-d`.
- **Symbols/config:** Three `<e/>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Variant `d` upper-bound case.
- **Risks:** Hidden if validator short-circuits after first two children.
- **Study notes:** Compare diagnostics with `optional14`.

### `optional14.xml`
- **Purpose:** Invalid over-occurrence for `once-or-twice-e`.
- **Symbols/config:** Three `<e/>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Variant `e` upper-bound case.
- **Risks:** Duplicate test families can be de-duplicated accidentally in harnesses.
- **Study notes:** Preserve as distinct because grammar form may differ in DTD.

### `optional20.xml`
- **Purpose:** Second-series invalid empty-content case for `once-or-twice-a`.
- **Symbols/config:** Empty `once-or-twice-a`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Additional regression slot in optional test family.
- **Risks:** Appears similar to `optional05`; intent may depend on broader suite metadata.
- **Study notes:** Treat as independent case, not redundant, in reporting.

### `optional21.xml`
- **Purpose:** Second-series invalid empty-content case for `once-or-twice-b`.
- **Symbols/config:** Empty `once-or-twice-b`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Continuation of alternate-index optional family.
- **Risks:** Same ambiguity about why duplicated numbering exists.
- **Study notes:** Keep mapping by filename, not inferred uniqueness.

### `optional22.xml`
- **Purpose:** Second-series invalid empty-content case for `once-or-twice-c`.
- **Symbols/config:** Empty `once-or-twice-c`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Variant `c` in 20-series.
- **Risks:** Potential accidental test collapse in automation.
- **Study notes:** Preserve expected-invalid classification explicitly.

### `optional23.xml`
- **Purpose:** Second-series invalid empty-content case for `once-or-twice-d`.
- **Symbols/config:** Empty `once-or-twice-d`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Variant `d` in duplicated family.
- **Risks:** Same as `optional20`-`22`.
- **Study notes:** Useful for consistency checks across suite index groups.

### `optional24.xml`
- **Purpose:** Second-series invalid empty-content case for `once-or-twice-e`.
- **Symbols/config:** Empty `once-or-twice-e`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Variant `e` in 20-series.
- **Risks:** None new beyond duplicate-family handling.
- **Study notes:** Should mirror failure mode of `optional09`.

### `optional25.xml`
- **Purpose:** Invalid character data where element-content model likely expects only child elements.
- **Symbols/config:** `<once-or-twice-e>No text allowed!</once-or-twice-e>`.
- **Dependencies:** `../valid/dtdtest.dtd`.
- **Integration role:** Text-vs-element-content negative case.
- **Risks:** If model allows `#PCDATA` unexpectedly, this assumption changes; DTD needed for certainty.
- **Study notes:** Filename/comment make intent explicit despite unseen DTD.

### `required00.xml`
- **Purpose:** Missing required attribute.
- **Symbols/config:** `req CDATA #REQUIRED`; instance `<root/>` omits `req`.
- **Dependencies:** Internal subset.
- **Integration role:** Required-attribute enforcement baseline.
- **Risks:** Non-validating parsers accept.
- **Study notes:** Straightforward single-constraint test.

### `required01.xml`
- **Purpose:** Invalid undeclared attribute usage (`xml:space`) per suite expectation.
- **Symbols/config:** `root` has no ATTLIST; instance uses `xml:space='preserve'`.
- **Dependencies:** Internal subset only.
- **Integration role:** Attribute-declaration completeness check.
- **Risks:** `xml:*` attributes can be treated specially by implementations.
- **Study notes:** Test asserts “all attributes must be declared”.

### `required02.xml`
- **Purpose:** Invalid undeclared attribute usage (`xml:lang`) per suite expectation.
- **Symbols/config:** `root` has no declared attributes; instance uses `xml:lang='en'`.
- **Dependencies:** Internal subset only.
- **Integration role:** Companion to `required01` for another reserved `xml:*` name.
- **Risks:** Parser-specific hardcoded acceptance of `xml:lang`.
- **Study notes:** Same declaration-completeness theme.

### `root.xml`
- **Purpose:** Root element type mismatch with DOCTYPE name.
- **Symbols/config:** `<!DOCTYPE attributes SYSTEM "../valid/sa.dtd">` but document element is `<root/>`.
- **Dependencies:** External `sa.dtd`.
- **Integration role:** Document type/root consistency check.
- **Risks:** Parsers that ignore DTD or only parse internal subset may miss mismatch.
- **Study notes:** Fundamental validity constraint, independent of detailed content model.

### `utf16b.xml`
- **Purpose:** Encoding-handling negative case (UTF-16 big-endian-looking byte stream in invalid set).
- **Symbols/config:** XML declaration says `encoding='UTF-16'`; file bytes shown with NUL-separated characters and replacement glyphs.
- **Dependencies:** Decoder BOM/endianness detection behavior.
- **Integration role:** Parser robustness test for UTF-16 input classification in invalid corpus.
- **Risks:** Rendering/transcoding can obscure true byte-level defect.
- **Study notes:** Validate using raw bytes, not editor text view.

### `utf16l.xml`
- **Purpose:** Encoding-handling negative case (UTF-16 little-endian-looking counterpart).
- **Symbols/config:** Same declared `UTF-16`, NUL-interleaved byte display with replacement glyphs.
- **Dependencies:** BOM and endian autodetection path.
- **Integration role:** Paired with `utf16b.xml` for endian-specific decoder behavior.
- **Risks:** Toolchain may auto-convert encoding and invalidate test intent.
- **Study notes:** Keep original binary form intact during test execution.

