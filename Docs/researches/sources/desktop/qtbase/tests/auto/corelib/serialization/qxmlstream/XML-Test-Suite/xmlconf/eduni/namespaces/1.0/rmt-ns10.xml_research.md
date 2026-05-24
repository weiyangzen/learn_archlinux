# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.0/rmt-ns10.xml

Source group: `group-015392-be3d88e714c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `001.xml`
- Purpose: Namespace-name acceptance baseline using an absolute HTTP URI in default `xmlns`.
- Important symbols/configuration: Internal DTD declares `foo` and `xmlns` as `CDATA`; root is `<foo xmlns="http://example.org/namespace"/>`.
- Dependencies/integration/risks/study notes: Exercises namespace URI lexical acceptance only (no dereference); mapped as `rmt-ns10-001` (`TYPE="valid"`), useful as a parser sanity check.

### `002.xml`
- Purpose: Verifies that a syntactically plausible but fictitious URI scheme is still accepted as namespace name.
- Important symbols/configuration: Same DTD shape as `001.xml`; default namespace is `zarquon://example.org/namespace`.
- Dependencies/integration/risks/study notes: Parser must treat namespace names as identifiers, not protocol-validated URLs; catalog entry `rmt-ns10-002` is `valid`.

### `003.xml`
- Purpose: Confirms namespace names may include URI fragments.
- Important symbols/configuration: Default `xmlns="http://example.org/namespace#apples"`.
- Dependencies/integration/risks/study notes: Guards against over-restrictive URI checks; registered as `rmt-ns10-003` `valid`.

### `004.xml`
- Purpose: Negative case for relative namespace URI (deprecated/disallowed in this suite profile).
- Important symbols/configuration: `xmlns="namespaces/zaphod"`.
- Dependencies/integration/risks/study notes: Parser should flag according to NS1.0 expectations in this suite; `rmt-ns10-004` is `error`.

### `005.xml`
- Purpose: Negative case for same-document relative URI in namespace declaration.
- Important symbols/configuration: `xmlns="#beeblebrox"`.
- Dependencies/integration/risks/study notes: Ensures rejection path for relative namespace names; `rmt-ns10-005` is `error`.

### `006.xml`
- Purpose: Negative test for IRI-like namespace string that is not a URI in NS1.0 terms.
- Important symbols/configuration: XML declaration uses `encoding="iso-8859-1"` and namespace contains a non-ASCII byte/glyph.
- Dependencies/integration/risks/study notes: Sensitive to encoding/decoder correctness; expected `rmt-ns10-006` `error`.

### `007.xml`
- Purpose: Namespace inequality check using capitalization differences in URI strings.
- Important symbols/configuration: `xmlns:a/b/c` differ by case; attributes `a:attr`, `b:attr`, `c:attr` coexist on `<bar>`.
- Dependencies/integration/risks/study notes: Confirms bytewise URI comparison (no case-folding); `rmt-ns10-007` is `valid`.

### `008.xml`
- Purpose: Namespace inequality check for escaped forms (`~`, `%7e`, `%7E`).
- Important symbols/configuration: Three prefixes bound to URI spellings that are URI-equivalent in some contexts but lexically distinct.
- Dependencies/integration/risks/study notes: Ensures parser does not URI-normalize namespace names; `rmt-ns10-008` is `valid`.

### `009.xml`
- Purpose: Namespace equality collision via plain repeated namespace URI on different prefixes.
- Important symbols/configuration: `xmlns:a` and `xmlns:b` identical; `<bar a:attr="1" b:attr="2"/>`.
- Dependencies/integration/risks/study notes: Expanded attribute names collide, so document is not well-formed per namespaces rules; `rmt-ns10-009` `not-wf`.

### `010.xml`
- Purpose: Equality collision where one namespace URI uses character reference.
- Important symbols/configuration: `xmlns:b="http://example.org/&#x7E;wilbur"` vs literal `~`.
- Dependencies/integration/risks/study notes: Requires entity/reference expansion before namespace comparison; expected `rmt-ns10-010` `not-wf`.

### `011.xml`
- Purpose: Equality collision where URI equivalence arises through entity reference.
- Important symbols/configuration: Internal DTD defines `<!ENTITY tilde "~">`; used in `xmlns:b`.
- Dependencies/integration/risks/study notes: Depends on internal entity expansion in attribute value; expected `rmt-ns10-011` `not-wf`.

### `012.xml`
- Purpose: Collision after attribute value normalization.
- Important symbols/configuration: `xmlns:b` declared as `NMTOKEN`; value `" urn:xyzzy "` normalizes to `urn:xyzzy`, matching `xmlns:a`.
- Dependencies/integration/risks/study notes: Tests DTD-driven normalization interaction with namespace comparison; expected `rmt-ns10-012` `not-wf`.

### `013.xml`
- Purpose: QName syntax failure with multiple colons.
- Important symbols/configuration: Attribute name `a:b:attr`.
- Dependencies/integration/risks/study notes: Parser must reject invalid QName grammar early; `rmt-ns10-013` `not-wf`.

### `014.xml`
- Purpose: QName syntax failure with trailing colon.
- Important symbols/configuration: Element `<foo: />`.
- Dependencies/integration/risks/study notes: Ensures strict QName tokenization; `rmt-ns10-014` `not-wf`.

### `015.xml`
- Purpose: QName syntax failure with leading colon.
- Important symbols/configuration: Element `<:foo />`.
- Dependencies/integration/risks/study notes: Another QName lexical rejection path; `rmt-ns10-015` `not-wf`.

### `016.xml`
- Purpose: Illegal namespace declaration name `xmlns:` (empty prefix part).
- Important symbols/configuration: `<foo xmlns:="http://example.org/namespace" />`.
- Dependencies/integration/risks/study notes: Validates declaration-name grammar and reserved `xmlns` handling; `rmt-ns10-016` `not-wf`.

### `017.xml`
- Purpose: Minimal no-namespace document used as a control input.
- Important symbols/configuration: Single empty element `<foo/>`.
- Dependencies/integration/risks/study notes: In suite metadata it is `rmt-ns10-017` `invalid` (well-formed input category behavior depends on validating vs non-validating mode).

### `018.xml`
- Purpose: Minimal default-namespace binding case.
- Important symbols/configuration: `<foo xmlns="http://example.org/namespace"/>`.
- Dependencies/integration/risks/study notes: Baseline namespace declaration behavior; classified `rmt-ns10-018` `invalid` in suite taxonomy.

### `019.xml`
- Purpose: Minimal prefixed element binding case.
- Important symbols/configuration: `<a:foo xmlns:a="http://example.org/namespace"/>`.
- Dependencies/integration/risks/study notes: Confirms prefix binding on element names; listed as `rmt-ns10-019` `invalid`.

### `020.xml`
- Purpose: Minimal prefixed attribute binding case.
- Important symbols/configuration: `<foo xmlns:a="http://example.org/namespace" a:attr="1"/>`.
- Dependencies/integration/risks/study notes: Confirms attribute namespace binding path; suite classification `rmt-ns10-020` `invalid`.

### `021.xml`
- Purpose: Default namespace unbinding on child element.
- Important symbols/configuration: Parent has default namespace; child resets with `xmlns=""`.
- Dependencies/integration/risks/study notes: Checks namespace scope transitions across nesting; `rmt-ns10-021` `invalid`.

### `022.xml`
- Purpose: Default namespace rebinding on child element.
- Important symbols/configuration: Parent and child use different default namespace URIs.
- Dependencies/integration/risks/study notes: Tests stacked namespace context handling; `rmt-ns10-022` `invalid`.

### `023.xml`
- Purpose: Illegal NS1.0 prefix unbinding using empty URI on a prefixed declaration.
- Important symbols/configuration: Child uses `xmlns:a=""` where `a` is used in element name.
- Dependencies/integration/risks/study notes: Must fail in NS1.0 (NS1.1-style behavior not allowed); `rmt-ns10-023` `not-wf`.

### `024.xml`
- Purpose: Legal prefix rebinding to a different non-empty URI in descendant scope.
- Important symbols/configuration: `a` bound to one URI on parent, another on child.
- Dependencies/integration/risks/study notes: Ensures context stack correctly shadows prefix mappings; suite marks `rmt-ns10-024` `invalid`.

### `025.xml`
- Purpose: Unbound prefix on element name.
- Important symbols/configuration: `<a:foo/>` with no `xmlns:a`.
- Dependencies/integration/risks/study notes: Core namespace well-formedness failure; `rmt-ns10-025` `not-wf`.

### `026.xml`
- Purpose: Unbound prefix on attribute name.
- Important symbols/configuration: `<foo a:attr="1"/>` with no `xmlns:a`.
- Dependencies/integration/risks/study notes: Tests attribute-name prefix binding requirement; `rmt-ns10-026` `not-wf`.

### `027.xml`
- Purpose: Reserved `xml` prefix usage without explicit declaration.
- Important symbols/configuration: `<foo xml:lang="en"/>`.
- Dependencies/integration/risks/study notes: Exercises special handling of reserved prefix semantics; catalog says `rmt-ns10-027` `invalid`.

### `028.xml`
- Purpose: Explicitly declares `xml` prefix with its canonical namespace URI.
- Important symbols/configuration: `xmlns:xml="http://www.w3.org/XML/1998/namespace"`.
- Dependencies/integration/risks/study notes: Reserved prefix compliance path; suite marks `rmt-ns10-028` `invalid`.

### `029.xml`
- Purpose: Illegal `xml` prefix declaration with wrong URI.
- Important symbols/configuration: `xmlns:xml="http://example.org/namespace"`.
- Dependencies/integration/risks/study notes: Must be rejected as namespace constraint violation; `rmt-ns10-029` `not-wf`.

### `030.xml`
- Purpose: Illegal binding of non-`xml` prefix to XML namespace URI.
- Important symbols/configuration: `xmlns:yml="http://www.w3.org/XML/1998/namespace"`.
- Dependencies/integration/risks/study notes: Ensures XML namespace URI is reserved to `xml` prefix semantics; `rmt-ns10-030` `not-wf`.

### `031.xml`
- Purpose: Illegal declaration of the `xmlns` prefix itself (even with canonical URI).
- Important symbols/configuration: `xmlns:xmlns="http://www.w3.org/2000/xmlns/"`.
- Dependencies/integration/risks/study notes: Checks hard-reserved `xmlns` prefix rule; `rmt-ns10-031` `not-wf`.

### `032.xml`
- Purpose: Illegal declaration of `xmlns` prefix with incorrect URI.
- Important symbols/configuration: `xmlns:xmlns="http://example.org/namespace"`.
- Dependencies/integration/risks/study notes: Same reserved-prefix rejection path with mismatched URI; `rmt-ns10-032` `not-wf`.

### `033.xml`
- Purpose: Illegal binding of another prefix to `xmlns` namespace URI.
- Important symbols/configuration: `xmlns:ymlns="http://www.w3.org/2000/xmlns/"`.
- Dependencies/integration/risks/study notes: Ensures `xmlns` namespace URI is reserved; `rmt-ns10-033` `not-wf`.

### `034.xml`
- Purpose: Reserved-prefix family check (`xml2` starts with reserved `xml` sequence).
- Important symbols/configuration: `xmlns:xml2="http://example.org/namespace"`.
- Dependencies/integration/risks/study notes: Catches processors that accept `xml*` prefixes too loosely; `rmt-ns10-034` `invalid`.

### `035.xml`
- Purpose: Attribute uniqueness violation with exact duplicate QName.
- Important symbols/configuration: `<bar a:attr="1" a:attr="2"/>`.
- Dependencies/integration/risks/study notes: Must fail as duplicate attribute; `rmt-ns10-035` `not-wf`.

### `036.xml`
- Purpose: Attribute uniqueness violation via different prefixes mapped to same namespace URI.
- Important symbols/configuration: `xmlns:a` and `xmlns:b` same URI; attributes `a:attr` and `b:attr`.
- Dependencies/integration/risks/study notes: Duplicate expanded-name detection is required; `rmt-ns10-036` `not-wf`.

### `037.xml`
- Purpose: Distinguishes same local name on attributes from different namespace URIs.
- Important symbols/configuration: `xmlns:a` and `xmlns:b` differ; `<bar a:attr="1" b:attr="2"/>`.
- Dependencies/integration/risks/study notes: Expanded names are distinct; suite classification is `rmt-ns10-037` `invalid` (taxonomy/mode-sensitive).

### `038.xml`
- Purpose: Prefixed and unprefixed attribute with same local name.
- Important symbols/configuration: `<bar a:attr="1" attr="2"/>`.
- Dependencies/integration/risks/study notes: Verifies no accidental collision between namespaced and no-namespace attributes; marked `rmt-ns10-038` `invalid`.

### `039.xml`
- Purpose: Same as `038`, adding both a default namespace and a different element namespace.
- Important symbols/configuration: Default namespace set; element `<b:bar>`; attributes `a:attr` and unprefixed `attr`.
- Dependencies/integration/risks/study notes: Confirms default namespace does not apply to unprefixed attributes; `rmt-ns10-039` `invalid`.

### `040.xml`
- Purpose: Same prefixed/unprefixed attribute-localname case with element in default namespace.
- Important symbols/configuration: Parent default namespace equals `a` namespace; element `<bar>`; attributes `a:attr` and `attr`.
- Dependencies/integration/risks/study notes: Again checks attribute namespace rules independent of element namespace; `rmt-ns10-040` `invalid`.

### `041.xml`
- Purpose: Same local-name attribute test where element and prefixed attribute share namespace URI.
- Important symbols/configuration: Element `<a:bar>` with attributes `a:attr` and `attr`.
- Dependencies/integration/risks/study notes: Ensures parser keeps unprefixed attribute in null namespace; `rmt-ns10-041` `invalid`.

### `042.xml`
- Purpose: Namespaces errata test prohibiting colon in PI target name.
- Important symbols/configuration: Processing instruction `<?a:b bogus?>`.
- Dependencies/integration/risks/study notes: Parser must apply Namespaces NE08 naming restriction beyond element/attribute QNames; `rmt-ns10-042` `not-wf`.

### `043.xml`
- Purpose: Prohibits colon in general entity declaration name.
- Important symbols/configuration: DTD contains `<!ENTITY a:b "bogus">`.
- Dependencies/integration/risks/study notes: Requires DTD name validation under namespaces constraints; `rmt-ns10-043` `not-wf`.

### `044.xml`
- Purpose: Prohibits colon in notation declaration name.
- Important symbols/configuration: `<!NOTATION a:b SYSTEM "notation">`.
- Dependencies/integration/risks/study notes: Another NE08 coverage point in DTD grammar; `rmt-ns10-044` `not-wf`.

### `045.xml`
- Purpose: Uses colon in `ID` attribute value.
- Important symbols/configuration: DTD declares `id ID #REQUIRED`; instance value is `"a:b"`.
- Dependencies/integration/risks/study notes: Tests `ID` lexical validity rules (value-level), not QName syntax; `rmt-ns10-045` `invalid`.

### `046.xml`
- Purpose: Uses colon in both `IDREF` and `ID` values and references.
- Important symbols/configuration: DTD declares `id ID`, `ref IDREF`; values set to `"a:b"`.
- Dependencies/integration/risks/study notes: Extends ID lexical constraint and cross-reference behavior under invalid-token values; `rmt-ns10-046` `invalid`.

### `rmt-ns10.xml`
- Purpose: Master manifest for Richard Tobin’s Namespaces 1.0 test set, defining expected outcomes for `001.xml`–`046.xml`.
- Important symbols/configuration: Root `<TESTCASES>` with profile label; each `<TEST>` includes `URI`, stable `ID` (`rmt-ns10-###`), `TYPE` (`valid`/`invalid`/`not-wf`/`error`), `RECOMMENDATION`, and `SECTIONS`.
- Dependencies/integration/risks/study notes: This file is the integration contract for harnesses (expected-result oracle); risk is misinterpreting `invalid` vs `not-wf` handling across validating/non-validating modes, so harness logic should map type semantics explicitly before asserting parser behavior.

