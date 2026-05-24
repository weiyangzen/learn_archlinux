# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n.ent

Source group: `group-015532-82079a5d02ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n.ent`
- **Purpose**: Malformed external entity payload for negative parsing scenarios.
- **Important symbols/config**: `<?xml verison="1.0"?>` (misspelled `version`) + text `any`.
- **Dependencies/integration**: Same directory as P41 not-wf cases; no direct reference from the listed XML files in this work item.
- **Risks/study notes**: Error source is declaration syntax, not element markup; useful to distinguish entity-level parse failures from attribute-grammar failures.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n01.xml`
- **Purpose**: Not-well-formed test for missing attribute name.
- **Important symbols/config**: Shared internal DTD (`root`, `attr1`, `attr2`); invalid start tag `<root ="any">`.
- **Dependencies/integration**: Consumed by XML conformance harness for XML production `[41] Attribute ::= Name Eq AttValue`.
- **Risks/study notes**: Parser error location may vary (at `=` or after whitespace), but must reject document.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n02.xml`
- **Purpose**: Not-wf test for missing `=` in attribute spec.
- **Important symbols/config**: Invalid `<root attr1"any">`.
- **Dependencies/integration**: Same P41 attribute grammar cluster.
- **Risks/study notes**: Confirms parser does not accept SGML-style minimized attributes.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n03.xml`
- **Purpose**: Not-wf test for missing attribute value.
- **Important symbols/config**: Invalid `<root attr1= >` (no quoted AttValue).
- **Dependencies/integration**: Uses same internal DTD scaffold as sibling cases.
- **Risks/study notes**: Verifies strict requirement for quoted values after `=`.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n04.xml`
- **Purpose**: Not-wf test with missing name and `=` ordering.
- **Important symbols/config**: Invalid `<root "any">`.
- **Dependencies/integration**: Attribute-token ordering validation in start-tag parser.
- **Risks/study notes**: Ensures quote-start cannot be interpreted as shorthand attribute.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n05.xml`
- **Purpose**: Not-wf test for bare attribute name with no `=` and no value.
- **Important symbols/config**: Invalid `<root attr1>`.
- **Dependencies/integration**: Same DTD, same attribute production target.
- **Risks/study notes**: Guards against HTML-like boolean attribute acceptance in XML mode.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n06.xml`
- **Purpose**: Not-wf test for missing name and value around `=`.
- **Important symbols/config**: Invalid `<root = >`.
- **Dependencies/integration**: Tokenization edge case for malformed attribute slot.
- **Risks/study notes**: Useful for lexer robustness; parser should not recover permissively.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n07.xml`
- **Purpose**: Not-wf test for wrong token order in attribute (`Name`/`AttValue`/`Eq`).
- **Important symbols/config**: Invalid `<root attr1"any"=>`.
- **Dependencies/integration**: Exercises strict sequencing in attribute parser.
- **Risks/study notes**: Detects parsers that attempt over-recovery by reordering tokens.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n08.xml`
- **Purpose**: Not-wf test for swapped value/name around `=`.
- **Important symbols/config**: Invalid `<root "any"=attr1>`.
- **Dependencies/integration**: Another `[41]` ordering violation case.
- **Risks/study notes**: Ensures left side of `=` must be `Name`, never string literal.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n09.xml`
- **Purpose**: Not-wf test for `=` before both name/value.
- **Important symbols/config**: Invalid `<root =attr1"any">`.
- **Dependencies/integration**: Completes malformed-order matrix for attribute syntax.
- **Risks/study notes**: Confirms parser rejects malformed lookahead instead of guessing intent.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n10.ent`
- **Purpose**: External parsed entity used by `ibm41n10.xml`.
- **Important symbols/config**: Contains malformed XML declaration (`verison`) and text `any`.
- **Dependencies/integration**: Referenced as `<!ENTITY aExternal SYSTEM "ibm41n10.ent">`.
- **Risks/study notes**: Failure may occur from external-entity-in-attribute rule and/or malformed entity declaration depending on parser behavior.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n10.xml`
- **Purpose**: Not-wf test for **direct** external entity reference inside attribute value.
- **Important symbols/config**: `aExternal` SYSTEM entity; usage `attr1="&aExternal;"`.
- **Dependencies/integration**: Depends on sibling file `ibm41n10.ent`; checks WFC prohibiting external entity refs in attributes.
- **Risks/study notes**: Network/file resolution settings can affect error path, but document must be rejected.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n11.ent`
- **Purpose**: External entity payload for indirect-reference test.
- **Important symbols/config**: Same malformed declaration pattern (`verison`) + `any`.
- **Dependencies/integration**: Referenced transitively by `ibm41n11.xml` via internal entity indirection.
- **Risks/study notes**: Supports testing whether parser enforces rules across expansion chains, not only direct refs.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n11.xml`
- **Purpose**: Not-wf test for **indirect** external entity reference in attribute.
- **Important symbols/config**: `aExternal` SYSTEM + `aIndirect "&aExternal;"`; usage `attr1="&aIndirect;"`.
- **Dependencies/integration**: Requires entity expansion through two declarations.
- **Risks/study notes**: Validates recursive/indirect enforcement of “no external entity in attribute value”.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n12.xml`
- **Purpose**: Not-wf test for unparsed external entity reference in attribute.
- **Important symbols/config**: `<!NOTATION JPGformat ...>`, `<!ENTITY aImage SYSTEM "image.jpg" NDATA JPGformat>`, then `attr1="&aImage;"`.
- **Dependencies/integration**: Uses notation + NDATA entity declarations; no separate local file required for structural invalidity.
- **Risks/study notes**: Ensures parser rejects use of unparsed entities in CDATA attribute context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n13.xml`
- **Purpose**: Not-wf test where referenced entity replacement text contains `<` in attribute value context.
- **Important symbols/config**: `<!ENTITY withlt "have <lessthan> inside">`; usage `attr1="&withlt;"`.
- **Dependencies/integration**: Internal general entity expansion path only.
- **Risks/study notes**: Confirms attribute normalization/expansion rules disallow literal `<` after replacement.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P41/ibm41n14.xml`
- **Purpose**: Not-wf counterpart to `ibm41n13.xml`, but via indirect entity reference.
- **Important symbols/config**: `withlt` contains `<...>`; `aIndirect "&withlt;"`; usage `attr1="&aIndirect;"`.
- **Dependencies/integration**: Tests multi-step internal entity expansion in attribute value parsing.
- **Risks/study notes**: Ensures illegal `<` detection is applied after full transitive expansion, not only first-level entities.

