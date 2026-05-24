### `ibm40n01.xml`
**Purpose**
- Negative XML well-formedness test (IBM XML Test Suite, `not-wf/P40`) targeting malformed **start-tag** syntax.

**Important symbols / configuration**
- Declares `root` element and optional attributes `attr1`, `attr2` in internal DTD subset.
- Invalid instance line: `<attr1="any">...` uses an attribute-like token where an element name is required.

**Dependencies**
- Depends on XML 1.0 parser behavior for start-tag grammar enforcement (`<Name ...>`).
- Uses DTD declarations only as context; failure is lexical/syntactic before meaningful attribute validation.

**Integration role**
- Part of Qt `qxmlstream` conformance regression coverage for rejecting malformed start tags.

**Risks**
- Parser bugs could mis-tokenize this as recoverable input or emit misleading diagnostics.
- Overly permissive parsing would create interoperability/security risk in downstream XML consumers.

**Study notes**
- Core condition: “missing element name in start tag.”
- Good case to verify precise error location near `<attr1`.

---

### `ibm40n02.xml`
**Purpose**
- Negative well-formedness test for missing required whitespace between element name and first attribute.

**Important symbols / configuration**
- Same internal DTD (`root`, `attr1`, `attr2`).
- Invalid tag: `<rootattr1="any">...` conflates element name and attribute assignment.

**Dependencies**
- Exercises tokenizer/parser rule that attributes must follow whitespace after element name.
- DTD does not drive failure; start-tag lexical form does.

**Integration role**
- Ensures `qxmlstream` rejects compacted/malformed start tags rather than guessing intent.

**Risks**
- If accepted, parser may reinterpret as element name `rootattr1` and mask malformed producer output.
- Could weaken strict conformance testing.

**Study notes**
- Distinct from duplicate/ordering errors: this is a spacing/token-boundary failure.
- Useful for checking parser does not autocorrect malformed markup.

---

### `ibm40n03.xml`
**Purpose**
- Negative well-formedness test for invalid token ordering inside start tag.

**Important symbols / configuration**
- Same DTD preamble.
- Invalid tag: `<attr1="any" root>...` places attribute assignment before element name / malformed sequence.

**Dependencies**
- Relies on strict start-tag production ordering: element name first, then attributes.
- Failure should occur during start-tag parse, independent of DTD semantics.

**Integration role**
- Adds coverage for parser state-machine correctness when encountering swapped tokens.

**Risks**
- Parser recovery heuristics might mis-handle and continue incorrectly.
- Weak diagnostics can make debugging malformed XML difficult.

**Study notes**
- Key condition: “wrong ordering in start tag.”
- Compare behavior with `ibm40n01`/`02` to ensure distinct error categorization.

---

### `ibm40n04.xml`
**Purpose**
- Negative well-formedness test for wrong opening sequence of an element start tag.

**Important symbols / configuration**
- Same DTD setup.
- Invalid construct: `<!root attr1="any">...` uses markup declaration opener `<!` instead of element opener `<`.

**Dependencies**
- Depends on parser’s differentiation between declarations (`<!...`) and element tags (`<...>`).

**Integration role**
- Verifies `qxmlstream` does not treat declaration-like syntax as a valid element start.

**Risks**
- Misclassification could corrupt parse tree or produce confusing downstream events.
- Potential edge-case if parser mixes declaration and element parsing states.

**Study notes**
- Failure is at very first token pair after `<`.
- Good for validating grammar branch selection in lexical stage.

---

### `ibm40n05.xml`
**Purpose**
- Negative well-formedness test for duplicate attribute names in a single start tag.

**Important symbols / configuration**
- DTD declares `attr1` as optional CDATA on `root`.
- Invalid instance: `<root attr1="any1" attr1="any2">...` repeats same attribute name.

**Dependencies**
- Exercises XML well-formedness rule: attribute names in one start-tag must be unique.
- DTD declaration presence is contextual; uniqueness rule applies regardless.

**Integration role**
- Ensures `qxmlstream` enforces attribute uniqueness and raises an error deterministically.

**Risks**
- Accepting duplicates can cause non-deterministic attribute value selection.
- Interop/security risk if consumers disagree on which duplicate value “wins.”

**Study notes**
- Distinguish from validity constraints: this is a **well-formedness** error.
- Useful regression target for attribute table deduplication logic.
