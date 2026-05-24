# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/rmt-ns11.xml

Source group: `group-015394-bd5a22d9990e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [001.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/001.xml)
- Purpose: Valid XML 1.1 namespace test where namespace name is an IRI containing a non-ASCII character (legal in NS 1.1), even if not a strict URI string.
- Important symbols/configuration: `<?xml version="1.1" encoding="iso-8859-1"?>`, default namespace `xmlns="http://example.org/ros�"`, minimal internal DTD permitting `xmlns` attribute.
- Dependencies: Requires XML 1.1 + Namespaces 1.1 behavior and correct ISO-8859-1 decoding.
- Integration role: Baseline acceptance case for namespace-name character handling in `qxmlstream` parser tests.
- Risks: Mis-decoding source bytes or incorrectly enforcing URI-only checks can cause false rejection.
- Study notes: Confirms parser should compare namespace names as character strings after decoding, not as URI-normalized tokens.

### [002.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/002.xml)
- Purpose: Valid namespace inequality test; verifies that differently serialized namespace names remain distinct.
- Important symbols/configuration: Three namespace decls `xmlns:a`, `xmlns:b`, `xmlns:c` with raw non-ASCII vs percent-escaped forms (`%c3%a9` vs `%c3%A9`), attributes `a:attr`, `b:attr`, `c:attr`.
- Dependencies: Namespace-aware attribute name resolution; no URI canonicalization/percent-decoding during namespace comparison.
- Integration role: Guards against collapsing distinct namespace URIs/IRIs due over-normalization.
- Risks: Implementations that normalize percent-encoding case or decode `%xx` before compare can conflate namespaces.
- Study notes: Namespace identity here is lexical string equality, not network-URI equivalence.

### [003.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/003.xml)
- Purpose: Invalid test for prefix unbinding via `xmlns:a=""`.
- Important symbols/configuration: XML 1.1 document; parent binds `a`, child attempts empty binding.
- Dependencies: Namespaces 1.1 constraint enforcement for prefixed namespace declarations.
- Integration role: Ensures parser reports namespace-constraint violation (invalid document) rather than accepting undeclare syntax for prefixes.
- Risks: Parser may incorrectly import XMLNS 1.0/1.1 undeclare semantics or treat empty URI as legal for prefixed bindings.
- Study notes: Distinguish “invalid” (constraint violation) from “not-wf” error class in harness.

### [004.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/004.xml)
- Purpose: Invalid test combining prefix unbinding attempt and later rebinding.
- Important symbols/configuration: `xmlns:a=""` in `<bar>`, then descendant rebinds `xmlns:a="http://example.org/other-namespace"` and uses `a:attr`.
- Dependencies: Namespace scope stack handling plus validation of each namespace declaration.
- Integration role: Catches parsers that continue after accepting illegal intermediate unbinding.
- Risks: Stateful namespace context bugs can mask earlier invalid declarations once rebinding occurs.
- Study notes: Even if later binding/use looks coherent, prior illegal declaration should still classify document invalid.

### [005.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/005.xml)
- Purpose: Not-well-formed test for using a prefix after it has been unbound.
- Important symbols/configuration: Parent binds `a`; child element `<a:bar xmlns:a=""/>` uses `a` where binding is emptied in same start tag context.
- Dependencies: Well-formedness checks for QName prefix binding at element parse time.
- Integration role: Verifies hard parse failure path (`TYPE="not-wf"`), not merely validity warning.
- Risks: Lazy/late namespace resolution might miss immediate unbound-prefix error.
- Study notes: This case is stricter than “invalid”; parser should reject as WF error.

### [006.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/006.xml)
- Purpose: Valid test for non-Latin-1 characters in namespace names and distinctness across code points.
- Important symbols/configuration: Namespace values include character references `&#x50;`, `&#x150;`, `&#x250;`; attributes bound to each prefix.
- Dependencies: Correct character-reference expansion in attribute values before namespace comparison.
- Integration role: Ensures parser accepts wider Unicode in IRIs and distinguishes resulting namespace strings.
- Risks: Incorrect entity decoding or narrowing to Latin-1 can merge/garble namespace names.
- Study notes: Validates namespace identity after XML character reference resolution.

### [rmt-ns11.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/1.1/rmt-ns11.xml)
- Purpose: Manifest/index for Richard Tobin’s Namespaces 1.1 test subset (dated 14 Feb 2003).
- Important symbols/configuration: `<TEST>` metadata fields: `VERSION`, `RECOMMENDATION`, `SECTIONS`, `URI`, `ID`, `TYPE` (`valid`, `invalid`, `not-wf`).
- Dependencies: Test harness that discovers test files by `URI` and asserts expected outcome class by `TYPE`.
- Integration role: Central contract mapping each sample XML to expected parser behavior and spec section coverage.
- Risks: Misinterpreting `invalid` vs `not-wf` can produce false pass/fail logic; stale manifest paths break discovery.
- Study notes: Useful anchor for tracing failures back to NS1.1 spec clauses (2.1, 2.3, 5, 6.1).

