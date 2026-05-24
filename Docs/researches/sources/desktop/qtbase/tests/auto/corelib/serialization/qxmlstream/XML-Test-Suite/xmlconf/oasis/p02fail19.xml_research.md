# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail19.xml

Source group: `group-015948-6c4646507fdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/e2.xml`
- **Purpose:** Errata E2 validity case for duplicate tokens in an enumeration.
- **Key symbols/config:** `<!ATTLIST el at (one|two|two) #IMPLIED>` (duplicate `two`), instance `<e1 at="two"/>`.
- **Dependencies/integration/risk/study:** Consumed via `oasis.xml` test `o-e2`; checks validating-parser behavior vs mere well-formedness (also note element-name mismatch `el` vs `e1`, so parser error classification can vary).

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/oasis.xml`
- **Purpose:** Master manifest for OASIS/NIST XML conformance cases (valid/invalid/not-wf/error).
- **Key symbols/config:** `<TEST>` entries with `TYPE`, `SECTIONS`, `ID`, `URI`, optional `ENTITIES="parameter"` and `NAMESPACE='no'`.
- **Dependencies/integration/risk/study:** Drives harness discovery and expected outcome mapping for all sibling `p*.xml/.dtd`; risk is misinterpreting `invalid` (validity) vs `not-wf` (syntax/wf), especially for non-validating parsers.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p01fail1.xml`
- **Purpose:** `not-wf` case: content after document element.
- **Key symbols/config:** Trailing comments/PIs after root.
- **Dependencies/integration/risk/study:** Standalone; ensures parser rejects extra top-level content after root close.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p01fail2.xml`
- **Purpose:** `not-wf` case: comment before XML declaration.
- **Key symbols/config:** `<!--bad comment--><?xml ...?>`.
- **Dependencies/integration/risk/study:** Standalone; tests prolog ordering constraints.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p01fail3.xml`
- **Purpose:** `not-wf` case: multiple document elements.
- **Key symbols/config:** `<doc/><bad/>` plus trailing misc.
- **Dependencies/integration/risk/study:** Standalone; validates single-root rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p01fail4.xml`
- **Purpose:** `not-wf` case: incomplete document element.
- **Key symbols/config:** Only `<doc>` start tag.
- **Dependencies/integration/risk/study:** EOF error path coverage.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p01pass1.xml`
- **Purpose:** `invalid` bucket sanity case with minimal well-formed document.
- **Key symbols/config:** Nested `<a><b><c/></b></a>`.
- **Dependencies/integration/risk/study:** Standalone; ensures parser accepts basic tree.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p01pass2.xml`
- **Purpose:** `valid` case with full prolog misc + internal subset + post-root misc.
- **Key symbols/config:** Multiple pre-root PI/comments, `DOCTYPE` with element declarations.
- **Dependencies/integration/risk/study:** Exercises permissive `Misc*` placement around prolog/root.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p01pass3.xml`
- **Purpose:** `invalid` bucket case: legal post-root misc.
- **Key symbols/config:** Root followed by repeated comments/PIs.
- **Dependencies/integration/risk/study:** Distinguishes allowed trailing `Misc` from second root element.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail1.xml`
- **Purpose:** Illegal character test in document content.
- **Key symbols/config:** UTF-16-like bytes with disallowed control code (NUL case).
- **Dependencies/integration/risk/study:** Encoding-sensitive; verifies XML Char production rejection.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail10.xml`
- **Purpose:** Illegal XML char in content.
- **Key symbols/config:** Injected control `0x0B`.
- **Dependencies/integration/risk/study:** Same family as `p02fail*`; parser must reject.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail11.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x0C`.
- **Dependencies/integration/risk/study:** Char-range compliance.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail12.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x0E`.
- **Dependencies/integration/risk/study:** Ensures non-whitespace C0 controls fail.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail13.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x0F`.
- **Dependencies/integration/risk/study:** Same integration role.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail14.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x10`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail15.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x11`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail16.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x12`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail17.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x13`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail18.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x14`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail19.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x15`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail2.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x01`.
- **Dependencies/integration/risk/study:** Same family; non-printable low-range char rejection.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail20.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x16`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail21.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x17`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail22.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x18`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail23.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x19`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail24.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x1A`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail25.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x1B`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail26.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x1C`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail27.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x1D`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail28.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x1E`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail29.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x1F`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail3.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x02`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail30.xml`
- **Purpose:** Illegal character reference-bytes test in UTF-16 stream.
- **Key symbols/config:** Shows invalid high-range bytes (`��`) embedded.
- **Dependencies/integration/risk/study:** Parser must reject non-XML char/bad code unit.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail31.xml`
- **Purpose:** Companion illegal-char UTF-16 case.
- **Key symbols/config:** Similar invalid bytes sequence (`��`) variant.
- **Dependencies/integration/risk/study:** Catches edge decoding/char validation gaps.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail4.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x03`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail5.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x04`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail6.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x05`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail7.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x06`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail8.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x07`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p02fail9.xml`
- **Purpose:** Illegal char test.
- **Key symbols/config:** Control `0x08`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail1.xml`
- **Purpose:** Illegal leading whitespace-char class test (`S` production).
- **Key symbols/config:** Leading NUL before `<doc/>`.
- **Dependencies/integration/risk/study:** Reject non-`S` control before prolog.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail10.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading vertical tab.
- **Dependencies/integration/risk/study:** Confirms only XML whitespace chars are allowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail11.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading form feed.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail12.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x0E`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail13.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x0F`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail14.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x10`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail15.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x11`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail16.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x12`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail17.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x13`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail18.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x14`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail19.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x15`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail2.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x01`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail20.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x16`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail21.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x17`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail22.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x18`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail23.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x19`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail24.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x1A`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail25.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x1B`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail26.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x1C`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail27.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x1D`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail28.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x1E`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail29.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x1F`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail3.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x02`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail4.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x03`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail5.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x04`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail7.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x06`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail8.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x07`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03fail9.xml`
- **Purpose:** Invalid `S` char test.
- **Key symbols/config:** Leading control `0x08`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p03pass1.xml`
- **Purpose:** Valid `S` characters before root.
- **Key symbols/config:** Leading tab/newline/space before `<doc/>`.
- **Dependencies/integration/risk/study:** Confirms parser accepts XML whitespace as prolog `S`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p04fail1.xml`
- **Purpose:** `NameChar` rejection test.
- **Key symbols/config:** `<A@/>` (`@` invalid in XML 1.0 name).
- **Dependencies/integration/risk/study:** Validates tokenizer’s name character table.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p04fail2.xml`
- **Purpose:** Invalid name char test.
- **Key symbols/config:** `<A#/>`.
- **Dependencies/integration/risk/study:** Same as above.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p04fail3.xml`
- **Purpose:** Invalid name char test.
- **Key symbols/config:** `<A$/>`.
- **Dependencies/integration/risk/study:** Same as above.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p04pass1.xml`
- **Purpose:** Valid name-char coverage sample.
- **Key symbols/config:** Names include ASCII letters, digits after first char, `. - :`, combining mark and extender.
- **Dependencies/integration/risk/study:** Good reference for XML 1.0 name lexical boundaries.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p05fail1.xml`
- **Purpose:** Invalid `NameStartChar` test.
- **Key symbols/config:** `<0A/>` starts with digit.
- **Dependencies/integration/risk/study:** Ensures start-char restrictions enforced.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p05fail2.xml`
- **Purpose:** Invalid start char.
- **Key symbols/config:** `<.A/>`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p05fail3.xml`
- **Purpose:** Invalid start char.
- **Key symbols/config:** `<-A/>`.
- **Dependencies/integration/risk/study:** Same family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p05fail4.xml`
- **Purpose:** Invalid start char (combining mark).
- **Key symbols/config:** `<̀A/>`.
- **Dependencies/integration/risk/study:** Unicode-start edge case.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p05fail5.xml`
- **Purpose:** Invalid start char (extender).
- **Key symbols/config:** `<·A/>`.
- **Dependencies/integration/risk/study:** Unicode-start edge case.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p05pass1.xml`
- **Purpose:** Valid start-char constructions.
- **Key symbols/config:** Names starting with letter, `_`, and `:`.
- **Dependencies/integration/risk/study:** Namespace-aware parsers may treat `:` specially but lexical acceptance still required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p06fail1.xml`
- **Purpose:** Invalid `IDREFS` value needing at least one `Name`.
- **Key symbols/config:** DTD declares `refs IDREFS #REQUIRED`; instance uses `refs=""`.
- **Dependencies/integration/risk/study:** Depends on DTD validation; non-validating parsers may miss this.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p06pass1.xml`
- **Purpose:** Valid `IDREFS` forms with whitespace-separated names.
- **Key symbols/config:** `refs="A1 A2 A3"`, newline/tab-separated variants.
- **Dependencies/integration/risk/study:** Requires tokenization normalization in attribute value processing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p07pass1.xml`
- **Purpose:** Valid Nmtoken alternatives in an enumerated attribute type.
- **Key symbols/config:** `att (0|35a|A|-a|:a|a:|.|_a)`.
- **Dependencies/integration/risk/study:** Distinguishes `Nmtoken` (looser) from `Name`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p08fail1.xml`
- **Purpose:** Invalid `NMTOKENS` attribute value (empty list).
- **Key symbols/config:** `att NMTOKENS`; value `""`.
- **Dependencies/integration/risk/study:** Validity-only; non-validating parsers may accept.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p08fail2.xml`
- **Purpose:** Invalid token inside `NMTOKENS`.
- **Key symbols/config:** `abc / def` includes illegal `/`.
- **Dependencies/integration/risk/study:** Token lexical check in validating mode.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p08pass1.xml`
- **Purpose:** Valid `NMTOKENS` values including whitespace normalization cases.
- **Key symbols/config:** single token, multi-token with punctuation allowed in Nmtoken.
- **Dependencies/integration/risk/study:** Confirms attribute-value normalization path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09fail1.dtd`
- **Purpose:** Bad parameter entity value containing raw `%`.
- **Key symbols/config:** `<!ENTITY % ent1 "asdf%">`.
- **Dependencies/integration/risk/study:** Used by `p09fail1.xml`; should fail EntityValue rules.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09fail1.xml`
- **Purpose:** Loads external DTD with invalid PE definition.
- **Key symbols/config:** `SYSTEM "p09fail1.dtd"`.
- **Dependencies/integration/risk/study:** External-entity resolution required to reproduce failure.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09fail2.dtd`
- **Purpose:** Bad parameter entity value containing raw `&`.
- **Key symbols/config:** `<!ENTITY % ent1 "asdf&">`.
- **Dependencies/integration/risk/study:** Used by `p09fail2.xml`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09fail2.xml`
- **Purpose:** Wrapper for invalid external DTD entity value.
- **Key symbols/config:** `SYSTEM "p09fail2.dtd"`.
- **Dependencies/integration/risk/study:** Requires loading external subset.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09fail3.xml`
- **Purpose:** Incomplete character reference in entity value.
- **Key symbols/config:** `<!ENTITY % ent1 "asdf&#65">` (missing `;`).
- **Dependencies/integration/risk/study:** Internal subset syntax error path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09fail4.xml`
- **Purpose:** Mismatched quote in entity literal.
- **Key symbols/config:** `'a">`.
- **Dependencies/integration/risk/study:** Quote-balance lexer check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09fail5.xml`
- **Purpose:** Mismatched quote in entity literal (inverse form).
- **Key symbols/config:** `"a'>`.
- **Dependencies/integration/risk/study:** Same quote handling edge.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09pass1.dtd`
- **Purpose:** Stress-valid entity values where markup-like text is data.
- **Key symbols/config:** `%ent3` includes pseudo-markup, char refs, and entity refs.
- **Dependencies/integration/risk/study:** Used by `p09pass1.xml`; checks parser doesn’t treat entity literal content as markup.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p09pass1.xml`
- **Purpose:** External DTD validity load for EntityValue positive case.
- **Key symbols/config:** `SYSTEM "p09pass1.dtd"`.
- **Dependencies/integration/risk/study:** External subset loading needed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p10fail1.xml`
- **Purpose:** Invalid attribute value containing raw `<`.
- **Key symbols/config:** `a="1 < 2"`.
- **Dependencies/integration/risk/study:** Core attribute scanner rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p10fail2.xml`
- **Purpose:** Invalid attribute value containing raw `&`.
- **Key symbols/config:** `a="1 &"`.
- **Dependencies/integration/risk/study:** Entity opener requires complete reference.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p10fail3.xml`
- **Purpose:** Mismatched quotes in attribute value.
- **Key symbols/config:** starts `'` ends `"`.
- **Dependencies/integration/risk/study:** Lexer robustness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p10pass1.xml`
- **Purpose:** Valid complex attribute values with escaped quotes/entities.
- **Key symbols/config:** Uses `&#34;`, `&#39;`, punctuation/`?>%`.
- **Dependencies/integration/risk/study:** Good study case for where escaping is required vs literal allowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p11fail1.xml`
- **Purpose:** Invalid system literal quote mismatch in NOTATION declaration.
- **Key symbols/config:** `SYSTEM 'a">`.
- **Dependencies/integration/risk/study:** DTD declaration literal syntax check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p11fail2.xml`
- **Purpose:** Invalid system literal with broken quoting.
- **Key symbols/config:** `SYSTEM """>`.
- **Dependencies/integration/risk/study:** Same parsing path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p11pass1.xml`
- **Purpose:** Valid system literals with many unusual allowed chars.
- **Key symbols/config:** Notations `not1..not4` include `%`, `&`, quotes, whitespace.
- **Dependencies/integration/risk/study:** Tests literal grammar, not resource resolvability.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12fail1.xml`
- **Purpose:** Invalid PublicID containing forbidden `"` character.
- **Key symbols/config:** `PUBLIC '"'"`.
- **Dependencies/integration/risk/study:** PublicIDChar set enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12fail2.xml`
- **Purpose:** Invalid PublicID containing backslash.
- **Key symbols/config:** `PUBLIC "\\"`.
- **Dependencies/integration/risk/study:** Public ID lexical restriction.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12fail3.xml`
- **Purpose:** Invalid entity reference in PublicID literal.
- **Key symbols/config:** `PUBLIC "&x;"`.
- **Dependencies/integration/risk/study:** References not interpreted/allowed there.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12fail4.xml`
- **Purpose:** Invalid `>` in PublicID.
- **Key symbols/config:** `PUBLIC ">"`.
- **Dependencies/integration/risk/study:** PublicIDChar exclusion.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12fail5.xml`
- **Purpose:** Invalid `<` in PublicID.
- **Key symbols/config:** `PUBLIC "<"`.
- **Dependencies/integration/risk/study:** Same class.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12fail6.xml`
- **Purpose:** Invalid `&amp;` use in PublicID literal.
- **Key symbols/config:** `PUBLIC "&amp;"`.
- **Dependencies/integration/risk/study:** Entity-style text disallowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12fail7.xml`
- **Purpose:** Invalid tab in PublicID.
- **Key symbols/config:** Public literal contains actual tab.
- **Dependencies/integration/risk/study:** Important subtlety: space/newline allowed, tab not.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p12pass1.xml`
- **Purpose:** Valid public IDs with allowed punctuation/letters/digits.
- **Key symbols/config:** Three NOTATION PUBLIC examples with legal char set.
- **Dependencies/integration/risk/study:** Reference baseline for PublicIDChar.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p14fail1.xml`
- **Purpose:** Invalid character data containing raw `<`.
- **Key symbols/config:** `<doc>< </doc>`.
- **Dependencies/integration/risk/study:** CharData delimiter rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p14fail2.xml`
- **Purpose:** Invalid character data containing raw `&`.
- **Key symbols/config:** `<doc>& </doc>`.
- **Dependencies/integration/risk/study:** Must be char/entity reference.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p14fail3.xml`
- **Purpose:** Invalid `]]>` in character data.
- **Key symbols/config:** `a]]>b`.
- **Dependencies/integration/risk/study:** Ensures CDATA close marker forbidden in normal CharData.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p14pass1.xml`
- **Purpose:** Valid character data with escaped markup-like sequences.
- **Key symbols/config:** Uses `&lt;`, `&#60;`, `&amp;`.
- **Dependencies/integration/risk/study:** Good contrast to `p14fail*`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p15fail1.xml`
- **Purpose:** Invalid comment ending pattern.
- **Key symbols/config:** `<!--a--->`.
- **Dependencies/integration/risk/study:** Reject adjacent/trailing hyphen patterns.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p15fail2.xml`
- **Purpose:** Invalid comment with repeated `--` inside.
- **Key symbols/config:** `<!-- -- -- -->`.
- **Dependencies/integration/risk/study:** XML comment grammar strictness vs SGML.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p15fail3.xml`
- **Purpose:** Invalid triple-hyphen style comment content.
- **Key symbols/config:** `<!-- --- -->`.
- **Dependencies/integration/risk/study:** Same rule path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p15pass1.xml`
- **Purpose:** Valid comments containing markup-looking text/newlines.
- **Key symbols/config:** Complex multiline comment and empty comment `<!---->`.
- **Dependencies/integration/risk/study:** Confirms parser treats interior as plain data unless `--` violation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p16fail1.xml`
- **Purpose:** Invalid PI target reserved name.
- **Key symbols/config:** `<?xml?>` PI used (illegal target).
- **Dependencies/integration/risk/study:** Case-insensitive reserved target handling.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p16fail2.xml`
- **Purpose:** Invalid PI without target.
- **Key symbols/config:** `<??>`.
- **Dependencies/integration/risk/study:** PI grammar minimal form check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p16fail3.xml`
- **Purpose:** Invalid PI due to missing required whitespace after target.
- **Key symbols/config:** `<?pitarget+++?>`.
- **Dependencies/integration/risk/study:** Distinguishes target token from PI data.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p16pass1.xml`
- **Purpose:** Valid PI forms including empty data and whitespace before `?>`.
- **Key symbols/config:** multiple PI variants, including multiline.
- **Dependencies/integration/risk/study:** Useful PI lexer reference.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p16pass2.xml`
- **Purpose:** Valid PI containing single quote in data.
- **Key symbols/config:** `<?pitarget '?>`.
- **Dependencies/integration/risk/study:** Quotes have no special PI-data meaning.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p16pass3.xml`
- **Purpose:** Valid PI containing double quote in data.
- **Key symbols/config:** `<?pitarget "?>`.
- **Dependencies/integration/risk/study:** Same as above.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p18fail1.xml`
- **Purpose:** Invalid CDATA start delimiter spacing.
- **Key symbols/config:** `<![ CDATA[a]]>`.
- **Dependencies/integration/risk/study:** Exact delimiter tokenization.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p18fail2.xml`
- **Purpose:** Invalid CDATA delimiter spacing variant.
- **Key symbols/config:** `<![CDATA [a]]>`.
- **Dependencies/integration/risk/study:** Same lexical strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p18fail3.xml`
- **Purpose:** Invalid nested CDATA attempt.
- **Key symbols/config:** Inner `<![CDATA[` appears within CDATA.
- **Dependencies/integration/risk/study:** Parser must terminate on first `]]>` only; no nesting semantics.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p18pass1.xml`
- **Purpose:** Valid CDATA with tricky sequences and adjacent sections.
- **Key symbols/config:** Multiple CDATA blocks, literal `]]` fragments.
- **Dependencies/integration/risk/study:** Good tokenizer stress case around CDATA boundaries.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22fail1.xml`
- **Purpose:** `not-wf` case claiming illegal leading `S` before prolog.
- **Key symbols/config:** Blank line before XML declaration.
- **Dependencies/integration/risk/study:** Historically tests strict prolog-start interpretation; parser behavior may vary.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22fail2.xml`
- **Purpose:** XML declaration placed after doctype.
- **Key symbols/config:** `DOCTYPE` precedes `<?xml ...?>`.
- **Dependencies/integration/risk/study:** Must reject declaration ordering violation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22pass1.xml`
- **Purpose:** Valid minimal document without XML declaration.
- **Key symbols/config:** `<doc/>`.
- **Dependencies/integration/risk/study:** Baseline prolog-optional behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22pass2.xml`
- **Purpose:** Valid document with XML declaration only.
- **Key symbols/config:** `<?xml version="1.0"?>`.
- **Dependencies/integration/risk/study:** Baseline decl path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22pass3.xml`
- **Purpose:** Valid prolog with misc between declaration and root.
- **Key symbols/config:** comment + PI before root.
- **Dependencies/integration/risk/study:** Exercises `Misc*` handling.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22pass4.xml`
- **Purpose:** Valid prolog including XML decl + doctype + misc.
- **Key symbols/config:** Internal subset with `<!ELEMENT doc EMPTY>`.
- **Dependencies/integration/risk/study:** Multi-stage prolog parse integration.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22pass5.xml`
- **Purpose:** Valid prolog with doctype but no XML declaration.
- **Key symbols/config:** comments/PIs around doctype.
- **Dependencies/integration/risk/study:** Decl optional, doctype allowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p22pass6.xml`
- **Purpose:** Valid compact prolog without required separating whitespace between decls.
- **Key symbols/config:** declaration, doctype, root contiguous.
- **Dependencies/integration/risk/study:** Token boundary handling without prettified spacing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23fail1.xml`
- **Purpose:** Invalid XML declaration target case.
- **Key symbols/config:** `<?XML ...?>` uppercase.
- **Dependencies/integration/risk/study:** Declaration must be lowercase `xml`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23fail2.xml`
- **Purpose:** Missing required `version` in XML declaration.
- **Key symbols/config:** only `encoding`.
- **Dependencies/integration/risk/study:** XMLDecl production enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23fail3.xml`
- **Purpose:** XMLDecl attributes wrong order.
- **Key symbols/config:** `encoding` before `version`.
- **Dependencies/integration/risk/study:** Attribute order is fixed in XML declaration grammar.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23fail4.xml`
- **Purpose:** XMLDecl attributes wrong order (standalone before encoding).
- **Key symbols/config:** `version`, `standalone`, `encoding`.
- **Dependencies/integration/risk/study:** Tests strict ordering rules.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23fail5.xml`
- **Purpose:** Unterminated/invalid XML declaration syntax.
- **Key symbols/config:** `<?xml version="1.0">` (missing `?>`).
- **Dependencies/integration/risk/study:** Delimiter correctness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23pass1.xml`
- **Purpose:** Canonical valid XML declaration with version.
- **Key symbols/config:** `version="1.0"`.
- **Dependencies/integration/risk/study:** Positive control.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23pass2.xml`
- **Purpose:** Valid XML declaration with encoding.
- **Key symbols/config:** `version` then `encoding`.
- **Dependencies/integration/risk/study:** Confirms optional encoding clause.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23pass3.xml`
- **Purpose:** Valid XML declaration with standalone.
- **Key symbols/config:** `standalone="yes"`.
- **Dependencies/integration/risk/study:** Confirms optional standalone clause.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p23pass4.xml`
- **Purpose:** Valid full XML declaration ordering.
- **Key symbols/config:** `version`, `encoding`, `standalone`.
- **Dependencies/integration/risk/study:** Completes positive order matrix.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p24fail1.xml`
- **Purpose:** Quote mismatch in VersionInfo.
- **Key symbols/config:** starts `'` ends `"`.
- **Dependencies/integration/risk/study:** Attribute-like quoting rules in XMLDecl.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p24fail2.xml`
- **Purpose:** Opposite quote mismatch in VersionInfo.
- **Key symbols/config:** starts `"` ends `'`.
- **Dependencies/integration/risk/study:** Same parser branch.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p24pass1.xml`
- **Purpose:** Valid VersionInfo with double quotes.
- **Key symbols/config:** canonical form.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p24pass2.xml`
- **Purpose:** Valid VersionInfo with single quotes.
- **Key symbols/config:** `version='1.0'`.
- **Dependencies/integration/risk/study:** Quote-type flexibility.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p24pass3.xml`
- **Purpose:** Valid whitespace-flexible VersionInfo formatting.
- **Key symbols/config:** multiline around `version = '1.0'`.
- **Dependencies/integration/risk/study:** Lexer tolerance for `S`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p24pass4.xml`
- **Purpose:** Valid spaces around equals in VersionInfo.
- **Key symbols/config:** `version = '1.0'`.
- **Dependencies/integration/risk/study:** Confirms optional `S` around `=`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p25fail1.xml`
- **Purpose:** Invalid comment insertion inside VersionInfo.
- **Key symbols/config:** `version <!--bad comment--> ="1.0"`.
- **Dependencies/integration/risk/study:** Grammar disallows comments within declaration pseudo-attribute.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p25pass1.xml`
- **Purpose:** Valid minimal VersionInfo without extra spacing.
- **Key symbols/config:** `version="1.0"`.
- **Dependencies/integration/risk/study:** Positive counterpart.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p25pass2.xml`
- **Purpose:** Valid VersionInfo with extensive whitespace.
- **Key symbols/config:** multiline `version = "1.0"`.
- **Dependencies/integration/risk/study:** Robust whitespace handling.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p26fail1.xml`
- **Purpose:** Invalid `VersionNum` character.
- **Key symbols/config:** `version="1.0?"`.
- **Dependencies/integration/risk/study:** Version token char-class check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p26fail2.xml`
- **Purpose:** Invalid `VersionNum` character.
- **Key symbols/config:** `version="1.0^"`.
- **Dependencies/integration/risk/study:** Same grammar path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p26pass1.xml`
- **Purpose:** Required-valid version value for XML 1.0 conformance.
- **Key symbols/config:** `version="1.0"` plus explanatory comment.
- **Dependencies/integration/risk/study:** Conformance note: processors may reject unknown versions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p27fail1.xml`
- **Purpose:** Invalid `Misc` item in prolog.
- **Key symbols/config:** raw char reference `&#32;` between declaration and root.
- **Dependencies/integration/risk/study:** `Misc` allows comment/PI/S only, not references.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p27pass1.xml`
- **Purpose:** Valid comment-as-Misc example.
- **Key symbols/config:** comment after XML declaration.
- **Dependencies/integration/risk/study:** Positive `Misc` token class.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p27pass2.xml`
- **Purpose:** Valid PI-as-Misc example.
- **Key symbols/config:** `<?pi?>` before root.
- **Dependencies/integration/risk/study:** Positive `Misc` token class.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p27pass3.xml`
- **Purpose:** Valid whitespace-only Misc.
- **Key symbols/config:** blank lines/spaces between decl and root.
- **Dependencies/integration/risk/study:** Confirms `S` accepted in `Misc`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p27pass4.xml`
- **Purpose:** Mixed valid `Misc*` sequence stress case.
- **Key symbols/config:** interleaved PI/comment/whitespace before root.
- **Dependencies/integration/risk/study:** Parser should accept repeated arbitrary order.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28fail1.xml`
- **Purpose:** Invalid content inside DTD internal subset.
- **Key symbols/config:** `<doc/>` placed within `DOCTYPE [...]`.
- **Dependencies/integration/risk/study:** DTD allows declarations only.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28pass1.xml`
- **Purpose:** Valid doctype with flexible whitespace/newlines.
- **Key symbols/config:** Split `<!DOCTYPE doc [ ... ]>`.
- **Dependencies/integration/risk/study:** Positive doctype lexical tolerance.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28pass2.xml`
- **Purpose:** Duplicate positive doctype-whitespace case.
- **Key symbols/config:** same as `p28pass1`.
- **Dependencies/integration/risk/study:** Likely redundancy for harness consistency.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28pass3.xml`
- **Purpose:** Valid internal subset using parameter entity indirection.
- **Key symbols/config:** `%eldecl;` expands to element declaration.
- **Dependencies/integration/risk/study:** Tests PE expansion order/placement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28pass4.dtd`
- **Purpose:** External subset containing element declaration.
- **Key symbols/config:** `<!ELEMENT doc EMPTY>`.
- **Dependencies/integration/risk/study:** Loaded by `p28pass4.xml`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28pass4.xml`
- **Purpose:** Valid doctype with external subset.
- **Key symbols/config:** `SYSTEM "p28pass4.dtd"`.
- **Dependencies/integration/risk/study:** Requires external DTD resolution.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28pass5.dtd`
- **Purpose:** External subset referencing PE declared in internal subset.
- **Key symbols/config:** `%rootdecl;`.
- **Dependencies/integration/risk/study:** Works with `p28pass5.xml`; order-sensitive PE declaration rule test.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p28pass5.xml`
- **Purpose:** Valid combined internal/external subset with PE.
- **Key symbols/config:** internal `%rootdecl` declaration, external `%rootdecl;` use.
- **Dependencies/integration/risk/study:** Critical integration test for subset merge and PE scope.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p29fail1.xml`
- **Purpose:** Invalid unknown markup declaration.
- **Key symbols/config:** `<!DUNNO ...>`.
- **Dependencies/integration/risk/study:** Parser must reject unknown DTD decl types.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p29pass1.xml`
- **Purpose:** Valid internal subset showing allowed declaration kinds + PI/comment interleaving.
- **Key symbols/config:** `ELEMENT`, `ATTLIST`, `ENTITY`, `NOTATION`, plus PIs/comments.
- **Dependencies/integration/risk/study:** Good checklist of permitted markup declarations.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p30fail1.dtd`
- **Purpose:** Invalid external entity starts with XMLDecl instead of TextDecl for this context.
- **Key symbols/config:** full `<?xml version ... standalone ...?>`.
- **Dependencies/integration/risk/study:** Loaded by `p30fail1.xml`; tests TextDecl/XMLDecl distinction.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p30fail1.xml`
- **Purpose:** Wrapper invoking invalid external subset file.
- **Key symbols/config:** `SYSTEM "p30fail1.dtd"`.
- **Dependencies/integration/risk/study:** External entity parser mode correctness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p30pass1.dtd`
- **Purpose:** Valid external subset with declaration only.
- **Key symbols/config:** `<!ELEMENT doc EMPTY>`.
- **Dependencies/integration/risk/study:** Used by `p30pass1.xml`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p30pass1.xml`
- **Purpose:** Valid external subset usage.
- **Key symbols/config:** `SYSTEM "p30pass1.dtd"`.
- **Dependencies/integration/risk/study:** Positive baseline for external DTD loading.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p30pass2.dtd`
- **Purpose:** Valid external parsed entity starting with TextDecl.
- **Key symbols/config:** `<?xml encoding="UTF-8"?>`.
- **Dependencies/integration/risk/study:** Used by `p30pass2.xml`; checks legal TextDecl presence.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p30pass2.xml`
- **Purpose:** Valid reference to external subset with TextDecl.
- **Key symbols/config:** `SYSTEM "p30pass2.dtd"`.
- **Dependencies/integration/risk/study:** Confirms parser accepts TextDecl in external entity.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p31fail1.dtd`
- **Purpose:** Invalid external subset containing nested `DOCTYPE`.
- **Key symbols/config:** full `<!DOCTYPE doc [...]>`.
- **Dependencies/integration/risk/study:** Used by `p31fail1.xml`; external subsets must be declarations, not doctype.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p31fail1.xml`
- **Purpose:** Wrapper for invalid external subset structure.
- **Key symbols/config:** `SYSTEM "p31fail1.dtd"`.
- **Dependencies/integration/risk/study:** External subset grammar enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p31pass1.dtd`
- **Purpose:** Valid empty external subset.
- **Key symbols/config:** empty file.
- **Dependencies/integration/risk/study:** Used by `p31pass1.xml` to verify emptiness allowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p31pass1.xml`
- **Purpose:** Valid doc with empty external subset + internal subset declaration.
- **Key symbols/config:** `SYSTEM "p31pass1.dtd" [<!ELEMENT doc EMPTY>]`.
- **Dependencies/integration/risk/study:** Combines internal and empty external subset.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p31pass2.dtd`
- **Purpose:** Valid external subset using conditional sections and PE.
- **Key symbols/config:** `<![INCLUDE[...]]>`, `<![IGNORE[...]]>`, `%rootel;`.
- **Dependencies/integration/risk/study:** Loaded by `p31pass2.xml`; tests conditional-section processing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p31pass2.xml`
- **Purpose:** Wrapper for valid conditional-section external subset.
- **Key symbols/config:** `SYSTEM "p31pass2.dtd"`.
- **Dependencies/integration/risk/study:** External DTD processor must evaluate INCLUDE/IGNORE correctly.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p32fail1.xml`
- **Purpose:** Invalid standalone pseudo-attribute quote mismatch.
- **Key symbols/config:** `standalone='yes"`.
- **Dependencies/integration/risk/study:** XMLDecl literal syntax check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p32fail2.xml`
- **Purpose:** Opposite standalone quote mismatch.
- **Key symbols/config:** `standalone="yes'`.
- **Dependencies/integration/risk/study:** Same branch.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p32fail3.xml`
- **Purpose:** Missing required whitespace before standalone.
- **Key symbols/config:** `version="1.0"standalone=...`.
- **Dependencies/integration/risk/study:** XMLDecl token separation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p32fail4.xml`
- **Purpose:** Standalone value not quoted.
- **Key symbols/config:** `standalone=yes`.
- **Dependencies/integration/risk/study:** Pseudo-attribute syntax strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p32fail5.xml`
- **Purpose:** Standalone value wrong case.
- **Key symbols/config:** `"YES"` instead of `yes/no`.
- **Dependencies/integration/risk/study:** Value enumeration and case sensitivity.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p32pass1.xml`
- **Purpose:** Valid standalone value `yes`.
- **Key symbols/config:** `standalone="yes"`.
- **Dependencies/integration/risk/study:** Positive control.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p32pass2.xml`
- **Purpose:** Valid standalone value `no` with single quotes.
- **Key symbols/config:** `standalone='no'`.
- **Dependencies/integration/risk/study:** Positive control.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p39fail1.xml`
- **Purpose:** Unterminated element (`start-tag requires end-tag`).
- **Key symbols/config:** `<doc>content` EOF.
- **Dependencies/integration/risk/study:** Stack/EOF closure handling.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p39fail2.xml`
- **Purpose:** Mismatched end tag.
- **Key symbols/config:** closes `</a>` under `<doc>`.
- **Dependencies/integration/risk/study:** Name matching in end-tag validation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p39fail3.xml`
- **Purpose:** Empty document (no element).
- **Key symbols/config:** blank file.
- **Dependencies/integration/risk/study:** Ensures at least one element required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p39fail4.xml`
- **Purpose:** XML declaration only, missing root.
- **Key symbols/config:** `<?xml version="1.0">`.
- **Dependencies/integration/risk/study:** Completeness check after prolog.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p39fail5.xml`
- **Purpose:** Prolog/doctype/misc without document element.
- **Key symbols/config:** declaration + doctype + misc, no root.
- **Dependencies/integration/risk/study:** Full-document structure enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p39pass1.xml`
- **Purpose:** Valid empty-element form.
- **Key symbols/config:** `<doc/>`.
- **Dependencies/integration/risk/study:** Positive control.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p39pass2.xml`
- **Purpose:** Valid non-empty element content.
- **Key symbols/config:** `<doc>content</doc>`.
- **Dependencies/integration/risk/study:** Positive control.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40fail1.xml`
- **Purpose:** Missing whitespace between attributes.
- **Key symbols/config:** `att="val"att2="val2"`.
- **Dependencies/integration/risk/study:** Start-tag tokenizer boundary check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40fail2.xml`
- **Purpose:** Invalid element name start in start tag.
- **Key symbols/config:** `<3notname>`.
- **Dependencies/integration/risk/study:** NameStartChar enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40fail3.xml`
- **Purpose:** Invalid start-tag name + mismatched close.
- **Key symbols/config:** `<3notname></notname>`.
- **Dependencies/integration/risk/study:** Early lexical failure expected before matching check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40fail4.xml`
- **Purpose:** Illegal space between `<` and tag name.
- **Key symbols/config:** `< doc>`.
- **Dependencies/integration/risk/study:** Tag open token strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40pass1.xml`
- **Purpose:** Valid explicit start/end tags with empty content.
- **Key symbols/config:** `<doc></doc>`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40pass2.xml`
- **Purpose:** Valid whitespace before end of start tag.
- **Key symbols/config:** newline inside `<doc ... >`.
- **Dependencies/integration/risk/study:** Start-tag `S` allowance.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40pass3.xml`
- **Purpose:** Valid single attribute in start tag.
- **Key symbols/config:** `att="val"`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p40pass4.xml`
- **Purpose:** Valid multiple attributes with line breaks.
- **Key symbols/config:** `att`, `att2`, `att3`.
- **Dependencies/integration/risk/study:** Attribute list scanning across newlines.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p41fail1.xml`
- **Purpose:** Unquoted attribute value in element instance.
- **Key symbols/config:** `<doc att=val>`.
- **Dependencies/integration/risk/study:** XML (not SGML) requires quotes.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p41fail2.xml`
- **Purpose:** Attribute value present without attribute name.
- **Key symbols/config:** `<doc val>`.
- **Dependencies/integration/risk/study:** Attribute syntax completeness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p41fail3.xml`
- **Purpose:** Missing `=` in attribute specification.
- **Key symbols/config:** `<doc att "val">`.
- **Dependencies/integration/risk/study:** Eq token requirement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p41pass1.xml`
- **Purpose:** Valid attribute syntax.
- **Key symbols/config:** `att="val"`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p41pass2.xml`
- **Purpose:** Valid whitespace around `=`.
- **Key symbols/config:** multiline `att = "val"`.
- **Dependencies/integration/risk/study:** Tolerant spacing path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p42fail1.xml`
- **Purpose:** Illegal space in end tag after `/`.
- **Key symbols/config:** `</ doc>`.
- **Dependencies/integration/risk/study:** End-tag lexical strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p42fail2.xml`
- **Purpose:** Invalid `</doc/>` form.
- **Key symbols/config:** end tag cannot be empty-element syntax.
- **Dependencies/integration/risk/study:** End-tag grammar.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p42fail3.xml`
- **Purpose:** SGML NET-like malformed tag.
- **Key symbols/config:** `<doc/doc/`.
- **Dependencies/integration/risk/study:** Reject non-XML shorthand constructs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p42pass1.xml`
- **Purpose:** Valid end-tag syntax.
- **Key symbols/config:** `<doc></doc>`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p42pass2.xml`
- **Purpose:** Valid whitespace before `>` in end tag.
- **Key symbols/config:** `</doc  >`.
- **Dependencies/integration/risk/study:** End-tag trailing `S` handling.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p43fail1.xml`
- **Purpose:** Invalid declaration in content.
- **Key symbols/config:** `<!ENTITY badent "bad">` inside element content.
- **Dependencies/integration/risk/study:** Markup decls restricted to DTD.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p43fail2.xml`
- **Purpose:** Invalid conditional section in document content.
- **Key symbols/config:** `<![IGNORE[...]]>` inside element.
- **Dependencies/integration/risk/study:** Conditional sections only in DTD.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p43fail3.xml`
- **Purpose:** Invalid INCLUDE conditional section in content.
- **Key symbols/config:** `<![INCLUDE[...]]>` inside element.
- **Dependencies/integration/risk/study:** Same boundary rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p43pass1.xml`
- **Purpose:** Valid mixture of CharData, comments, CDATA, PI, entity refs.
- **Key symbols/config:** `&ent;`, `&quot;`, multiple CDATA blocks.
- **Dependencies/integration/risk/study:** High-value mixed-content tokenizer/integration case.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44fail1.xml`
- **Purpose:** Illegal space after `<` in empty-element tag.
- **Key symbols/config:** `< doc/>`.
- **Dependencies/integration/risk/study:** Empty-element lexical rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44fail2.xml`
- **Purpose:** Illegal space between `/` and `>`.
- **Key symbols/config:** `<doc/ >`.
- **Dependencies/integration/risk/study:** Exact `/>` delimiter requirement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44fail3.xml`
- **Purpose:** Invalid comment-like text inside tag.
- **Key symbols/config:** `<doc --bad comment--/>`.
- **Dependencies/integration/risk/study:** Attribute/list grammar rejection.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44fail4.xml`
- **Purpose:** Missing whitespace between attributes in empty-element tag.
- **Key symbols/config:** `att="val"att2="val2"`.
- **Dependencies/integration/risk/study:** Same as start-tag attr separator rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44fail5.xml`
- **Purpose:** Duplicate attribute name in same tag.
- **Key symbols/config:** `att` repeated.
- **Dependencies/integration/risk/study:** Well-formedness constraint for unique attribute names.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44pass1.xml`
- **Purpose:** Valid empty-element tag.
- **Key symbols/config:** `<doc/>`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44pass2.xml`
- **Purpose:** Valid empty-element with attribute.
- **Key symbols/config:** `att="val"`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44pass3.xml`
- **Purpose:** Valid whitespace before `/>`.
- **Key symbols/config:** newline gap before close.
- **Dependencies/integration/risk/study:** `S?` before empty-element close supported.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44pass4.xml`
- **Purpose:** Valid whitespace after element name in empty-element tag.
- **Key symbols/config:** `<doc  />`.
- **Dependencies/integration/risk/study:** Positive whitespace variant.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p44pass5.xml`
- **Purpose:** Valid multiple attributes in empty-element tag.
- **Key symbols/config:** `att`, `att2`, `att3`.
- **Dependencies/integration/risk/study:** Positive mult-attr baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p45fail1.xml`
- **Purpose:** Invalid declaration keyword case.
- **Key symbols/config:** `<!element ...>` lowercase.
- **Dependencies/integration/risk/study:** DTD keywords are case-sensitive.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p45fail2.xml`
- **Purpose:** Missing required whitespace before contentspec.
- **Key symbols/config:** `<!ELEMENT doc(#PCDATA)>`.
- **Dependencies/integration/risk/study:** DTD lexical spacing rules.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p45fail3.xml`
- **Purpose:** Invalid element declaration target (group instead of name).
- **Key symbols/config:** `<!ELEMENT (doc|a) ...>`.
- **Dependencies/integration/risk/study:** ElementDecl requires single `Name`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p45fail4.xml`
- **Purpose:** Invalid comment embedded in declaration.
- **Key symbols/config:** `(#PCDATA) --bad comment-->`.
- **Dependencies/integration/risk/study:** Comment not allowed in declaration body.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p45pass1.xml`
- **Purpose:** Valid element declarations with `ANY` and `#PCDATA`.
- **Key symbols/config:** Multi-line `<!ELEMENT ...>` forms.
- **Dependencies/integration/risk/study:** Positive DTD declaration formatting flexibility.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p46fail1.xml`
- **Purpose:** Invalid declared content token.
- **Key symbols/config:** `(#EMPTY)` illegal.
- **Dependencies/integration/risk/study:** Declared content must be `EMPTY`, `ANY`, or content model.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p46fail2.xml`
- **Purpose:** SGML inclusion syntax invalid in XML content model.
- **Key symbols/config:** `+(doc)`.
- **Dependencies/integration/risk/study:** Reject SGML-only model extensions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p46fail3.xml`
- **Purpose:** SGML exclusion syntax invalid in XML.
- **Key symbols/config:** `-(doc)`.
- **Dependencies/integration/risk/study:** Same anti-SGML check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p46fail4.xml`
- **Purpose:** Illegal spacing before occurrence indicator.
- **Key symbols/config:** `(doc) +`.
- **Dependencies/integration/risk/study:** Occurrence marks must directly follow particle/group.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p46fail5.xml`
- **Purpose:** Invalid juxtaposition of content specs.
- **Key symbols/config:** `(#PCDATA)(doc)`.
- **Dependencies/integration/risk/study:** Single coherent contentspec required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p46fail6.xml`
- **Purpose:** Invalid mixture of declared content and model.
- **Key symbols/config:** `EMPTY (doc)`.
- **Dependencies/integration/risk/study:** Mutually exclusive forms.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p46pass1.xml`
- **Purpose:** Valid contentspec variants.
- **Key symbols/config:** `EMPTY`, `(#PCDATA)*`, `(a,b)`.
- **Dependencies/integration/risk/study:** Positive model grammar baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p47fail1.xml`
- **Purpose:** Invalid mixed connector usage in one group.
- **Key symbols/config:** `(doc,a?|a?)` uses `,` and `|`.
- **Dependencies/integration/risk/study:** Connectors must be consistent at same level.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p47fail2.xml`
- **Purpose:** Illegal character in content model.
- **Key symbols/config:** `(doc)-`.
- **Dependencies/integration/risk/study:** Model-token lexical rejection.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p47fail3.xml`
- **Purpose:** Misplaced occurrence indicator.
- **Key symbols/config:** `*(doc)`.
- **Dependencies/integration/risk/study:** `?*+` must follow a particle/group.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p47fail4.xml`
- **Purpose:** Illegal space before occurrence indicator.
- **Key symbols/config:** `(doc) ?`.
- **Dependencies/integration/risk/study:** Tight token adjacency requirement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p47pass1.xml`
- **Purpose:** Valid element-content models with choice/sequence and occurrences.
- **Key symbols/config:** `?`, `*`, `+` on groups/particles.
- **Dependencies/integration/risk/study:** Core model parser acceptance matrix.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p48fail1.xml`
- **Purpose:** Illegal space before occurrence on name.
- **Key symbols/config:** `(doc *)`.
- **Dependencies/integration/risk/study:** Particle tokenization strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p48fail2.xml`
- **Purpose:** Illegal space before group occurrence indicator.
- **Key symbols/config:** `((doc|a?) +)`.
- **Dependencies/integration/risk/study:** Group closure + suffix parsing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p48pass1.xml`
- **Purpose:** Valid parenthesized content model variants.
- **Key symbols/config:** nested parens with occurrences on names/groups.
- **Dependencies/integration/risk/study:** Tests parser tolerance for redundant parentheses.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p49fail1.xml`
- **Purpose:** Invalid connector mismatch in choice model.
- **Key symbols/config:** `(doc|a?,a?)`.
- **Dependencies/integration/risk/study:** Same-level separator consistency.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p49pass1.xml`
- **Purpose:** Valid choice models with whitespace around `|`.
- **Key symbols/config:** multiline connector formatting.
- **Dependencies/integration/risk/study:** Whitespace should not alter connector semantics.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p50fail1.xml`
- **Purpose:** Invalid sequence/choice connector mix.
- **Key symbols/config:** `(doc,a?|a?)`.
- **Dependencies/integration/risk/study:** Same-level connector rules.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p50pass1.xml`
- **Purpose:** Valid sequence models with whitespace around `,`.
- **Key symbols/config:** multiline sequence list.
- **Dependencies/integration/risk/study:** Confirms whitespace-insensitive tokenization.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51fail1.xml`
- **Purpose:** Invalid mixed-content occurrence for `#PCDATA`.
- **Key symbols/config:** `(#PCDATA)?`.
- **Dependencies/integration/risk/study:** Mixed content requires `*` when combined constraints apply.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51fail2.xml`
- **Purpose:** Invalid mixed-content occurrence.
- **Key symbols/config:** `(#PCDATA)+`.
- **Dependencies/integration/risk/study:** Same rule family.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51fail3.xml`
- **Purpose:** `#PCDATA` not first in mixed model.
- **Key symbols/config:** `(doc|#PCDATA)*`.
- **Dependencies/integration/risk/study:** Ordering constraint.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51fail4.xml`
- **Purpose:** Invalid occurrence on mixed group.
- **Key symbols/config:** `(#PCDATA|doc)?`.
- **Dependencies/integration/risk/study:** Must be `*` for mixed-content model.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51fail5.xml`
- **Purpose:** Illegal connector use in mixed model.
- **Key symbols/config:** `(#PCDATA|doc,a?)*`.
- **Dependencies/integration/risk/study:** Only `|` allowed in mixed-content alternatives.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51fail6.xml`
- **Purpose:** Invalid mixed model using `,` connectors.
- **Key symbols/config:** `(#PCDATA,doc,a?)*`.
- **Dependencies/integration/risk/study:** Same rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51fail7.xml`
- **Purpose:** Invalid nested grouping in mixed model.
- **Key symbols/config:** `(#PCDATA|(doc|a))*`.
- **Dependencies/integration/risk/study:** Mixed content syntax is flat alternatives.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p51pass1.xml`
- **Purpose:** Valid mixed-content declarations.
- **Key symbols/config:** `(#PCDATA|doc)*` and multiline equivalent.
- **Dependencies/integration/risk/study:** Positive reference for mixed model grammar.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p52fail1.xml`
- **Purpose:** Invalid `ATTLIST` missing element name/body.
- **Key symbols/config:** `<!ATTLIST  >`.
- **Dependencies/integration/risk/study:** Minimal ATTLIST syntax enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p52fail2.xml`
- **Purpose:** Invalid empty `ATTLIST` declaration.
- **Key symbols/config:** `<!ATTLIST>`.
- **Dependencies/integration/risk/study:** Same parser branch.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p52pass1.xml`
- **Purpose:** Valid `ATTLIST` flexibility cases including empty defs and repeated declarations.
- **Key symbols/config:** multiple `ATTLIST` forms, duplicate `att2` declarations.
- **Dependencies/integration/risk/study:** Checks parser accepts optional AttDef count and cumulative declarations.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p53fail1.xml`
- **Purpose:** Missing required whitespace before default declaration.
- **Key symbols/config:** `CDATA#IMPLIED`.
- **Dependencies/integration/risk/study:** AttDef token boundary enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p53fail2.xml`
- **Purpose:** Missing whitespace before enumerated type.
- **Key symbols/config:** `att(a|b)`.
- **Dependencies/integration/risk/study:** Same token separation requirement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p53fail3.xml`
- **Purpose:** Missing attribute type in AttDef.
- **Key symbols/config:** `att #IMPLIED`.
- **Dependencies/integration/risk/study:** AttDef completeness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p53fail4.xml`
- **Purpose:** Missing default declaration/value after type.
- **Key symbols/config:** `att CDATA>`.
- **Dependencies/integration/risk/study:** AttDef completeness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p53fail5.xml`
- **Purpose:** Missing attribute name.
- **Key symbols/config:** `<!ATTLIST doc (a|b) #IMPLIED>`.
- **Dependencies/integration/risk/study:** Structural check of AttDef fields.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p53pass1.xml`
- **Purpose:** Valid single AttDef.
- **Key symbols/config:** `att CDATA #IMPLIED`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p54fail1.xml`
- **Purpose:** Unknown attribute type rejection.
- **Key symbols/config:** `att DUNNO #IMPLIED`.
- **Dependencies/integration/risk/study:** Attribute type keyword validation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p54pass1.xml`
- **Purpose:** Valid three attribute type categories.
- **Key symbols/config:** `CDATA`, `NMTOKENS`, enumeration `(a|b)`.
- **Dependencies/integration/risk/study:** Compact representative of attribute type grammar.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p55fail1.xml`
- **Purpose:** Case-sensitive type keyword check.
- **Key symbols/config:** `cdata` lowercase.
- **Dependencies/integration/risk/study:** Must reject non-uppercase tokenized keywords.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p55pass1.xml`
- **Purpose:** Valid uppercase `CDATA`.
- **Key symbols/config:** canonical AttDef.
- **Dependencies/integration/risk/study:** Positive counterpart to `p55fail1`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p56fail1.xml`
- **Purpose:** Invalid tokenized type `IDS`.
- **Key symbols/config:** `att IDS`.
- **Dependencies/integration/risk/study:** Reject SGML-like/non-XML types.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p56fail2.xml`
- **Purpose:** Invalid tokenized type `NUMBER`.
- **Key symbols/config:** `att NUMBER`.
- **Dependencies/integration/risk/study:** Same class.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p56fail3.xml`
- **Purpose:** Invalid tokenized type `NAME`.
- **Key symbols/config:** `att NAME`.
- **Dependencies/integration/risk/study:** Same class.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p56fail4.xml`
- **Purpose:** Invalid tokenized type misspelling.
- **Key symbols/config:** `ENTITYS` instead of `ENTITIES`.
- **Dependencies/integration/risk/study:** Keyword exactness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p56fail5.xml`
- **Purpose:** Case-sensitive tokenized type check.
- **Key symbols/config:** `id` lowercase.
- **Dependencies/integration/risk/study:** Must be uppercase `ID`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p56pass1.xml`
- **Purpose:** Valid seven tokenized attribute types.
- **Key symbols/config:** `ID`, `IDREF`, `IDREFS`, `ENTITY`, `ENTITIES`, `NMTOKEN`, `NMTOKENS`.
- **Dependencies/integration/risk/study:** Comprehensive positive matrix for tokenized types.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p57fail1.xml`
- **Purpose:** Invalid mixed type syntax combining `NMTOKEN` with enumeration.
- **Key symbols/config:** `NMTOKEN (a|b)`.
- **Dependencies/integration/risk/study:** Enumerated and tokenized forms are distinct alternatives.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p57pass1.xml`
- **Purpose:** Valid enumerated types: plain enumeration and `NOTATION` enumeration.
- **Key symbols/config:** `att (a|b)` and `att NOTATION (a|b)`.
- **Dependencies/integration/risk/study:** Includes notation declarations required for NOTATION type.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail1.xml`
- **Purpose:** Invalid empty NOTATION enumeration.
- **Key symbols/config:** `NOTATION ()`.
- **Dependencies/integration/risk/study:** Must contain at least one name.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail2.xml`
- **Purpose:** Invalid NOTATION separator.
- **Key symbols/config:** `(a,b)` uses comma.
- **Dependencies/integration/risk/study:** NOTATION lists use `|`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail3.xml`
- **Purpose:** Invalid notation name lexical form in enumeration.
- **Key symbols/config:** `(a|0b)` where `0b` not `NameStartChar`-valid.
- **Dependencies/integration/risk/study:** Error should be reported at AttlistDecl (before later notation decl).

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail4.xml`
- **Purpose:** Case-sensitive `NOTATION` keyword check.
- **Key symbols/config:** `notation` lowercase.
- **Dependencies/integration/risk/study:** Must be uppercase.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail5.xml`
- **Purpose:** Missing required space after `NOTATION`.
- **Key symbols/config:** `NOTATION(a|b)`.
- **Dependencies/integration/risk/study:** Lexical token boundary.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail6.xml`
- **Purpose:** Missing parentheses around NOTATION values.
- **Key symbols/config:** `NOTATION a`.
- **Dependencies/integration/risk/study:** Structural grammar check.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail7.xml`
- **Purpose:** Quoted notation value invalid.
- **Key symbols/config:** `NOTATION "a"`.
- **Dependencies/integration/risk/study:** Values must be unquoted Names in parentheses.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58fail8.xml`
- **Purpose:** Quoted notation inside parentheses invalid.
- **Key symbols/config:** `("a")`.
- **Dependencies/integration/risk/study:** Same rule.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p58pass1.xml`
- **Purpose:** Valid NOTATION attribute enumerations.
- **Key symbols/config:** single-item and spaced multi-item `( a | b )`.
- **Dependencies/integration/risk/study:** Requires corresponding notation declarations.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p59fail1.xml`
- **Purpose:** Invalid empty NMTOKEN enumeration.
- **Key symbols/config:** `att ()`.
- **Dependencies/integration/risk/study:** Must contain at least one token.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p59fail2.xml`
- **Purpose:** Invalid separator in enumeration.
- **Key symbols/config:** `(a,b)` uses comma.
- **Dependencies/integration/risk/study:** Enumerations require `|`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p59fail3.xml`
- **Purpose:** Quoted enumeration token invalid.
- **Key symbols/config:** `("a")`.
- **Dependencies/integration/risk/study:** Tokens are unquoted Nmtokens.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p59pass1.xml`
- **Purpose:** Valid NMTOKEN enumeration.
- **Key symbols/config:** `(a)` and `( a | b )`.
- **Dependencies/integration/risk/study:** Positive baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p60fail1.xml`
- **Purpose:** Case-sensitive default declaration keyword.
- **Key symbols/config:** `#implied` lowercase.
- **Dependencies/integration/risk/study:** Must be `#IMPLIED`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p60fail2.xml`
- **Purpose:** Missing required `S` after `#FIXED`.
- **Key symbols/config:** `#FIXED"value"`.
- **Dependencies/integration/risk/study:** Token separation in default decl.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p60fail3.xml`
- **Purpose:** Invalid extra default value with `#REQUIRED`.
- **Key symbols/config:** `#REQUIRED "value"`.
- **Dependencies/integration/risk/study:** Only `#FIXED` pairs keyword+value.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p60fail4.xml`
- **Purpose:** `#FIXED` missing required value literal.
- **Key symbols/config:** `#FIXED>` end.
- **Dependencies/integration/risk/study:** DefaultDecl completeness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p60fail5.xml`
- **Purpose:** Multiple default declarations on one attribute.
- **Key symbols/config:** `#IMPLIED #REQUIRED`.
- **Dependencies/integration/risk/study:** Must pick exactly one default type.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p60pass1.xml`
- **Purpose:** Valid four default declaration types.
- **Key symbols/config:** `#REQUIRED`, `#IMPLIED`, `#FIXED "value"`, literal default.
- **Dependencies/integration/risk/study:** Strong positive matrix for AttValue defaults.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p61fail1.dtd`
- **Purpose:** Invalid conditional section keyword.
- **Key symbols/config:** `<![TEMP[ ... ]]>`.
- **Dependencies/integration/risk/study:** Used by `p61fail1.xml`; only `INCLUDE`/`IGNORE` allowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p61fail1.xml`
- **Purpose:** Wrapper for invalid conditional section type in external DTD.
- **Key symbols/config:** `SYSTEM "p61fail1.dtd"`.
- **Dependencies/integration/risk/study:** Requires external subset parse.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p61pass1.dtd`
- **Purpose:** Valid conditional sections (nested INCLUDE/IGNORE).
- **Key symbols/config:** nested `<![INCLUDE[` and ignored bodies.
- **Dependencies/integration/risk/study:** Used by `p61pass1.xml`; exercises nested conditional logic.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p61pass1.xml`
- **Purpose:** Wrapper for valid conditional section external subset.
- **Key symbols/config:** `SYSTEM "p61pass1.dtd"`.
- **Dependencies/integration/risk/study:** Integration path for DTD conditional evaluation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p62fail1.dtd`
- **Purpose:** Invalid INCLUDE keyword case.
- **Key symbols/config:** `<![include[`.
- **Dependencies/integration/risk/study:** Case-sensitive keyword parsing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p62fail1.xml`
- **Purpose:** Wrapper for invalid INCLUDE case external DTD.
- **Key symbols/config:** `SYSTEM "p62fail1.dtd"`.
- **Dependencies/integration/risk/study:** External subset required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p62fail2.dtd`
- **Purpose:** Invalid closing delimiter spacing in conditional section.
- **Key symbols/config:** `] ]>` instead of `]]>`.
- **Dependencies/integration/risk/study:** Delimiter lexing strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p62fail2.xml`
- **Purpose:** Wrapper for malformed INCLUDE terminator.
- **Key symbols/config:** `SYSTEM "p62fail2.dtd"`.
- **Dependencies/integration/risk/study:** External subset parse path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p62pass1.dtd`
- **Purpose:** Valid INCLUDE syntax variants with nested sections and whitespace.
- **Key symbols/config:** split keyword/token lines, empty includes.
- **Dependencies/integration/risk/study:** Broad acceptance matrix for INCLUDE formatting.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p62pass1.xml`
- **Purpose:** Wrapper for valid INCLUDE external subset cases.
- **Key symbols/config:** `SYSTEM "p62pass1.dtd"`.
- **Dependencies/integration/risk/study:** External parser feature coverage.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p63fail1.dtd`
- **Purpose:** Invalid IGNORE keyword case.
- **Key symbols/config:** `<![ignore[]]>`.
- **Dependencies/integration/risk/study:** Case-sensitive conditional keywords.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p63fail1.xml`
- **Purpose:** Wrapper for invalid IGNORE case external DTD.
- **Key symbols/config:** `SYSTEM "p63fail1.dtd"`.
- **Dependencies/integration/risk/study:** External subset parse required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p63fail2.dtd`
- **Purpose:** Unbalanced delimiters inside IGNORE section.
- **Key symbols/config:** `<![IGNORE[<![]]>`.
- **Dependencies/integration/risk/study:** Delimiter balance tracking in ignored text.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p63fail2.xml`
- **Purpose:** Wrapper for malformed IGNORE delimiters.
- **Key symbols/config:** `SYSTEM "p63fail2.dtd"`.
- **Dependencies/integration/risk/study:** External subset parser must still balance delimiters in ignored content.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p63pass1.dtd`
- **Purpose:** Valid IGNORE section syntax variants.
- **Key symbols/config:** multiline keyword, empty ignore, nested-looking ignored text.
- **Dependencies/integration/risk/study:** Parser should ignore content but track delimiters.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p63pass1.xml`
- **Purpose:** Wrapper for valid IGNORE external subset.
- **Key symbols/config:** `SYSTEM "p63pass1.dtd"`.
- **Dependencies/integration/risk/study:** External conditional-section positive path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p64fail1.dtd`
- **Purpose:** Invalid extra section close delimiter.
- **Key symbols/config:** `]]>]]>`.
- **Dependencies/integration/risk/study:** Delimiter balancing required even in ignored section handling.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p64fail1.xml`
- **Purpose:** Wrapper for unbalanced close delimiters in external DTD.
- **Key symbols/config:** `SYSTEM "p64fail1.dtd"`.
- **Dependencies/integration/risk/study:** External subset parse.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p64fail2.dtd`
- **Purpose:** Invalid unbalanced section open delimiter in ignored section.
- **Key symbols/config:** stray `<![` without balancing.
- **Dependencies/integration/risk/study:** Same delimiter-balance rules.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p64fail2.xml`
- **Purpose:** Wrapper for unbalanced open delimiters.
- **Key symbols/config:** `SYSTEM "p64fail2.dtd"`.
- **Dependencies/integration/risk/study:** External subset parse path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p64pass1.dtd`
- **Purpose:** Valid IGNORE behavior: almost everything ignored except balanced delimiters.
- **Key symbols/config:** many pseudo-keywords/markup in ignored text.
- **Dependencies/integration/risk/study:** High-value stress test for delimiter counter logic.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p64pass1.xml`
- **Purpose:** Wrapper for valid complex IGNORE delimiter balancing.
- **Key symbols/config:** `SYSTEM "p64pass1.dtd"`.
- **Dependencies/integration/risk/study:** External DTD parser robustness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p66fail1.xml`
- **Purpose:** Invalid char reference missing semicolon.
- **Key symbols/config:** `&#65`.
- **Dependencies/integration/risk/study:** CharRef terminator required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p66fail2.xml`
- **Purpose:** Invalid whitespace in char reference.
- **Key symbols/config:** `&# 65;`.
- **Dependencies/integration/risk/study:** No spaces allowed after `&#`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p66fail3.xml`
- **Purpose:** Invalid decimal char reference digits.
- **Key symbols/config:** `&#A;`.
- **Dependencies/integration/risk/study:** Decimal form allows digits only.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p66fail4.xml`
- **Purpose:** Invalid hex char reference digit.
- **Key symbols/config:** `&#x4G;`.
- **Dependencies/integration/risk/study:** Hex form accepts `[0-9A-Fa-f]` only.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p66fail5.xml`
- **Purpose:** Reference to disallowed control character.
- **Key symbols/config:** `&#5;`.
- **Dependencies/integration/risk/study:** CharRef validity includes XML Char range checks.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p66fail6.xml`
- **Purpose:** Surrogate code points referenced directly.
- **Key symbols/config:** `&#xd802;&#xdc02;`.
- **Dependencies/integration/risk/study:** Surrogate halves invalid as XML characters.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p66pass1.xml`
- **Purpose:** Valid decimal/hex char references, including leading zeros and high plane codepoint.
- **Key symbols/config:** `&#65;`, `&#x4F;`, `&#x10F2ec;`.
- **Dependencies/integration/risk/study:** Good reference for accepted charref forms.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p68fail1.xml`
- **Purpose:** Invalid general entity reference missing semicolon.
- **Key symbols/config:** `&ent`.
- **Dependencies/integration/risk/study:** EntityRef delimiter strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p68fail2.xml`
- **Purpose:** Invalid space after `&`.
- **Key symbols/config:** `& ent;`.
- **Dependencies/integration/risk/study:** No whitespace in reference syntax.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p68fail3.xml`
- **Purpose:** Invalid space before semicolon.
- **Key symbols/config:** `&ent ;`.
- **Dependencies/integration/risk/study:** Same lexical strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p68pass1.xml`
- **Purpose:** Valid entity references; also tests that `&#38;` doesn’t open entity delimiter.
- **Key symbols/config:** `&ent;aaa&ent;`, `&#38;en`.
- **Dependencies/integration/risk/study:** Important tokenizer distinction between expanded char and delimiter state.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p69fail1.xml`
- **Purpose:** Invalid parameter-entity reference missing semicolon.
- **Key symbols/config:** `%pe<!---->`.
- **Dependencies/integration/risk/study:** PEReference grammar in DTD.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p69fail2.xml`
- **Purpose:** Invalid whitespace after `%`.
- **Key symbols/config:** `% pe;`.
- **Dependencies/integration/risk/study:** No spaces allowed in PE reference start.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p69fail3.xml`
- **Purpose:** Invalid whitespace before `;` in PE reference.
- **Key symbols/config:** `%pe ;`.
- **Dependencies/integration/risk/study:** Same syntax strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p69pass1.xml`
- **Purpose:** Valid PE references in DTD.
- **Key symbols/config:** `%pe;<!---->%pe;`.
- **Dependencies/integration/risk/study:** Confirms repeated PE expansion.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p70fail1.xml`
- **Purpose:** Invalid `ENTITY` declaration form.
- **Key symbols/config:** `<!ENTITY & bad ...>`.
- **Dependencies/integration/risk/study:** EntityDecl must be GEDecl or PEDecl with correct name token.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p70pass1.xml`
- **Purpose:** Valid GE and PE declarations.
- **Key symbols/config:** `<!ENTITY ge ...>`, `<!ENTITY % pe ...>`.
- **Dependencies/integration/risk/study:** Positive control for EntityDecl alternatives.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p71fail1.xml`
- **Purpose:** Missing required space before EntityDef.
- **Key symbols/config:** `<!ENTITY ge"replacement text">`.
- **Dependencies/integration/risk/study:** GEDecl token boundaries.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p71fail2.xml`
- **Purpose:** Invalid GE name lexical form.
- **Key symbols/config:** `-ge`.
- **Dependencies/integration/risk/study:** Name grammar enforcement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p71fail3.xml`
- **Purpose:** Invalid declaration opener spacing.
- **Key symbols/config:** `<! ENTITY ...>`.
- **Dependencies/integration/risk/study:** Exact keyword token required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p71fail4.xml`
- **Purpose:** Missing space after `<!ENTITY`.
- **Key symbols/config:** `<!ENTITYge ...>`.
- **Dependencies/integration/risk/study:** Lexical separation requirement.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p71pass1.xml`
- **Purpose:** Valid GE declarations with flexible whitespace.
- **Key symbols/config:** `ge` and multiline `ge2`.
- **Dependencies/integration/risk/study:** Positive GEDecl parsing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p72fail1.xml`
- **Purpose:** Missing space between `ENTITY` and `%` in PEDecl.
- **Key symbols/config:** `<!ENTITY% pe ...>`.
- **Dependencies/integration/risk/study:** PEDecl lexical form strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p72fail2.xml`
- **Purpose:** Missing space after `%` in PEDecl.
- **Key symbols/config:** `<!ENTITY %pe ...>`.
- **Dependencies/integration/risk/study:** PE name tokenization.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p72fail3.xml`
- **Purpose:** Missing space between PE name and value.
- **Key symbols/config:** `% pe"..."`.
- **Dependencies/integration/risk/study:** Token separation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p72fail4.xml`
- **Purpose:** Invalid PE name syntax.
- **Key symbols/config:** `.pe`.
- **Dependencies/integration/risk/study:** NameStartChar constraints.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p72pass1.xml`
- **Purpose:** Valid PE declarations with multiline whitespace.
- **Key symbols/config:** `% pe`, `% pe2`.
- **Dependencies/integration/risk/study:** Positive PEDecl baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p73fail1.xml`
- **Purpose:** Invalid typed replacement text (`CDATA`) in ENTITY decl.
- **Key symbols/config:** `<!ENTITY ge CDATA "replacement text">`.
- **Dependencies/integration/risk/study:** EntityDef must be literal or ExternalID (+optional NDATA for GE external).

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p73fail2.xml`
- **Purpose:** Multiple replacement values in one entity declaration.
- **Key symbols/config:** `"replacement text" "more text"`.
- **Dependencies/integration/risk/study:** Exactly one value/external ID allowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p73fail3.xml`
- **Purpose:** Illegal `NDATA` on internal entity value.
- **Key symbols/config:** `"replacement text" NDATA unknot`.
- **Dependencies/integration/risk/study:** `NDATA` only with external general entities.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p73fail4.xml`
- **Purpose:** Missing entity value.
- **Key symbols/config:** `<!ENTITY ge >`.
- **Dependencies/integration/risk/study:** EntityDef required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p73fail5.xml`
- **Purpose:** `NDATA` present without external ID/value.
- **Key symbols/config:** `<!ENTITY ge NDATA unknot>`.
- **Dependencies/integration/risk/study:** Structural dependency between ExternalID and NDATA.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p73pass1.xml`
- **Purpose:** Valid EntityDef variants.
- **Key symbols/config:** internal literal entity, external parsed entity, external unparsed entity with `NDATA`.
- **Dependencies/integration/risk/study:** Strong positive matrix for section 4.2/4.2.2 interactions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p74fail1.xml`
- **Purpose:** Invalid `NDATA` on parameter entity.
- **Key symbols/config:** `<!ENTITY % pe SYSTEM "nop.ent" NDATA unknot>`.
- **Dependencies/integration/risk/study:** `NDATA` not allowed for PE.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p74fail2.xml`
- **Purpose:** Missing value in PE declaration.
- **Key symbols/config:** `<!ENTITY % pe>`.
- **Dependencies/integration/risk/study:** PEDef required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p74fail3.xml`
- **Purpose:** Invalid PE declaration with both literal and SYSTEM ID.
- **Key symbols/config:** `"<!--decl1-->" SYSTEM "nop.ent"`.
- **Dependencies/integration/risk/study:** PEDef must be either EntityValue or ExternalID, not both.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p74pass1.xml`
- **Purpose:** Valid parameter entity definitions.
- **Key symbols/config:** one internal `% pe`, one external `% pe2 SYSTEM`.
- **Dependencies/integration/risk/study:** Positive PEDef coverage.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p75fail1.xml`
- **Purpose:** Missing required space after `PUBLIC`.
- **Key symbols/config:** `PUBLIC"PublicID"`.
- **Dependencies/integration/risk/study:** ExternalID lexical spacing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p75fail2.xml`
- **Purpose:** Missing required space after `SYSTEM`.
- **Key symbols/config:** `SYSTEM"nop.ent"`.
- **Dependencies/integration/risk/study:** Same class.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p75fail3.xml`
- **Purpose:** Missing separator between PUBLIC literals.
- **Key symbols/config:** `"PublicID""nop.ent"`.
- **Dependencies/integration/risk/study:** Requires `S` between PubidLiteral and SystemLiteral.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p75fail4.xml`
- **Purpose:** Invalid extra literal with SYSTEM keyword.
- **Key symbols/config:** `SYSTEM "PublicID" "nop.ent"`.
- **Dependencies/integration/risk/study:** SYSTEM takes exactly one system literal.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p75fail5.xml`
- **Purpose:** Invalid mixed PUBLIC/SYSTEM keywords.
- **Key symbols/config:** `PUBLIC ... SYSTEM ...`.
- **Dependencies/integration/risk/study:** ExternalID grammar disallows dual keyword chain.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p75fail6.xml`
- **Purpose:** PUBLIC missing system literal.
- **Key symbols/config:** `PUBLIC "PublicID"` only.
- **Dependencies/integration/risk/study:** PUBLIC form requires two literals.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p75pass1.xml`
- **Purpose:** Valid external identifiers (`SYSTEM` and `PUBLIC`).
- **Key symbols/config:** `ent`, `ent2`, multiline `ent3`.
- **Dependencies/integration/risk/study:** Positive ExternalID parsing baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p76fail1.xml`
- **Purpose:** Missing required space before `NDATA`.
- **Key symbols/config:** `"nop.ent"NDATA`.
- **Dependencies/integration/risk/study:** NDataDecl token separation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p76fail2.xml`
- **Purpose:** Case-sensitive keyword check for `NDATA`.
- **Key symbols/config:** `ndata` lowercase.
- **Dependencies/integration/risk/study:** Must be uppercase.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p76fail3.xml`
- **Purpose:** Missing notation name in NDataDecl.
- **Key symbols/config:** `NDATA>` end.
- **Dependencies/integration/risk/study:** Notation `Name` required.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p76fail4.xml`
- **Purpose:** Invalid notation name lexical form in NDataDecl.
- **Key symbols/config:** `NDATA -unknot`.
- **Dependencies/integration/risk/study:** Error location should be at entity declaration, not later notation declaration.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/oasis/p76pass1.xml`
- **Purpose:** Valid NDataDecl forms for unparsed external entities.
- **Key symbols/config:** `NDATA unknot` single-line and multiline.
- **Dependencies/integration/risk/study:** Positive coverage for section 4.2.2 `NDataDecl`.

---

### Study notes across this group
- `oasis.xml` classification is the key integration contract: `valid`/`invalid` often requires DTD validation; `not-wf` should fail even non-validating parsers.
- Many files intentionally stress lexical boundaries (whitespace placement, case sensitivity, quote matching, delimiter exactness); failures often occur in tokenization before semantic checks.
- External DTD-dependent cases (`SYSTEM "*.dtd"`) require resolver-enabled test runs; disabling external entity loading can turn expected failures into false passes.

