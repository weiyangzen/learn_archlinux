### `ibm15n01.xml`
- **Purpose:** Negative XML well-formedness case (`not-wf/P15`) to verify parser rejection of an invalid comment form.
- **Important symbols/config:** XML declaration; internal DTD with `student` element as `(#PCDATA)`; malformed markup `<!------>` after a normal comment.
- **Dependencies:** XML 1.0 comment-tokenization rules (comment syntax is strict); test harness that expects parse failure.
- **Integration role:** Conformance input for Qt `qxmlstream` auto tests under IBM XML Test Suite imports; should trigger a well-formedness error before/around document element processing.
- **Risks:** Some parsers may incorrectly accept edge-case hyphen runs in comments, causing false pass.
- **Study notes:** Useful for checking exact handling of `<!...>` constructs that resemble comments but are not valid XML comment productions.

### `ibm15n02.xml`
- **Purpose:** Negative case for unterminated/malformed comment closing sequence.
- **Important symbols/config:** Same XML+DTD scaffold; problematic line `<!-- Student's name ->` (uses `->` instead of `-->`), then `student` element.
- **Dependencies:** XML lexer/parser comment termination logic; error reporting for unclosed comment state.
- **Integration role:** Ensures `qxmlstream` does not continue normal tokenization after malformed comment close.
- **Risks:** Parser recovery behavior could differ (EOF/unclosed comment vs generic syntax error), affecting expected diagnostics.
- **Study notes:** Good probe for state-machine correctness when nearly-correct closing delimiter appears.

### `ibm15n03.xml`
- **Purpose:** Negative case for malformed comment opening delimiter.
- **Important symbols/config:** Same scaffold; invalid opener `<!- student file-1 -->` (single hyphen after `<!`).
- **Dependencies:** XML markup declaration parsing and strict `<!--` recognition.
- **Integration role:** Confirms parser rejects pseudo-comment declarations rather than treating as valid comment or other declaration.
- **Risks:** Loose SGML-like handling in non-strict parsers could misclassify this input.
- **Study notes:** Distinguishes invalid *start delimiter* handling from invalid close delimiter cases.

### `ibm15n04.xml`
- **Purpose:** Negative case for comment not properly terminated before end of file/content.
- **Important symbols/config:** Same scaffold; starts comment `<!--student phone number 408-777-8888 ` and never closes with `-->`; then `student` element line.
- **Dependencies:** Comment scanning across line breaks and EOF detection for unfinished comments.
- **Integration role:** Validates that unfinished comments in prolog/content are fatal well-formedness errors in Qt XML stream parsing.
- **Risks:** Error position may vary by parser implementation, which can make strict baseline matching brittle.
- **Study notes:** Complements `ibm15n02.xml`: both unclosed-comment class, but this one lacks any attempted close token.
