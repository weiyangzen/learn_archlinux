### `ibm16n01.xml`
**Purpose**  
Negative well-formedness case for XML Processing Instruction (PI): tests illegal `?>` sequence inside PI data and trailing malformed text.

**Important symbols / configuration**  
- XML declaration: `<?xml version="1.0"?>`
- Internal DTD: `<!ELEMENT student (#PCDATA)>`
- PI under test: `<?MyInstruct This is ?> a test ?>`
  - Closes at first `?>`, leaving `a test ?>` as invalid trailing markup/text pattern.

**Dependencies**  
- XML 1.0 PI grammar/constraints (P16-style PI rules).
- Any parser behavior around PI tokenization and termination.

**Integration role**  
- Part of `qtbase` XML conformance negatives (`not-wf`), likely used by `QXmlStreamReader` tests to assert parse failure/error reporting.

**Risks**  
- Parsers with lax recovery may mis-handle first `?>` and continue incorrectly.
- Error position reporting may vary by implementation.

**Study notes**  
- Useful to verify strict “PI ends at first `?>`” behavior.
- Check expected failure type/message in harness, not just “failed parse”.

---

### `ibm16n02.xml`
**Purpose**  
Negative PI case with missing `PITarget` (`<??>`).

**Important symbols / configuration**  
- Same minimal `student` DTD scaffold.
- Invalid PI token: `<??>` (empty target).

**Dependencies**  
- XML rule requiring PI target name immediately after `<?`.

**Integration role**  
- Ensures parser rejects empty PI target in `not-wf` suite.

**Risks**  
- Some implementations may classify this as generic tokenization error, affecting cross-parser comparability of diagnostics.

**Study notes**  
- Distinguish from malformed declaration; this is a generic PI, not XML declaration.
- Good case for validating precise syntax checks near PI start.

---

### `ibm16n03.xml`
**Purpose**  
Negative PI case with wrong closing sequence / unterminated PI.

**Important symbols / configuration**  
- PI text: `<?MyInstruct >`
- Missing required terminator `?>`.

**Dependencies**  
- XML PI close delimiter requirement.

**Integration role**  
- Confirms parser does not accept `>` as PI close and reports unterminated PI before element parsing proceeds.

**Risks**  
- Streaming parsers may defer error until EOF or next token, impacting expected error location.

**Study notes**  
- Useful for testing delimiter strictness (`?>` only).
- Compare behavior against other unterminated construct tests (comment/CDATA) for consistency.

---

### `ibm16n04.xml`
**Purpose**  
Negative PI case with missing closing sequence and abrupt newline into element content.

**Important symbols / configuration**  
- PI start: `<?MyInstruct`
- No PI data termination (`?>`) before `<student>` begins.

**Dependencies**  
- XML PI syntax and scanner state management across newlines.

**Integration role**  
- Verifies parser remains in PI state until valid terminator and rejects subsequent `<student>` as part of malformed PI context.

**Risks**  
- Error recovery differences: parser may flag at `<student>` rather than PI start.
- Potential ambiguity in diagnostics (“unexpected `<`” vs “unterminated PI”).

**Study notes**  
- Complements `ibm16n03.xml`: both missing `?>`, but this one stresses cross-line scanning and next-token interaction.
