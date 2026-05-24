### `ibm19n01.xml`
**Purpose**
- Negative XML conformance fixture (`not-wf/P19`) to verify parser rejection of an invalid CDATA section start token.

**Important symbols/configuration**
- XML declaration: `<?xml version="1.0"?>`
- Internal DTD subset defines `student` as `(#PCDATA)`.
- Invalid construct: `<![cdata[This is a test]]>` (wrong case; valid keyword is uppercase `CDATA`).

**Dependencies**
- Depends on XML 1.0 lexical rules for `CDStart` (`<![CDATA[` exactly).
- Used by Qt’s `qxmlstream` test harness and IBM XML Test Suite fixture loader.

**Integration role**
- Acts as a “must-fail” input in serialization/parser tests, ensuring tokenizer/grammar checks are strict and case-sensitive.

**Risks**
- If parser incorrectly accepts lowercase `cdata`, conformance regression occurs.
- Error classification/location reporting could differ across parser modes.

**Study notes**
- Minimal file: one invalid markup feature plus simple trailing element content for isolation.


### `ibm19n02.xml`
**Purpose**
- Negative fixture to test malformed CDATA opening delimiter shape (extra `[` after `<![`).

**Important symbols/configuration**
- Same XML declaration + internal DTD as peers.
- Invalid construct: `<![[CDATA[This is a test]]>` (bracket sequence invalid for `CDStart`).

**Dependencies**
- XML well-formedness grammar for markup openers.
- Consumed by conformance test runner in `qxmlstream` auto tests.

**Integration role**
- Ensures parser rejects near-miss CDATA delimiter typos, not just keyword/case errors.

**Risks**
- Lenient scanners may mis-tokenize this as start of declaration + junk and continue.
- Potential variation in first reported error token due to lookahead strategy.

**Study notes**
- Useful contrast with `ibm19n01.xml`: keyword may look right, delimiter framing is wrong.


### `ibm19n03.xml`
**Purpose**
- Negative fixture to verify parser does not treat processing-instruction syntax as CDATA start.

**Important symbols/configuration**
- Same declaration and DTD baseline.
- Invalid construct: `<?[CDATA[This is a test]]>` (`<?` starts PI, making this illegal in context).

**Dependencies**
- XML tokenization rules distinguishing PI (`<?...?>`) from markup declarations (`<!...>`).
- Executed within Qt XML stream parser conformance tests.

**Integration role**
- Guards boundary between PI parsing and CDATA parsing paths in lexer/parser implementation.

**Risks**
- Parser might enter wrong state and produce confusing downstream errors instead of immediate failure.
- Could expose inconsistencies in PI termination/error recovery logic.

**Study notes**
- Complements other fixtures by changing leading sigil (`?` vs `!`) to test parser state dispatch.
