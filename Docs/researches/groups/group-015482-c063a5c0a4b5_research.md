### `ibm10n01.xml`
- **Purpose:** Negative well-formedness test for XML attribute values (`not-wf/P10`).
- **Important symbols/config:** Internal DTD defines `student` and `first/middle/last` attributes; test payload is `<student first="Snow<Man">...`.
- **Dependencies:** Consumed by XML conformance harness used by Qt `qxmlstream` tests.
- **Integration role:** Should force parser failure because `<` is illegal literal content inside an attribute value.
- **Risks:** A permissive parser might incorrectly accept or normalize this, hiding real parser bugs.
- **Study notes:** DTD entities are present but unused in the failing attribute; failure is lexical/grammar-level in `AttValue`.

### `ibm10n02.xml`
- **Purpose:** Negative test for invalid `&` usage in attribute value.
- **Important symbols/config:** Same DTD scaffold; payload uses `first="Snow&Man"`.
- **Dependencies:** Same conformance runner path (`XML-Test-Suite/xmlconf/ibm/not-wf/P10`).
- **Integration role:** Should fail because `&` must begin a valid reference ending in `;` (here it does not).
- **Risks:** If tokenizer treats `&` as plain text, entity/reference handling is broken.
- **Study notes:** Useful for validating strict reference parsing in attribute context.

### `ibm10n03.xml`
- **Purpose:** Negative test for quote-breaking inside an attribute.
- **Important symbols/config:** Payload `first="Snow"Man"` introduces premature attribute termination and stray tokens.
- **Dependencies:** Same DTD/harness.
- **Integration role:** Parser must reject malformed start-tag/attribute syntax.
- **Risks:** Weak error handling could mis-parse `Man"` as another attribute fragment.
- **Study notes:** Tests delimiter correctness more than character legality.

### `ibm10n04.xml`
- **Purpose:** Negative test for missing closing double quote in attribute value.
- **Important symbols/config:** Payload `first="Snow >My Name...` never closes `"` before element content.
- **Dependencies:** Same conformance infrastructure.
- **Integration role:** Must fail at tag close/content boundary due to unterminated attribute literal.
- **Risks:** Recovery heuristics could drift and produce misleading downstream errors.
- **Study notes:** Good case for verifying exact error location/reporting behavior.

### `ibm10n05.xml`
- **Purpose:** Single-quoted variant of invalid `<` in attribute value.
- **Important symbols/config:** Payload `first='Snow<Man'`.
- **Dependencies:** Same DTD and test harness.
- **Integration role:** Confirms parser enforces `<` prohibition regardless of quote style.
- **Risks:** Parser paths for `'` and `"` may diverge; this catches quote-style asymmetry bugs.
- **Study notes:** Entity declarations include typo-like `SNow` but irrelevant to failure.

### `ibm10n06.xml`
- **Purpose:** Single-quoted variant of invalid ampersand usage.
- **Important symbols/config:** Payload `first='Snow&Man'`.
- **Dependencies:** Same harness path.
- **Integration role:** Must fail for malformed/unfinished reference after `&`.
- **Risks:** If accepted, parser is non-compliant in attribute-reference handling.
- **Study notes:** Complements `ibm10n02.xml` to ensure both quote delimiters are covered.

### `ibm10n07.xml`
- **Purpose:** Another malformed-quote attribute test; content matches `ibm10n03.xml`.
- **Important symbols/config:** Same invalid payload `first="Snow"Man"`.
- **Dependencies:** Same conformance runner.
- **Integration role:** Redundant/duplicate negative case ensuring consistent failure behavior.
- **Risks:** Duplicate vectors can mask missing coverage elsewhere if assumed unique.
- **Study notes:** Appears intentionally duplicated or accidental duplication in suite curation.

### `ibm10n08.xml`
- **Purpose:** Single-quote variant of missing closing quote.
- **Important symbols/config:** Payload `first='Snow >My Name...` without terminating `'`.
- **Dependencies:** Same XML test harness.
- **Integration role:** Parser must reject unterminated attribute value before content.
- **Risks:** Error recovery may consume large spans, affecting diagnostics determinism.
- **Study notes:** Pair with `ibm10n04.xml` for delimiter-parity validation.
