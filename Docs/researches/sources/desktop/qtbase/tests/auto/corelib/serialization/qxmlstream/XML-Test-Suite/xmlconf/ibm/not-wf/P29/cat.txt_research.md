# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/cat.txt

Source group: `group-015520-20b15a1a7e27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/cat.txt`
- **Purpose:** External text resource referenced by DTD notation tests; acts as a simple target file.
- **Important symbols/config:** Plain ASCII sentence (`This is a text book about cat.`), no XML markup.
- **Dependencies:** Used indirectly by `ibm29n07.xml` via `SYSTEM "cat.txt"` in a `NOTATION` declaration.
- **Integration role:** Fixture asset for parser behavior around DTD notation/external identifiers.
- **Risks:** Relative-path resolution and test runner working directory can affect whether this file is found.
- **Study notes:** Not validating XML structure itself; it supports DTD-level test coverage.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/ibm29n01.xml`
- **Purpose:** Negative well-formedness case for illegal DTD content.
- **Important symbols/config:** Internal subset begins with `<?xml version="1.0" encoding="ASCII" ?>` inside `<!DOCTYPE ... [ ... ]>`, flagged as illegal markup declaration in DTD.
- **Dependencies:** Self-contained; no external entity file dependency.
- **Integration role:** Ensures `QXmlStream` rejects PI-like XML declaration within DTD markup declarations.
- **Risks:** Parsers with overly permissive DTD handling may incorrectly accept this.
- **Study notes:** Focus is DTD grammar legality, not element-instance content (body content is otherwise plausible).

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/ibm29n02.xml`
- **Purpose:** Negative case for parameter-entity usage inside an element declaration.
- **Important symbols/config:** `%parameterE;` expands to `leopard EMPTY>` and is injected into `<!ELEMENT %parameterE;`.
- **Dependencies:** Internal parameter entity only; no external file.
- **Integration role:** Verifies parser enforces DTD PE placement/tokenization constraints in `elementdecl`.
- **Risks:** Entity expansion edge cases could mask syntax errors if parser incorrectly normalizes declaration text.
- **Study notes:** File comment explicitly documents intent: PE reference appears inside `elementdecl`.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/ibm29n03.xml`
- **Purpose:** Negative case for parameter-entity usage in `ATTLIST` declaration.
- **Important symbols/config:** `%parameterE;` resolves to attribute name token `color` in `<!ATTLIST animal %parameterE; CDATA #IMPLIED>`.
- **Dependencies:** Internal DTD subset only.
- **Integration role:** Exercises DTD parser correctness around PE references within `AttlistDecl`.
- **Risks:** Some parsers may treat this as recoverable and continue, reducing strict conformance coverage.
- **Study notes:** Designed to fail on declaration construction rules, not document instance content.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/ibm29n04.xml`
- **Purpose:** Negative case targeting PE reference inside an entity declaration.
- **Important symbols/config:** `%parameterE;` defined as `"A leopard"` then referenced in `<!ENTITY content "%parameterE;">`.
- **Dependencies:** Internal general + parameter entity interaction.
- **Integration role:** Confirms parser rejects disallowed PE reference context in `EntityDecl`.
- **Risks:** Entity layering can expose differences between literal replacement and declaration-level parsing.
- **Study notes:** Useful for distinguishing content-entity expansion behavior from DTD declaration grammar enforcement.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/ibm29n05.xml`
- **Purpose:** Negative case for PE reference inside a processing instruction within DTD.
- **Important symbols/config:** PI `<?music %parameterE;` uses PE where declaration-level parsing rules should reject it.
- **Dependencies:** Internal parameter entity (`"A music file ?>"`) crafted to stress PI termination/lexing.
- **Integration role:** Tests robust PI scanning and PE handling in internal subset.
- **Risks:** Token boundary confusion (`?>` in entity value) may trigger parser-specific failure modes.
- **Study notes:** Combines PE-placement rule with lexical edge case around PI close delimiter.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/ibm29n06.xml`
- **Purpose:** Negative case for PE reference inside a DTD comment.
- **Important symbols/config:** `%parameterE;` value contains `-->`, and comment text includes `%parameterE;` before DTD close.
- **Dependencies:** Internal parameter entity and comment lexing.
- **Integration role:** Stresses comment parsing safety plus PE handling restrictions in comment context.
- **Risks:** High risk of malformed-comment boundary handling differences; could cascade into misleading downstream errors.
- **Study notes:** This case is valuable for parser hardening against delimiter injection via entity text.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P29/ibm29n07.xml`
- **Purpose:** Negative case for PE reference inside `NOTATION` declaration.
- **Important symbols/config:** `%parameterE;` expands to `cat SYSTEM` in `<!NOTATION %parameterE; "cat.txt">`.
- **Dependencies:** References local `cat.txt` as external identifier target.
- **Integration role:** Verifies strict DTD declaration grammar around `NotationDecl` with PE references.
- **Risks:** External identifier resolution may vary by harness, but primary expected failure is declaration legality.
- **Study notes:** Connects DTD grammar validation with external resource syntax in one concise fixture.

