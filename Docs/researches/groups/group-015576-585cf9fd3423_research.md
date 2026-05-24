## `ibm63n01.dtd`
- **Purpose:** Negative DTD fixture for XML 1.0 Production 63 (conditional sections), testing keyword case-sensitivity.
- **Important symbols/config:** Uses `<![ignore[` instead of required `<![IGNORE[`.
- **Dependencies/integration role:** Loaded by `ibm63n01.xml` as external subset; used in `not-wf/P63` parser failure coverage.
- **Risks:** A non-strict parser that case-folds keywords could wrongly accept it.
- **Study notes:** Confirms `IGNORE` is a literal token, not case-insensitive.

## `ibm63n01.xml`
- **Purpose:** Driver XML that references `ibm63n01.dtd` to trigger malformed-conditional-section handling.
- **Important symbols/config:** `<!DOCTYPE animal SYSTEM "ibm63n01.dtd" [...]>` plus simple internal declarations; instance has `a="TIGER1"`.
- **Dependencies/integration role:** Depends on external DTD fetch/parse being enabled; failure should originate from DTD syntax, not document body.
- **Risks:** If external subset loading is disabled, this negative case may not execute as intended.
- **Study notes:** Common pattern in suite: mostly-valid XML shell + intentionally broken external DTD.

## `ibm63n02.dtd`
- **Purpose:** Negative test for malformed opening delimiter in ignore section.
- **Important symbols/config:** Uses `<![[IGNORE[` (extra `[`) before content.
- **Dependencies/integration role:** External subset for `ibm63n02.xml`; exercises tokenizer/delimiter recognition around `<![`.
- **Risks:** Parser recovery heuristics might misclassify error location.
- **Study notes:** Validates strict conformance to exact `<![` prefix shape.

## `ibm63n02.xml`
- **Purpose:** Wrapper XML to force parse of `ibm63n02.dtd`.
- **Important symbols/config:** DOCTYPE references `ibm63n02.dtd`; internal subset only has an `ATTLIST` declaration.
- **Dependencies/integration role:** Relies on parser processing external subset before completing DTD grammar.
- **Risks:** Internal subset oddities are secondary; primary expected failure is external DTD malformed conditional section.
- **Study notes:** Reinforces that this group targets DTD lexical syntax, not element-content semantics.

## `ibm63n03.dtd`
- **Purpose:** Negative test for wrong leading character in conditional section opener.
- **Important symbols/config:** Uses `<?[IGNORE[` (PI opener `?` instead of markup declaration `!`).
- **Dependencies/integration role:** Parsed as external DTD for `ibm63n03.xml`; checks discrimination between PI and declaration syntax.
- **Risks:** Weak lexers could produce confusing downstream errors.
- **Study notes:** Good example of near-miss tokenization bug trap.

## `ibm63n03.xml`
- **Purpose:** Invokes `ibm63n03.dtd` in a mostly-normal XML document.
- **Important symbols/config:** Standard DOCTYPE + internal element/attribute declarations; body text notes wrong character.
- **Dependencies/integration role:** Ensures parser reaches external subset parsing path.
- **Risks:** If parser skips external entities, expected not-well-formed condition may be missed.
- **Study notes:** Negative assertion should be tied to DTD parse phase.

## `ibm63n04.dtd`
- **Purpose:** Negative test for missing required keyword in conditional section.
- **Important symbols/config:** Contains `<![[` then `]]>` with no `IGNORE`/`INCLUDE`.
- **Dependencies/integration role:** External DTD for `ibm63n04.xml`; tests required-field enforcement in Production 63.
- **Risks:** Parser may report generic “invalid markup declaration” instead of precise conditional-section diagnostic.
- **Study notes:** Demonstrates mandatory keyword slot in grammar.

## `ibm63n04.xml`
- **Purpose:** Triggers parse of `ibm63n04.dtd`.
- **Important symbols/config:** DOCTYPE links external DTD; internal subset defines `animal`, `tiger`, and attribute enum.
- **Dependencies/integration role:** Integration harness should mark as not-wf due to DTD syntax error.
- **Risks:** Document-level declarations might distract if error reporting is poor.
- **Study notes:** Keep focus on external subset failure origin.

## `ibm63n05.dtd`
- **Purpose:** Negative test for missing `[` after `IGNORE`.
- **Important symbols/config:** Uses `<![IGNORE` followed by newline and `]]>`; required `[` delimiter absent.
- **Dependencies/integration role:** External subset for `ibm63n05.xml`; validates exact sequencing after keyword.
- **Risks:** Lenient parsers might treat newline as recoverable and continue incorrectly.
- **Study notes:** Checks delimiter completeness, not just keyword presence.

## `ibm63n05.xml`
- **Purpose:** Harness XML referencing malformed `ibm63n05.dtd`.
- **Important symbols/config:** Standard test scaffold with DOCTYPE and simple element/attribute declarations.
- **Dependencies/integration role:** Must process external DTD to expose Production 63 error.
- **Risks:** External entity resolution settings can change observed outcome.
- **Study notes:** Same negative-pattern template as neighboring cases for isolation.

## `ibm63n06.dtd`
- **Purpose:** Negative test for wrong ordering inside conditional-section start.
- **Important symbols/config:** Puts declarations after `<![` and before `[IGNORE`, violating required opener order.
- **Dependencies/integration role:** External DTD for `ibm63n06.xml`; stresses parser state machine ordering constraints.
- **Risks:** Could cascade into multiple syntax errors after first ordering violation.
- **Study notes:** Useful for verifying parser does not accept out-of-order tokens in declaration openers.

## `ibm63n06.xml`
- **Purpose:** Invokes malformed `ibm63n06.dtd`.
- **Important symbols/config:** DOCTYPE points to external DTD; internal subset has `ATTLIST attr ...`.
- **Dependencies/integration role:** Ensures failure path specifically exercises malformed ignore-section ordering.
- **Risks:** Sparse internal declarations mean any parser behavior differences are mostly from external DTD handling.
- **Study notes:** Another external-subset-centric negative case.

## `ibm63n07.dtd`
- **Purpose:** Negative test for missing conditional-section closing sequence.
- **Important symbols/config:** Starts `<![IGNORE[` with declarations but never closes `]]>`.
- **Dependencies/integration role:** External DTD for `ibm63n07.xml`; tests EOF/unclosed-construct detection.
- **Risks:** Unterminated markup can cause broad parse desynchronization; error position quality matters.
- **Study notes:** Important robustness check for end-of-file handling in DTD parser.

## `ibm63n07.xml`
- **Purpose:** Wrapper document that causes parser to read unterminated `ibm63n07.dtd`.
- **Important symbols/config:** Normal DOCTYPE/internal subset and simple `animal` instance content.
- **Dependencies/integration role:** Part of Qt `qxmlstream` XML-Test-Suite `not-wf/P63` corpus for expected parse failure.
- **Risks:** If external subset is not loaded, test may appear to pass unexpectedly.
- **Study notes:** Validates that unclosed external DTD constructs surface as well-formedness errors.
