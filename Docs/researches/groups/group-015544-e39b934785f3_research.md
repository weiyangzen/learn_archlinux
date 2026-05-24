### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P47/ibm47n01.xml`
- **Purpose**: Negative XML conformance case (`not-wf`) targeting DTD element-decl grammar (Production 47 `children`).
- **Important symbols/config**: `<!ELEMENT aElement + >` uses quantifier `+` without a preceding `choice`/`seq` group, which is syntactically invalid.
- **Dependencies**: XML 1.0 DTD parser behavior in Qt’s `qxmlstream` test harness; external entity resolution is not needed here.
- **Integration role**: Ensures parser rejects malformed element content model declarations inside internal subset.
- **Risks**: A permissive parser may accept orphan quantifiers, weakening DTD grammar validation.
- **Study notes**: Error is structural (grammar shape), not semantic; useful for checking parser state machine after `Name` token.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P47/ibm47n02.xml`
- **Purpose**: Same class of negative DTD grammar test as `ibm47n01.xml`.
- **Important symbols/config**: `<!ELEMENT aElement * >` has orphan `*` quantifier (missing `choice|seq`).
- **Dependencies**: Same DTD parsing path in `qxmlstream`.
- **Integration role**: Confirms all repetition operators (`*` here) are validated in the same grammar position rules.
- **Risks**: Parser might special-case `*` differently from `+`/`?`, causing inconsistent rejection.
- **Study notes**: Good pairwise comparison with n01/n03 for operator-specific parser bugs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P47/ibm47n03.xml`
- **Purpose**: Third orphan-quantifier negative case for DTD `children`.
- **Important symbols/config**: `<!ELEMENT aElement ? >` uses `?` without required grouped content model.
- **Dependencies**: Same internal-subset DTD grammar parser.
- **Integration role**: Completes coverage of invalid standalone occurrence indicators (`+`, `*`, `?`).
- **Risks**: If accepted, optionality syntax could be parsed without base symbol, indicating broken token sequencing.
- **Study notes**: Together with n01/n02, this isolates quantifier-token handling from other grammar complexity.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P47/ibm47n04.xml`
- **Purpose**: Negative case for incorrect ordering/structure in element content model.
- **Important symbols/config**: `<!ELEMENT aElement *(a,a) >` places `*` before the group; valid grammar requires occurrence indicator after `choice|seq`.
- **Dependencies**: DTD parser with support for grouped sequences `(a,a)` and occurrence indicators.
- **Integration role**: Verifies parser enforces operator placement rules, not just token presence.
- **Risks**: A parser that tolerates prefix quantifiers could misinterpret model and accept malformed DTDs.
- **Study notes**: Distinct from n01-03 because a valid group exists, but quantifier position is invalid.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P47/ibm47n05.xml`
- **Purpose**: Negative DTD case for wrong ordering with `+` and choice group.
- **Important symbols/config**: `<!ELEMENT aElement +(a|a) >` uses prefix `+` before `(a|a)`; also includes `a`/`b` declarations though only `a` is referenced.
- **Dependencies**: DTD parsing for `choice` groups and occurrence indicators.
- **Integration role**: Cross-checks invalid operator placement in `choice` context (vs sequence in n04).
- **Risks**: Parser may recover incorrectly due to valid inner group syntax, masking error location.
- **Study notes**: The duplicated `a|a` is not the primary failure here; ordering of `+` is.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P47/ibm47n06.xml`
- **Purpose**: Negative lexical/grammar test for illegal keyword/operator in `children`.
- **Important symbols/config**: `<!ELEMENT aElement (a,a)^ >` uses `^`, which is not a valid XML DTD occurrence indicator.
- **Dependencies**: Token validation in DTD parser for allowed indicators (`?`, `*`, `+`) only.
- **Integration role**: Ensures parser rejects unknown trailing operator tokens after valid group syntax.
- **Risks**: If `^` is ignored or treated as recoverable noise, malformed DTDs could pass unexpectedly.
- **Study notes**: Useful for distinguishing strict tokenization failures from structural ordering failures in n04/n05.
