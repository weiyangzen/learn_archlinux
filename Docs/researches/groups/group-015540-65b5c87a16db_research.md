### `ibm45n01.xml`
- **Purpose**: Negative XML well-formedness case for `elementdecl` grammar (P45): missing element **Name** in a DTD declaration.
- **Key construct**: `<!ELEMENT (#PCDATA)>` inside internal subset.
- **Dependencies**: XML parser path that tokenizes/parses `<!DOCTYPE ... [ ... ]>` and validates DTD declaration syntax.
- **Integration role**: Ensures qxmlstream test harness flags malformed DTD declarations as not well-formed.
- **Risk focus**: Parser might misclassify this as a generic DTD error without precise location; robust diagnostics matter.
- **Study note**: Compare with cases that remove whitespace/contentspec to isolate which token is being rejected.

### `ibm45n02.xml`
- **Purpose**: Negative case for missing required whitespace between element name and content spec.
- **Key construct**: `<!ELEMENT aEle(#PCDATA)>` (no space before `(`).
- **Dependencies**: DTD lexical rules for `S` (required space) in `elementdecl`.
- **Integration role**: Verifies strict grammar enforcement, not permissive token joining.
- **Risk focus**: Lenient parsers may accept this as recoverable; conformance requires rejection.
- **Study note**: Useful for checking whether whitespace rules are enforced at lexer vs parser stage.

### `ibm45n03.xml`
- **Purpose**: Negative case for missing `contentspec` in `elementdecl`.
- **Key construct**: `<!ELEMENT root >`.
- **Dependencies**: DTD parser expecting `Name S contentspec S?` pattern.
- **Integration role**: Confirms parser does not accept empty declarations after valid keyword/name.
- **Risk focus**: Could be confused with duplicate declaration handling since `root` was declared earlier; expected failure should still be syntax-level.
- **Study note**: Distinguish syntax failure from semantic duplicate-element-decl behavior.

### `ibm45n04.xml`
- **Purpose**: Negative case missing both `contentspec` and separating whitespace pattern edge.
- **Key construct**: `<!ELEMENT root>`.
- **Dependencies**: Same DTD grammar path as above, but tighter token adjacency.
- **Integration role**: Strengthens rejection of compact malformed forms that some parsers might normalize.
- **Risk focus**: Error reporting may vary (unexpected `>` vs missing contentspec), but document must fail.
- **Study note**: Pair with `ibm45n03.xml` to verify consistent rejection across spacing variants.

### `ibm45n05.xml`
- **Purpose**: Negative case missing both **Name** and **contentspec**.
- **Key construct**: `<!ELEMENT >`.
- **Dependencies**: Earliest-stage `elementdecl` token expectation after keyword.
- **Integration role**: Baseline malformed declaration test for immediate grammar failure.
- **Risk focus**: Parser should fail fast without attempting speculative recovery.
- **Study note**: Good sentinel for validating “hard stop” behavior in strict mode.

### `ibm45n06.xml`
- **Purpose**: Negative case for wrong token ordering inside declaration.
- **Key construct**: `<!ELEMENT (#PCDATA) aElement >` (contentspec before name).
- **Dependencies**: Ordered production enforcement in DTD parser.
- **Integration role**: Confirms parser checks sequence, not just token presence.
- **Risk focus**: Token-type-only validators might incorrectly accept reordered declarations.
- **Study note**: Useful when auditing parser implementations that use permissive recursive descent shortcuts.

### `ibm45n07.xml`
- **Purpose**: Negative case for incorrect opening sequence of markup declaration.
- **Key construct**: `<ELEMENT aElement (#PCDATA)>` (missing `!` after `<`).
- **Dependencies**: Markup declaration recognizer in DTD internal subset.
- **Integration role**: Ensures parser distinguishes declaration syntax from normal markup starts.
- **Risk focus**: Lexer must not reinterpret this as text/content in DTD context.
- **Study note**: Tests very early delimiter validation before keyword matching.

### `ibm45n08.xml`
- **Purpose**: Negative case for wrong keyword casing (`Element`).
- **Key construct**: `<!Element aElement (#PCDATA)>`.
- **Dependencies**: Case-sensitive matching of XML declaration keywords.
- **Integration role**: Validates strict uppercase `ELEMENT` requirement.
- **Risk focus**: Case-insensitive handling would violate XML grammar.
- **Study note**: Pair with lowercase variant (`ibm45n09.xml`) to verify consistent keyword-case enforcement.

### `ibm45n09.xml`
- **Purpose**: Negative case for lowercase keyword (`element`).
- **Key construct**: `<!element aElement (#PCDATA)>`.
- **Dependencies**: Same case-sensitive keyword path as above.
- **Integration role**: Confirms parser rejects non-exact keyword spellings in DTD declarations.
- **Risk focus**: Locale/case-folding bugs could accidentally accept lowercase tokens.
- **Study note**: Together with `ibm45n08.xml`, provides coverage of mixed/lower case keyword rejection for P45.
