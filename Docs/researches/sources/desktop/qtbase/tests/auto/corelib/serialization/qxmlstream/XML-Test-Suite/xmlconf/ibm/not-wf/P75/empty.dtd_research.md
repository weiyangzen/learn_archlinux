# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P75/empty.dtd

Source group: `group-015596-4d367898c5e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `empty.dtd`
- **Purpose:** Minimal external DTD stub used by negative DOCTYPE tests; file itself is intentionally not a real DTD body.
- **Important symbols/configuration:** Only an XML declaration (`<?xml encoding="UTF-8"?>`), no element declarations.
- **Dependencies:** Referenced as system literal `empty.dtd` by several `ibm75n*` files.
- **Integration role:** Acts as a target for parser handling of external identifiers; validity of this file is secondary to DOCTYPE syntax errors in callers.
- **Risks:** Could accidentally become a confounder if a parser strictly expects DTD grammar after declaration.
- **Study notes:** In this group, failures are expected from DOCTYPE/ENTITY lexical grammar, not document content.

### `ibm75n01.xml`
- **Purpose:** Negative test for external entity declaration keyword case sensitivity.
- **Important symbols/configuration:** `<!ENTITY pImage system "image.jpg">` uses lowercase `system` (should be `SYSTEM`).
- **Dependencies:** Internal subset entity declaration; references pseudo resource `image.jpg`.
- **Integration role:** Ensures parser rejects wrong keyword token in `EntityDef`/`ExternalID` context.
- **Risks:** Lenient parsers may incorrectly accept lowercase keyword.
- **Study notes:** Good sentinel for strict XML keyword case enforcement.

### `ibm75n02.xml`
- **Purpose:** Negative test for DOCTYPE external identifier keyword case sensitivity.
- **Important symbols/configuration:** Uses lowercase `public` in `<!DOCTYPE root public "...">`.
- **Dependencies:** References `empty.dtd`.
- **Integration role:** Verifies parser requires exact `PUBLIC` token.
- **Risks:** Non-conformant case-insensitive tokenization may pass it.
- **Study notes:** Targets keyword lexing before any DTD content processing.

### `ibm75n03.xml`
- **Purpose:** Negative test for mixed-case keyword rejection.
- **Important symbols/configuration:** Uses `Public` instead of `PUBLIC`.
- **Dependencies:** References `empty.dtd`.
- **Integration role:** Reinforces strict uppercase keyword requirement.
- **Risks:** Parsers normalizing token case may mask bug.
- **Study notes:** Complements n02 by testing another non-canonical casing variant.

### `ibm75n04.xml`
- **Purpose:** Negative test for wrong token order in DOCTYPE external ID.
- **Important symbols/configuration:** Places literals before `PUBLIC`: `"...dtd" "...dtd" PUBLIC`.
- **Dependencies:** Mentions `empty.dtd`.
- **Integration role:** Confirms grammar order enforcement for `PUBLIC PubidLiteral SystemLiteral`.
- **Risks:** Recovery parsers may reorder/ignore and continue.
- **Study notes:** Checks sequencing, not literal content correctness.

### `ibm75n05.xml`
- **Purpose:** Negative test for missing required whitespace in entity external ID.
- **Important symbols/configuration:** `SYSTEM"image.jpg"` lacks space between keyword and system literal.
- **Dependencies:** Internal entity declaration; `image.jpg` literal.
- **Integration role:** Validates tokenizer boundary rules around `SYSTEM`.
- **Risks:** Over-permissive lexers may accept glued tokens.
- **Study notes:** Classic whitespace sensitivity case.

### `ibm75n06.xml`
- **Purpose:** Negative test for missing `SystemLiteral` after `SYSTEM`.
- **Important symbols/configuration:** `<!ENTITY pImage SYSTEM >` has no quoted URI.
- **Dependencies:** Internal subset only.
- **Integration role:** Ensures parser rejects incomplete external entity declaration.
- **Risks:** Error recovery may defer failure unexpectedly.
- **Study notes:** Good for validating immediate syntax error location/reporting.

### `ibm75n07.xml`
- **Purpose:** Negative test for missing whitespace between `PubidLiteral` and `SystemLiteral`.
- **Important symbols/configuration:** `PUBLIC "-//W3C//DTD//EN""empty.dtd"`.
- **Dependencies:** References `empty.dtd`.
- **Integration role:** Exercises strict separation of adjacent literals in DOCTYPE.
- **Risks:** Lexer that allows adjacent quoted strings may misparse.
- **Study notes:** Distinct from missing keyword tests; focuses on literal delimiter boundaries.

### `ibm75n08.xml`
- **Purpose:** Negative test for omitted `PUBLIC`/`SYSTEM` keyword.
- **Important symbols/configuration:** DOCTYPE has two literals but no leading keyword.
- **Dependencies:** Mentions `empty.dtd`.
- **Integration role:** Verifies parser requires explicit external ID keyword.
- **Risks:** Heuristic parsers may infer `PUBLIC` and continue.
- **Study notes:** Direct grammar omission case.

### `ibm75n09.xml`
- **Purpose:** Negative test for missing whitespace after `PUBLIC`.
- **Important symbols/configuration:** `PUBLIC"-//W3C//DTD//EN"`.
- **Dependencies:** References `empty.dtd`.
- **Integration role:** Confirms token boundary required between keyword and pubid literal.
- **Risks:** Permissive scanners may accept keyword+literal concatenation.
- **Study notes:** Pair with n05 for symmetric whitespace checks around keywords.

### `ibm75n10.xml`
- **Purpose:** Negative test for malformed `PUBLIC` form with missing `PubidLiteral`.
- **Important symbols/configuration:** `PUBLIC ".\empty.dtd"` provides only one literal; treated as wrong form.
- **Dependencies:** No usable external DTD pair due to malformed declaration.
- **Integration role:** Ensures parser enforces two-literal requirement for `PUBLIC`.
- **Risks:** Parser might reinterpret as `SYSTEM`-style fallback incorrectly.
- **Study notes:** Comment says “missing PubidLiteral”; structurally this is incomplete `PUBLIC` external ID.

### `ibm75n11.xml`
- **Purpose:** Negative test for missing `SystemLiteral` in `PUBLIC` external ID.
- **Important symbols/configuration:** `public "-//W3C//DTD//EN"` only one literal, plus lowercase keyword.
- **Dependencies:** None successfully resolvable.
- **Integration role:** Combines case-sensitivity and completeness failure in one sample.
- **Risks:** If parser stops at first error, diagnostics may not expose both issues.
- **Study notes:** Useful to check deterministic primary error handling.

### `ibm75n12.xml`
- **Purpose:** Negative test for wrong order in entity external ID tokens.
- **Important symbols/configuration:** `<!ENTITY pImage "image.jpg" SYSTEM>` puts system literal before keyword.
- **Dependencies:** Internal entity declaration only.
- **Integration role:** Verifies strict `SYSTEM "..."` ordering in entity declaration.
- **Risks:** Recovery logic may misclassify as internal entity value.
- **Study notes:** Entity-level analog of DOCTYPE order tests (n04/n13).

### `ibm75n13.xml`
- **Purpose:** Negative test for wrong order of `PUBLIC` and literals in DOCTYPE.
- **Important symbols/configuration:** `"-//W3C//DTD//EN" PUBLIC "empty.dtd"` places `PUBLIC` mid-sequence.
- **Dependencies:** Mentions `empty.dtd`.
- **Integration role:** Checks parser rejects reordered external identifier grammar.
- **Risks:** Parser heuristics that “resynchronize” may accidentally accept.
- **Study notes:** Final ordering variant completing P75 not-wf coverage for external ID syntax.

