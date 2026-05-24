### `ibm48n01.xml`
- **Purpose:** Negative well-formedness test for DTD content particle grammar (`not-wf/P48`).
- **Key syntax under test:** `<!ELEMENT aElement ((a,a)|+) >` where `+` appears as a standalone branch after `|`.
- **Dependencies:** XML parser with DTD parsing enabled; this exercises production `[48] cp` validation.
- **Integration role:** Ensures `QXmlStream`/Qt XML conformance rejects malformed element declarations before document content parsing.
- **Risk if missed:** Parser may incorrectly accept invalid content models, causing standards non-compliance and inconsistent downstream validation.
- **Study note:** In `cp`, quantifiers (`? * +`) must follow a valid `Name`, `seq`, or `choice`, not appear alone.

### `ibm48n02.xml`
- **Purpose:** Negative test for missing `cp` operand.
- **Key syntax under test:** `<!ELEMENT aElement (*) >` where `*` has no preceding particle.
- **Dependencies:** DTD tokenizer/parser handling element content models.
- **Integration role:** Guards against permissive parsing of empty/degenerate particles.
- **Risk if missed:** Invalid DTDs could pass, masking authoring errors and breaking strict XML suite expectations.
- **Study note:** `*` is only valid as a suffix quantifier, never as a primary content particle.

### `ibm48n03.xml`
- **Purpose:** Negative test for malformed choice expression.
- **Key syntax under test:** `<!ELEMENT aElement (?|(a,a)|a) >` with `?` used as a branch before `|`.
- **Dependencies:** Grammar enforcement for grouped `choice`/`seq` particles.
- **Integration role:** Verifies rejection of illegal token ordering inside parenthesized models.
- **Risk if missed:** Parser might treat stray quantifiers as recoverable noise, diverging from XML WF rules.
- **Study note:** In choices, each branch must be a full `cp`; punctuation/quantifiers cannot substitute for one.

### `ibm48n04.xml`
- **Purpose:** Negative test for quantifier placement/order.
- **Key syntax under test:** `<!ELEMENT aElement (+(a,a)|a) >` where `+` precedes a group.
- **Dependencies:** DTD parser state machine for prefix vs suffix operator detection.
- **Integration role:** Confirms strict operator placement handling in element declarations.
- **Risk if missed:** Could introduce ambiguous parsing or accidental acceptance of non-XML grammars.
- **Study note:** `+` applies postfix to a completed particle, e.g. `(a,a)+`, not prefix.

### `ibm48n05.xml`
- **Purpose:** Negative test for wrong ordering in a sequence with grouped choice.
- **Key syntax under test:** `<!ELEMENT aElement (*(a|b),a) >` with leading `*` before `(a|b)`.
- **Dependencies:** DTD grammar checker across mixed `choice` + `seq` constructs.
- **Integration role:** Ensures parser rejects malformed composite particles, not just simple name cases.
- **Risk if missed:** Complex model parsing may become overly lenient compared with spec-conformant behavior.
- **Study note:** Valid form would be `((a|b)*,a)`; quantifier must follow the group it modifies.

### `ibm48n06.xml`
- **Purpose:** Negative test for invalid quantifier position before element name in sequence.
- **Key syntax under test:** `<!ELEMENT aElement (a, ?a) >`.
- **Dependencies:** Lexing/parsing of names and occurrence indicators in `seq`.
- **Integration role:** Catches prefix-quantifier misuse on named particles.
- **Risk if missed:** May allow non-standard shorthand that other XML processors reject.
- **Study note:** Correct usage is `a?`, not `?a`.

### `ibm48n07.xml`
- **Purpose:** Negative test for illegal character/operator in content particle.
- **Key syntax under test:** `<!ELEMENT aElement ( a^ | a ) >` where `^` is not valid in this grammar position.
- **Dependencies:** Token validation for DTD content model grammar.
- **Integration role:** Ensures invalid symbols are hard errors during DTD parse.
- **Risk if missed:** Parser could accept unsupported operators, leading to non-portable DTD behavior.
- **Study note:** Only XML-defined separators/operators (`|`, `,`, `?`, `*`, `+`, parentheses) are valid; `^` is not one of them.
