### `ibm58n01.xml`
- **Purpose:** Negative test for XML Production 58 (`NOTATION` attribute type syntax) with incorrect keyword casing.
- **Key syntax/symbols:** `<!ATTLIST one attr notation (this) #IMPLIED>` uses lowercase `notation` instead of required `NOTATION`.
- **Dependencies:** DTD/doctype parser, case-sensitive keyword handling, ATTLIST grammar checks.
- **Integration role:** In `.../not-wf/P58/`; should be rejected during DTD parse in Qt `qxmlstream` XML conformance runs.
- **Risk focus:** Parsers that treat DTD keywords case-insensitively may incorrectly accept it.
- **Study note:** Confirms strict lexical matching of reserved DTD tokens.

### `ibm58n02.xml`
- **Purpose:** Negative Production 58 test for malformed `NOTATION` type declaration.
- **Key syntax/symbols:** `<!ATTLIST one attr NOTATION this) #IMPLIED>` is missing the opening `(` before notation names.
- **Dependencies:** ATTLIST parser state machine around `NOTATION` + parenthesized name group.
- **Integration role:** Expected parse failure in not-well-formed test corpus.
- **Risk focus:** Error recovery could skip missing delimiter and continue incorrectly.
- **Study note:** Good case for delimiter expectation immediately after `NOTATION`.

### `ibm58n03.xml`
- **Purpose:** Negative test for empty `NOTATION` name group.
- **Key syntax/symbols:** `<!ATTLIST one attr NOTATION () #IMPLIED>` has no names inside parentheses.
- **Dependencies:** Grammar enforcement that at least one `Name` is required.
- **Integration role:** Guards against accepting degenerate/empty notation lists.
- **Risk focus:** Lenient implementations may treat empty list as “no restriction.”
- **Study note:** Verifies non-empty content rule of the name group.

### `ibm58n04.xml`
- **Purpose:** Negative test for unclosed `NOTATION` name group.
- **Key syntax/symbols:** `<!ATTLIST one attr NOTATION (this #IMPLIED>` missing `)`.
- **Dependencies:** Parenthesis balancing and token boundary handling in DTD parsing.
- **Integration role:** Ensures malformed ATTLIST declaration aborts parse.
- **Risk focus:** Incorrect recovery may consume `#IMPLIED` as part of notation list.
- **Study note:** Useful for checking error position reporting around missing close paren.

### `ibm58n05.xml`
- **Purpose:** Negative test for wrong token ordering in ATTLIST type declaration.
- **Key syntax/symbols:** `<!ATTLIST one attr (this) NOTATION #IMPLIED>` places `(this)` before `NOTATION`.
- **Dependencies:** Strict production ordering for attribute type grammar.
- **Integration role:** Confirms parser rejects structurally permuted but “similar-looking” declarations.
- **Risk focus:** Parsers that loosely reorder tokens could accept invalid DTD syntax.
- **Study note:** Distinguishes sequence-sensitive grammar from token-presence checks.

### `ibm58n06.xml`
- **Purpose:** Negative test for invalid separator in `NOTATION` name list.
- **Key syntax/symbols:** `NOTATION (this,that)` uses comma; Production 58 expects alternation separator (pipe).
- **Dependencies:** Name-list parser and separator token validation.
- **Integration role:** Ensures lexical acceptance does not drift toward comma-separated enum behavior.
- **Risk focus:** Confusion between enumeration-like parsing and `NOTATION` grammar.
- **Study note:** Good discriminator between `|` vs `,` handling.

### `ibm58n07.xml`
- **Purpose:** Negative test for missing required whitespace after `NOTATION`.
- **Key syntax/symbols:** `NOTATION(this)` has no space between keyword and `(`.
- **Dependencies:** XML DTD tokenizer rules for required `S` in Production 58.
- **Integration role:** Validates strict whitespace conformance in keyword-based productions.
- **Risk focus:** Tokenizers that permit optional space here may over-accept.
- **Study note:** Targets whitespace sensitivity rather than delimiter/content errors.

### `ibm58n08.xml`
- **Purpose:** Negative test for quoted notation names in `NOTATION` list.
- **Key syntax/symbols:** `NOTATION ("this")` uses a string literal; grammar requires `Name` tokens, not quoted text.
- **Dependencies:** Name token classification vs literal parsing in DTD context.
- **Integration role:** Prevents accidental acceptance of string-like forms inside notation type lists.
- **Risk focus:** Parsers reusing generic literal parsing may mis-handle this case.
- **Study note:** Confirms distinction between XML names and quoted attribute values inside declarations.
