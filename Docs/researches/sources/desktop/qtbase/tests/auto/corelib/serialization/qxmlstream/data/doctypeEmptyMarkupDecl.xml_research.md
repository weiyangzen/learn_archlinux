# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/doctypeEmptyMarkupDecl.xml

Source group: `group-015961-3ffed2902ce7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/001.ref`
Purpose: golden event trace for a valid default namespace URI case; key symbols are `StartDocument`, `DTD`, `NamespaceDeclaration`, and clean `EndDocument`; depends on `001.xml` + `QXmlStreamReader` tokenization; integration role is baseline namespace parsing; risk/study: event text/ordering is brittle.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/001.xml`
Purpose: input fixture with `xmlns="http://example.org/namespace"`; key config includes XML 1.0 declaration, comment, internal DTD; depends on namespace-aware parser; integration role is source for `001.ref`; risk/study: validates plain absolute URI acceptance.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/002.ref`
Purpose: expected trace for fictitious URI scheme namespace; key symbol is namespace URI `zarquon://...`; depends on paired XML and namespace syntax checks; integration role is compatibility test that scheme validity is lexical, not resolvability; risk/study: catches over-strict URI validators.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/002.xml`
Purpose: fixture using `xmlns="zarquon://example.org/namespace"`; key config mirrors 001 with comment/DTD; depends on parser namespace-name rules; integration role is test stimulus for nonstandard scheme; risk/study: should stay valid if parser is standards-compliant.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/003.ref`
Purpose: expected trace for namespace URI containing fragment `#apples`; key symbols are default namespace declaration and normal element closure; depends on parser not rejecting URI fragments; integration role is regression for namespace-name edge handling; risk/study: fragment normalization must not occur.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/003.xml`
Purpose: XML fixture with default namespace containing fragment; key config is same DTD scaffold; depends on namespace lexical acceptance; integration role is feeding `003.ref`; risk/study: confirms fragment-bearing URI maps exactly to `namespaceUri`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/004.ref`
Purpose: trace for deprecated relative namespace URI accepted by this harness; key symbol `namespaceUri="namespaces/zaphod"`; depends on parser policy (historical XML NS tolerance); integration role is compatibility check vs external suites; risk/study: spec-era differences may cause cross-parser mismatch.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/004.xml`
Purpose: fixture with relative namespace name; key config includes slightly odd DTD formatting; depends on parser behavior for deprecated relative URIs; integration role is source for `.ref`; risk/study: portability risk across strict validators.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/005.ref`
Purpose: expected events for same-document relative namespace URI `#beeblebrox`; key symbol is default namespace declaration with fragment-only value; depends on namespace policy; integration role is deprecated-case regression; risk/study: behavior may diverge from strict NS 1.0/1.1.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/005.xml`
Purpose: fixture defining `xmlns="#beeblebrox"`; key config standard prolog/DTD scaffold; depends on parser accepting this lexical form; integration role paired input; risk/study: highlights namespace URI validation looseness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/006.ref`
Purpose: expected trace for non-URI IRI namespace (`rosé`) with `iso-8859-1`; key symbols include `documentEncoding` and non-ASCII namespace; depends on encoding decode path + namespace handling; integration role is i18n namespace edge case; risk/study: transcoding bugs can alter namespace identity.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/006.xml`
Purpose: encoded fixture (`iso-8859-1`) containing non-ASCII namespace char; key config tests decoder before namespace binding; depends on byte-level reader; integration role is source for `006.ref`; risk/study: replacement-char corruption can hide true behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/007.ref`
Purpose: namespace inequality test by capitalization differences; key symbols are three URI variants and three attributes mapped separately; depends on case-sensitive namespace comparison; integration role is correctness oracle for attribute namespace identity; risk/study: accidental URI folding would break this.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/007.xml`
Purpose: input with `xmlns:a/b/c` differing only by case and `a:attr/b:attr/c:attr`; key config includes DTD attribute declarations; depends on namespace-aware attribute resolution; integration role is stimulus for strict string comparison; risk/study: canonicalization should not be applied.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/008.ref`
Purpose: namespace inequality test for escaped vs unescaped URI forms; key symbols include `~`, `%7e`, `%7E` treated as distinct namespaces; depends on no URI normalization in parser; integration role is duplicate-attribute guard edge-case; risk/study: normalizers may incorrectly collapse these.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/008.xml`
Purpose: fixture declaring three escape variants of same apparent path; key config mirrors 007; depends on parser preserving raw namespace strings; integration role is input for inequality checks; risk/study: percent-decoding at namespace layer is a bug.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/009.ref`
Purpose: not-well-formed case where two prefixes bind to identical namespace then same local attr repeats; key symbol is `Invalid` + `Attribute 'b:attr' redefined`; depends on expanded-name uniqueness rules; integration role is duplicate detection oracle; risk/study: parser must compare expanded names, not qnames.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/009.xml`
Purpose: fixture with `xmlns:a` and `xmlns:b` equal then `a:attr`/`b:attr`; key config DTD supports prefixed attrs; depends on namespace expansion; integration role drives `.ref` error path; risk/study: tests subtle duplicate detection.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/010.ref`
Purpose: same duplicate-attribute error but with char reference in namespace declaration; key symbol equality after entity/char ref resolution; depends on attribute value normalization during xmlns processing; integration role ensures canonical namespace value comparison; risk/study: skipping ref expansion would miss duplicate.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/010.xml`
Purpose: uses `xmlns:b="...&#x7E;..."` to match `xmlns:a`; key config same structural scaffold as 009; depends on character-reference resolution in attribute values; integration role triggers duplicate attr error; risk/study: parser consistency across literal and escaped forms.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/011.ref`
Purpose: duplicate-attribute error via entity reference in namespace value; key symbols include `EntityDeclaration tilde` and redefined attr error; depends on DTD entity expansion in xmlns attrs; integration role checks entity-aware namespace equality; risk/study: entity resolution policy affects outcome.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/011.xml`
Purpose: fixture with `<!ENTITY tilde "~">` and `xmlns:b="...&tilde;..."`; key config internal subset entity declaration; depends on entity expansion in namespace declarations; integration role feeds equality test; risk/study: security-driven entity restrictions can alter behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/012.ref`
Purpose: duplicate-attribute error after attribute normalization (`NMTOKEN` xmlns:b with surrounding spaces); key symbol is both namespaces normalized to `urn:xyzzy`; depends on DTD type-aware normalization; integration role verifies normalization before namespace comparison; risk/study: CDATA vs NMTOKEN semantics are critical.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/012.xml`
Purpose: fixture where `xmlns:b=" urn:xyzzy "` and DTD declares `xmlns:b NMTOKEN`; key config intentionally mixes CDATA/NMTOKEN; depends on DTD validation-normalization path; integration role triggers expanded-name collision; risk/study: parser may ignore normalization if non-validating.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/013.ref`
Purpose: malformed QName with multiple colons in attribute name; key symbol error `Expected '=', but got ':'`; depends on tokenizer/qname grammar; integration role syntax error regression; risk/study: error-position text brittle across parser changes.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/013.xml`
Purpose: input with `<bar a:b:attr="1"/>`; key config minimal wrapper element; depends on QName lexical parser; integration role drives bad-name path; risk/study: ensures one-colon QName restriction.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/014.ref`
Purpose: malformed QName with trailing colon in element name; key symbol `Illegal ... got ':'` on start tag; depends on element name parser; integration role negative syntax test; risk/study: parser must fail before namespace resolution.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/014.xml`
Purpose: fixture `<foo: />`; key config direct malformed root; depends on lexical QName rules; integration role emits expected failure; risk/study: whitespace around slash must not mask error.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/015.ref`
Purpose: malformed QName with leading colon; key symbol immediate `Invalid` and expected name-start error; depends on tokenizer start-char set; integration role guards illegal leading colon handling; risk/study: parser recovery should stop early.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/015.xml`
Purpose: fixture `<:foo />`; key config minimal malformed doc; depends on name-start grammar; integration role negative parser check; risk/study: colon cannot initiate QName.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/016.ref`
Purpose: malformed namespace declaration attribute `xmlns:`; key symbol `Expected '=', but got ':'`; depends on attribute name grammar and xmlns special-casing; integration role verifies illegal empty-prefix declaration rejection; risk/study: parser must not treat as valid unbound declaration.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/016.xml`
Purpose: fixture `<foo xmlns:="..."/>`; key config illegal xmlns attribute form; depends on namespace declaration parser; integration role drives expected syntax error; risk/study: edge case for xmlns tokenizer path.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/017.ref`
Purpose: simplest legal no-namespace baseline; key symbols `StartElement foo`/`EndElement foo` only; depends on core element parsing only; integration role sanity baseline for harness; risk/study: useful control case for regressions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/017.xml`
Purpose: fixture `<foo/>` with comment; key config zero namespace declarations; depends on base XML lexer/parser; integration role baseline input; risk/study: isolates namespace subsystem from generic parse correctness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/018.ref`
Purpose: legal default namespace case; key symbols include `namespaceUri` on element and `NamespaceDeclaration`; depends on xmlns default binding logic; integration role baseline for element namespace propagation; risk/study: confirms qualifiedName remains unprefixed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/018.xml`
Purpose: fixture `<foo xmlns="http://example.org/namespace"/>`; key config single default xmlns; depends on namespace scope creation; integration role source for 018 oracle; risk/study: verifies element expanded-name assignment.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/019.ref`
Purpose: legal prefixed element case; key symbols `qualifiedName="a:foo"`, `prefix="a"`, mapped `namespaceUri`; depends on prefix resolution; integration role validates prefixed element parsing; risk/study: expanded/local/prefix triple must stay consistent.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/019.xml`
Purpose: fixture with `<a:foo xmlns:a="..."/>`; key config explicit namespace prefix binding; depends on QName+namespace resolution; integration role stimulus for prefixed element case; risk/study: unbound-prefix detection counterpart is 025.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/020.ref`
Purpose: legal prefixed attribute case on unqualified element; key symbols include attribute namespace URI and namespace declaration; depends on attribute namespace rules (no default ns on unprefixed attrs); integration role validates prefixed attr mapping; risk/study: namespace declaration ordering should not matter.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/020.xml`
Purpose: fixture `<foo xmlns:a="..." a:attr="1"/>`; key config prefixed attr + xmlns; depends on attribute namespace resolution path; integration role feeds 020 expected stream; risk/study: ensures attr prefix binds even when declared in same start tag.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/021.ref`
Purpose: legal default namespace unbinding inside child (`xmlns=""`); key symbols show outer `namespaceUri` and inner no-namespace `foo`; depends on namespace scope stack; integration role checks unbinding semantics in XML 1.0 default ns; risk/study: easy source of scope bugs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/021.xml`
Purpose: nested fixture with outer default namespace and inner empty `xmlns`; key config demonstrates scope transition; depends on namespace context push/pop; integration role drives 021 ref events; risk/study: whitespace events are part of golden output.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/022.ref`
Purpose: legal default namespace rebinding to different URI in child; key symbols show differing `namespaceUri` for two `foo` elements; depends on per-element namespace context; integration role ensures rebinding works; risk/study: stack unwind must restore parent URI.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/022.xml`
Purpose: outer default namespace plus child with different default namespace; key config nested rebinding; depends on namespace scope mechanics; integration role input for rebinding regression; risk/study: tests no leakage across sibling/parent boundaries.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/023.ref`
Purpose: illegal prefixed namespace unbinding (`xmlns:a=""`) in XML 1.0; key symbol `ERROR: Illegal namespace declaration`; depends on namespace version rules; integration role negative compliance case; risk/study: XML 1.0 vs 1.1 semantics divergence.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/023.xml`
Purpose: fixture with inner `<a:foo xmlns:a=""/>`; key config explicit prefix unbind attempt; depends on parser’s namespace-spec version enforcement; integration role triggers not-wf path; risk/study: version-dependent behavior must be explicit in parser settings.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/024.ref`
Purpose: legal prefix rebinding on child element; key symbols show same prefix `a` mapped to different URI per scope; depends on scoped prefix table; integration role validates rebinding correctness; risk/study: resolver must use nearest binding.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/024.xml`
Purpose: nested `<a:foo>` with different `xmlns:a` in child; key config tests overshadowing; depends on namespace context stack; integration role source for prefix-rebind trace; risk/study: expanded names should differ despite same qname.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/025.ref`
Purpose: unbound element prefix error case; key symbols include `qualifiedName="a:foo"` and error `prefix 'a' not declared`; depends on namespace declaration lookup; integration role hard fail path; risk/study: parser should fail at element start.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/025.xml`
Purpose: fixture `<a:foo/>` without xmlns; key config minimal unbound prefix scenario; depends on prefix resolver; integration role input for unbound-element error; risk/study: canonical counterpart to legal 019.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/026.ref`
Purpose: unbound attribute prefix error; key symbol attribute `a:attr` on `<foo>` and undeclared prefix error; depends on attribute prefix resolution; integration role negative attr path; risk/study: failure should occur on same start tag.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/026.xml`
Purpose: fixture `<foo a:attr="1"/>` with no xmlns:a; key config pure unbound attr; depends on namespace validation; integration role stimulus for 026 error; risk/study: confirms attrs are checked independently of element prefix.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/027.ref`
Purpose: reserved `xml` prefix used undeclared but accepted and auto-bound; key symbol attribute namespace URI is XML reserved URI; depends on built-in xml prefix mapping; integration role verifies implicit `xml` behavior; risk/study: non-standard strictness differences across parsers.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/027.xml`
Purpose: fixture `<foo xml:lang="en"/>` without `xmlns:xml`; key config uses reserved prefix only; depends on parser hardcoded xml namespace; integration role input for implicit-binding behavior; risk/study: should never require explicit declaration.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/028.ref`
Purpose: legal explicit declaration of `xml` prefix to canonical URI; key symbol `NamespaceDeclaration(prefix="xml", uri=XML_URI)` and no error; depends on reserved-prefix rule implementation; integration role validates explicit-but-correct case; risk/study: parser must permit this exact mapping only.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/028.xml`
Purpose: fixture explicitly declaring `xmlns:xml="http://www.w3.org/XML/1998/namespace"`; key config reserved prefix with correct URI; depends on namespace declaration validator; integration role stimulus for 028; risk/study: regression target for reserved-prefix handling.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/029.ref`
Purpose: illegal `xml` prefix bound to non-XML URI; key symbol `Illegal namespace declaration`; depends on reserved namespace constraints; integration role negative compliance case; risk/study: must reject even if otherwise syntactically valid.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/029.xml`
Purpose: fixture binding `xmlns:xml` to `http://example.org/namespace`; key config intentionally wrong URI; depends on reserved-prefix validator; integration role produces not-wf error; risk/study: prevents spoofing of xml namespace semantics.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/030.ref`
Purpose: illegal non-`xml` prefix mapped to XML namespace URI; key symbol same illegal-declaration error; depends on bidirectional reserved mapping rule; integration role negative namespace constraint test; risk/study: parser must forbid aliasing XML namespace.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/030.xml`
Purpose: fixture `xmlns:yml="http://www.w3.org/XML/1998/namespace"`; key config wrong prefix for reserved URI; depends on namespace constraints logic; integration role drives error oracle; risk/study: typographic near-miss (`yml`) intentionally traps loose checks.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/031.ref`
Purpose: illegal declaration of `xmlns` prefix itself (even with official URI); key symbol illegal namespace declaration; depends on hard prohibition for `xmlns` prefix bindings; integration role negative spec case; risk/study: protects namespace declaration mechanism integrity.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/031.xml`
Purpose: fixture `xmlns:xmlns="http://www.w3.org/2000/xmlns/"`; key config reserved `xmlns` prefix abuse; depends on declaration validator; integration role triggers not-wf path; risk/study: must fail regardless of URI correctness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/032.ref`
Purpose: illegal declaration of `xmlns` prefix with wrong URI; key symbol same illegal declaration error; depends on same reserved-prefix guard; integration role additional negative variant; risk/study: ensures both correct/incorrect URI variants are rejected.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/032.xml`
Purpose: fixture `xmlns:xmlns="http://example.org/namespace"`; key config invalid reserved prefix mapping; depends on namespace rules; integration role contributes negative coverage breadth; risk/study: avoids false acceptance by generic parser code.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/033.ref`
Purpose: illegal binding of arbitrary prefix to `xmlns` namespace URI; key symbol illegal declaration error; depends on reserved URI constraints; integration role negative namespace-aliasing test; risk/study: parser must block all aliases for xmlns namespace.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/033.xml`
Purpose: fixture `xmlns:ymlns="http://www.w3.org/2000/xmlns/"`; key config wrong-prefix alias of xmlns namespace; depends on URI constraint checks; integration role input for 033 error; risk/study: catches URI-based alias loopholes.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/034.ref`
Purpose: legal declaration of prefix beginning with `xml` but not equal `xml`; key symbol `prefix="xml2"` accepted; depends on reserved-prefix comparison being exact, not prefix-based; integration role positive edge case; risk/study: prevents over-blocking.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/034.xml`
Purpose: fixture `xmlns:xml2="http://example.org/namespace"`; key config near-reserved prefix; depends on QName/prefix validator; integration role proves only exact `xml`/`xmlns` are restricted; risk/study: easy place for simplistic validators to fail.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/035.ref`
Purpose: duplicate attribute using exactly same prefixed name; key symbol error `Attribute 'a:attr' redefined`; depends on attribute uniqueness checks; integration role basic duplicate detection with namespaces; risk/study: must catch before end-tag parsing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/035.xml`
Purpose: fixture with `<bar a:attr="1" a:attr="2"/>`; key config same prefix/URI repeated; depends on tokenizer emitting both attrs then uniqueness validation; integration role input for duplicate detection; risk/study: parser error text should identify second attr.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/036.ref`
Purpose: duplicate attribute with different prefixes bound to same namespace; key symbol `Attribute 'b:attr' redefined`; depends on expanded-name uniqueness (URI+local); integration role advanced duplicate test; risk/study: qname-only dedup would be wrong.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/036.xml`
Purpose: fixture with `a:attr` and `b:attr` under equal namespace URIs; key config separate prefixes same URI; depends on namespace expansion; integration role triggers expanded-name collision; risk/study: catches namespace-aware duplicate logic defects.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/037.ref`
Purpose: valid same local-name attrs in different namespaces; key symbols two distinct `namespaceUri` values for `attr`; depends on expanded-name uniqueness; integration role positive counterpart to 036; risk/study: over-eager duplicate checks would reject valid docs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/037.xml`
Purpose: fixture with `a:attr` and `b:attr` where `a`/`b` map to different URIs; key config dual namespace declarations; depends on correct URI discrimination; integration role valid control for attribute uniqueness rules; risk/study: ensures local-name collision alone is allowed.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/038.ref`
Purpose: valid prefixed and unprefixed attributes sharing local name; key symbols include one namespaced attr and one no-namespace attr; depends on rule that default namespace does not apply to unprefixed attrs; integration role positive edge case; risk/study: common misconception trap.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/038.xml`
Purpose: fixture `<bar a:attr="1" attr="2"/>`; key config prefix declaration only; depends on attribute namespace resolution semantics; integration role validates no-namespace unprefixed attr behavior; risk/study: prevents incorrect default-namespace inheritance for attrs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/039.ref`
Purpose: same as 038 but with default namespace present and element in different namespace; key symbols show unprefixed `attr` still no namespace; depends on attribute namespace rule invariance; integration role regression under added complexity; risk/study: default ns must not affect unprefixed attrs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/039.xml`
Purpose: fixture with `xmlns`, `xmlns:a`, `xmlns:b`, element `b:bar`, attrs `a:attr` and `attr`; key config stress-scopes; depends on independent element/attr namespace handling; integration role input for complex valid uniqueness case; risk/study: scope confusion risk.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/040.ref`
Purpose: valid prefixed + unprefixed attrs with default namespace and element also in default namespace; key symbols again keep unprefixed attr namespace empty; depends on XML NS attr rule; integration role another guard against attr defaulting bugs; risk/study: element namespace should not leak to attrs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/040.xml`
Purpose: fixture default namespace on root and child `bar`; key config includes prefixed attr `a:attr` plus plain `attr`; depends on parser preserving empty namespace for unprefixed attrs; integration role source for 040 oracle; risk/study: validates namespaced attribute matrix.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/041.ref`
Purpose: valid case where element and prefixed attribute share namespace while unprefixed attr remains distinct; key symbols show `a:bar` with `a:attr` + `attr`; depends on expanded-name model; integration role final positive uniqueness variant; risk/study: catches conflation of element namespace with attr namespace.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/041.xml`
Purpose: fixture `<a:bar a:attr="1" attr="2"/>`; key config single prefix declaration and mixed attrs; depends on QName resolution + attr no-default rule; integration role input for 041 validity; risk/study: verifies attr namespace independence in prefixed elements.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/042.ref`
Purpose: invalid processing-instruction target containing colon; key symbol error `Expected ' ' or '?', but got ':'`; depends on Namespaces-in-XML PI-name restriction; integration role negative lexical test; risk/study: some XML parsers allow this when namespaces disabled.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/042.xml`
Purpose: fixture with `<?a:b bogus?>`; key config comment then PI then root; depends on PI target parser; integration role drives not-wf error; risk/study: confirms namespace-aware PI restrictions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/043.ref`
Purpose: invalid entity name containing colon in DTD; key symbol error `Expected ' ', but got ':'`; depends on Name production for entity declarations; integration role DTD lexical negative test; risk/study: parser must reject at declaration parse time.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/043.xml`
Purpose: fixture `<!ENTITY a:b "bogus">`; key config internal subset with element decl; depends on DTD parser name rules; integration role produces `.ref` error; risk/study: namespace-like syntax not allowed for entity names.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/044.ref`
Purpose: invalid notation name containing colon; key symbol same colon-related error in DTD; depends on notation-name grammar; integration role companion negative case to 043; risk/study: ensures consistent rule across DTD declaration types.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/044.xml`
Purpose: fixture `<!NOTATION a:b SYSTEM "notation">`; key config internal subset notation declaration; depends on DTD tokenizer; integration role triggers invalid-name error; risk/study: lexical constraint parity with entities.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/045.ref`
Purpose: valid colon usage inside `ID` attribute value (`a:b`); key symbols show plain attribute value retained; depends on distinction between name syntax and value syntax; integration role prevents over-restricting ID lexical content; risk/study: colon bans apply to names, not values.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/045.xml`
Purpose: fixture with DTD `id ID` and `<foo id="a:b"/>`; key config ID-typed attribute; depends on DTD attribute typing but non-validating token stream; integration role source for valid colon-in-value case; risk/study: avoid conflating QName rules with tokenized data.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/046.ref`
Purpose: valid colon in both `IDREF` and matching `ID` values; key symbols are two `foo` elements with `ref` then nested `id`; depends on value lexical tolerance for ID/IDREF; integration role extends 045 coverage; risk/study: parser is not doing full ID/IDREF validation here.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/046.xml`
Purpose: fixture with DTD `id ID`, `ref IDREF`, values `"a:b"`; key config nested elements demonstrate referencing; depends on DTD parse and attr value handling; integration role input for valid colon values; risk/study: semantics checked as syntax-level only.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/047.ref`
Purpose: valid content containing escaped `<` followed by `]>` text; key symbols include `Characters(text="<bar]>")`; depends on entity decoding in character data; integration role ensures `]>` alone is legal; risk/study: only full `]]>` is forbidden.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/047.xml`
Purpose: fixture `<foo>&lt;bar]></foo>` UTF-8; key config escaped less-than entity; depends on char data decoder; integration role source for legality boundary before forbidden sequence; risk/study: parser must not over-reject `]>`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/048.ref`
Purpose: invalid character data containing forbidden sequence `]]>`; key symbol explicit error `Sequence ']]>' not allowed in content`; depends on content scanner; integration role hard negative for CDATA terminator sequence outside CDATA; risk/study: security-relevant parser correctness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/048.xml`
Purpose: fixture `<foo>illegal sequence]]></foo>`; key config plain text with forbidden token; depends on text parser state machine; integration role trigger for 048 error oracle; risk/study: must fail predictably with stable message.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/051reduced.ref`
Purpose: reduced regression trace for non-Latin element name (`เจมส์`); key symbols are unicode name in start/end events; depends on encoding auto-detection + Unicode NameChar handling; integration role i18n parser regression guard; risk/study: invalid byte streams may still decode differently across platforms.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/051reduced.xml`
Purpose: binary-ish reduced input likely malformed/encoded edge case exercising unicode name parsing; key config appears non-printable bytes; depends on raw byte decoder and BOM handling; integration role reproducer for historical bug; risk/study: file transport/editor normalization can destroy test intent.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/1.ref`
Purpose: baseline namespaced element with `xml:space` attribute; key symbols include `prefix="ns"` and implicit XML namespace URI for `xml:space`; depends on xml reserved prefix mapping; integration role early sanity for namespace+attribute parsing; risk/study: xml namespace must be hardcoded, not declared manually.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/1.xml`
Purpose: compact fixture `<ns:doc ... xml:space="preserve"/>`; key config custom ns + reserved xml prefix use; depends on namespace resolver; integration role source for simple namespace+reserved attr test; risk/study: checks attribute namespace assignment.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/10.ref`
Purpose: invalid XML declaration appearing after root element; key symbols show parsed first element then `Invalid` PI with target `xml`; depends on prolog-position rules; integration role ordering/phase error test; risk/study: parser must reject late XML decl.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/10.xml`
Purpose: fixture with normal element followed by `<?xml version="1.0"?>`; key config declaration out of place; depends on strict document-start checks; integration role drives 10.ref error; risk/study: catches parser that treats late declaration as PI.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/11.ref`
Purpose: verifies `xml:attr` recognized in XML namespace with empty value; key symbols include attribute namespace URI `http://www.w3.org/XML/1998/namespace`; depends on reserved prefix behavior; integration role positive reserved-prefix attribute test; risk/study: ensures empty attribute values still reported.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/11.xml`
Purpose: minimal fixture `<site xml:attr=""/>`; key config reserved prefix without explicit declaration; depends on implicit xml mapping; integration role source for 11.ref; risk/study: strict parsers should still accept.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/12.ref`
Purpose: DTD notation declaration parsing with varied quoting and public identifiers; key symbols are four `NotationDeclaration` entries; depends on DTD parser and publicId grammar; integration role DTD-token coverage; risk/study: quote handling is easy to regress.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/12.xml`
Purpose: fixture defining multiple `<!NOTATION ... PUBLIC ...>` forms; key config diverse punctuation and both quote styles; depends on DTD lexer robustness; integration role generates notation events; risk/study: tokenizer must preserve IDs exactly.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/13.ref`
Purpose: attribute value quoting/escaping test; key symbols values containing `'`, `"`, mixed quotes, punctuation; depends on attribute normalization and quote parsing; integration role lexical robustness for attributes; risk/study: escaping bugs can alter stored values.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/13.xml`
Purpose: fixture with five attributes using mixed quote delimiters and embedded quote chars; key config intentionally tricky literal content; depends on attribute parser; integration role source for 13.ref tokens; risk/study: verifies quote delimiter switching correctness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/14.ref`
Purpose: DTD parameter-entity indirection and tricky entity declaration expansion; key symbols include `%xx`, `%zz`, and resulting `tricky` entity resolved in content; depends on internal subset PE expansion; integration role security/robustness regression; risk/study: entity expansion complexity can mask parser vulnerabilities.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/14.xml`
Purpose: fixture using character refs to encode PE content and inject entity declarations; key config `%xx;` indirection and `&tricky;` usage; depends on DTD entity expansion semantics; integration role exercises subtle PE processing path; risk/study: sensitive to hardening options disabling entity expansion.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/15.ref`
Purpose: extensive CDATA/whitespace/mixed-text tokenization oracle; key symbols distinguish `Characters(whitespace)`, `Characters(CDATA)`, and normal text segments; depends on tokenizer split policy; integration role regression for event boundaries; risk/study: whitespace classification changes will break expectations.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/15.xml`
Purpose: fixture mixing CDATA-only, whitespace-adjacent CDATA, and concatenated text/CDATA segments; key config multiple sibling elements to cover combinations; depends on text coalescing policy; integration role input for detailed token stream test; risk/study: parser options (e.g., text simplification) may alter behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/16.ref`
Purpose: encoding-specific name parsing (`ISO8859-1`) with `ü` in element name plus DOCTYPE; key symbols include `documentEncoding` and non-ASCII element name; depends on decoder and NameChar set; integration role encoding + identifier regression; risk/study: mojibake can flip valid to invalid.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/16.xml`
Purpose: fixture encoded as ISO-8859-1 with `<germanüumlaut/>`; key config declaration + doctype; depends on proper byte decoding before lexical analysis; integration role source for 16.ref; risk/study: file saved in wrong encoding will invalidate test.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/2.ref`
Purpose: namespaced element with `xml:space` and inline text content; key symbols combine namespace metadata and `Characters` token; depends on text parsing + namespace resolution; integration role extends test 1 with content; risk/study: preserves whitespace semantics signal via `xml:space`.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/2.xml`
Purpose: fixture same as file 1 but with text body; key config explicit namespace + `xml:space="preserve"`; depends on parser retaining text content; integration role source for mixed metadata/content case; risk/study: ensures no unintended text trimming.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/20.ref`
Purpose: XHTML doctype + entity/reference behavior in attributes and text; key symbols include DTD public/system IDs, escaped `<`/`>` inside attr value, and `EntityReference(name="nbsp")` in text; depends on DTD handling and entity expansion policy; integration role HTML-like content regression; risk/study: attribute entity handling differs from character data.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/20.xml`
Purpose: fixture with XHTML 1.1 doctype and form/input content; key config contains escaped/named entities in attr and text; depends on parser entity processing mode; integration role feeds 20.ref mixed-token expectations; risk/study: external DTD resolution policy can change entity availability.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/21.ref`
Purpose: large namespace + DTD structure test approximating XHTML fragment; key symbols include entity declarations, namespace declarations, nested html-prefixed elements, and attr values with colon text; depends on DTD parser, namespace stack, and content tokenizer; integration role broad integration regression; risk/study: many moving parts make this a high-sensitivity golden file.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/21.xml`
Purpose: fixture containing rich internal subset and namespaced XHTML-like document tree; key config mixes prefixed and default namespace declarations; depends on robust namespace scope and DTD parsing; integration role full-stack parser stimulus; risk/study: newline/indentation tokens are part of expected trace.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/22.ref`
Purpose: invalid element name from mojibake (`germanÃ¼umlaut`) without matching encoding declaration; key symbols include `Invalid XML name`; depends on Unicode name validation; integration role negative encoding/name validation test; risk/study: environment encoding assumptions can mask failure.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/22.xml`
Purpose: fixture with likely UTF-8 bytes interpreted as Latin-1-like characters in name; key config doctype + malformed name; depends on decoder defaults and NameChar rules; integration role triggers invalid-name path; risk/study: editor re-encoding may change outcome.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/3.ref`
Purpose: positive prolog test with standalone declaration, comment, PI, and empty element; key symbols include `StartDocument(standalone)` and `ProcessingInstruction`; depends on prolog parser ordering; integration role baseline for declaration/comment/PI handling; risk/study: exact PI data formatting is brittle.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/3.xml`
Purpose: fixture `<?xml ... standalone="yes"?>` plus comment/PI then root; key config canonical prolog sequence; depends on prolog tokenizer; integration role source for 3.ref; risk/study: standalone attribute parsing must map to boolean state.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/4.ref`
Purpose: DTD with parameter entity and general entities expanded in attr/text; key symbols show `replace` and `me` declarations and substituted values in output; depends on DTD entity processing and external PE reference handling; integration role entity-expansion positive case; risk/study: external entity policies may alter declaration availability.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/4.xml`
Purpose: fixture with `%e;` plus `&replace;` in attribute and `&me;` in text; key config mixed entity usage; depends on entity resolution semantics differing by context; integration role input for substitution expectations; risk/study: security hardening may disable external PE or substitution.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/5.ref`
Purpose: entity-handling case where some entities remain unresolved tokens/literals; key symbols show attr value keeps `&not;` and text emits `EntityReference(name="me")`; depends on DTD processing order and substitution policy; integration role contrasts with file 4 behavior; risk/study: demonstrates non-uniform expansion contexts.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/5.xml`
Purpose: fixture similar to 4 but with declaration ordering around `%e;` and entities `not`/`me`; key config likely triggers partial availability; depends on entity parser + external subset behavior; integration role stimulus for unresolved entity events; risk/study: subtle and parser-specific semantics.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/6.ref`
Purpose: whitespace classification test in mixed element content; key symbols differentiate pure whitespace and non-whitespace `Characters`; depends on tokenizer whitespace detection; integration role baseline for `isWhitespace` behavior; risk/study: typo in sample text (`whitepace`) is intentional fixture data.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/6.xml`
Purpose: compact single-line fixture with spacing around/inside `<paragraph>` nodes; key config two paragraph cases (space-only vs text); depends on text scanner; integration role source for whitespace-token expectations; risk/study: formatting edits can break test semantics.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/7.ref`
Purpose: mixed normal text and CDATA section tokenization; key symbols show separate `Characters(text)` and `Characters(CDATA)` events; depends on CDATA parser path; integration role ensures CDATA boundaries preserved in stream; risk/study: coalescing settings could merge tokens.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/7.xml`
Purpose: fixture with inline `<![CDATA[...]]>` between text runs; key config simple one-element content; depends on CDATA handling; integration role input for mixed text token tests; risk/study: confirms CDATA not treated as markup text.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/8.ref`
Purpose: invalid XML declaration not at document start (leading newline); key symbol `processingInstructionTarget="xml"` with start-position error; depends on prolog placement enforcement; integration role negative declaration-position test; risk/study: whitespace before declaration must cause failure.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/8.xml`
Purpose: fixture starts with blank line before `<?xml ?>`; key config malformed/empty XML declaration; depends on strict first-token rule; integration role drives 8.ref error; risk/study: also probes incomplete declaration grammar.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/9.ref`
Purpose: malformed XML declaration missing required `version`; key symbol error `Expected 'version', but got '?'`; depends on XML declaration parser; integration role grammar-negative baseline; risk/study: message wording is parser-version sensitive.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/9.xml`
Purpose: fixture `<?xml ?>` then root; key config deliberately broken declaration; depends on declaration grammar checker; integration role source for immediate parse failure; risk/study: parser should fail before reading root element.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/books.ref`
Purpose: small realistic document parse trace with encoding and attributes; key symbols include `documentEncoding="ISO-8859-1"` and nested elements; depends on standard XML parsing path; integration role smoke test with common sample data; risk/study: whitespace/newline tokens intentionally preserved.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/books.xml`
Purpose: simple bookstore sample XML in ISO-8859-1; key config title attr + author text; depends on charset decoding and basic tree tokenization; integration role human-readable sanity fixture; risk/study: straightforward baseline for debugging token streams.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/carriagereturn+nul.ref`
Purpose: invalid control-character robustness test in declaration line; key symbol error `Invalid XML character` with malformed PI target `xml_`; depends on low-level character validity checks; integration role parser hardening case; risk/study: binary/control chars can cause platform-specific behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/carriagereturn+nul.xml`
Purpose: fixture containing carriage return/NUL around pseudo-declaration; key config non-printable bytes in prolog; depends on raw byte scanning and XML char range enforcement; integration role input for robustness error path; risk/study: editors may strip/control-transform bytes.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/colonInPI.ref`
Purpose: explicit test that colon in PI target is disallowed when namespaces constraints apply; key symbols are explanatory comment and colon-related error; depends on PI target name validation; integration role complements 042 with embedded PI context; risk/study: standards interpretation differences possible.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/colonInPI.xml`
Purpose: fixture with `<?target:withColon data?>` inside element; key config surrounding comment and container element; depends on PI lexical checks during content parsing; integration role triggers expected invalid token; risk/study: useful for ensuring consistent namespace-mode behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/doctypeEmptyMarkupDecl.ref`
Purpose: validates acceptance of empty internal subset `<!DOCTYPE doc []>`; key symbols include DTD token with no declarations and normal element parse; depends on doctype parser allowing empty markup decl list; integration role positive DTD edge case; risk/study: parser should not require at least one declaration.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/doctypeEmptyMarkupDecl.xml`
Purpose: fixture with comment + empty doctype subset + `<doc></doc>`; key config minimal DTD construct; depends on DTD grammar implementation; integration role source for empty-markup acceptance; risk/study: whitespace around brackets can expose lexer bugs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/duplicatedattributes.ref`
Purpose: stress-case oracle for huge repeated attribute list and duplicate detection performance; key symbols show initial duplicate `b` then massive placeholder attribute parsing before final `Attribute 'b' redefined`; depends on start-tag attribute table handling; integration role robustness/perf regression; risk/study: guards against O(n²), overflow, or delayed duplicate detection bugs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/duplicatedattributes.xml`
Purpose: oversized fixture with thousands of repeated `b="..."` attributes on one element; key config intentionally pathological start-tag length; depends on lexer buffer growth and attribute dedup logic; integration role feeds stress oracle; risk/study: high memory/time sensitivity and potential parser DoS vector.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/mixedContent.ref`
Purpose: comprehensive token-order oracle for comments, PIs, and text interleaving in mixed content; key symbols are many `Comment`, `ProcessingInstruction`, and segmented `Characters` events; depends on event-stream ordering guarantees; integration role high-value regression for non-element node handling; risk/study: any token coalescing/reordering change will cascade failures.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/mixedContent.xml`
Purpose: fixture matrix covering comment-before/after text, PI/comment permutations, and split text chunks; key config nested sections `<comments>`, `<PIs>`, `<mixed>`; depends on parser preserving exact lexical order; integration role source for mixed-node event fidelity; risk/study: indentation whitespace also part of expected stream.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/namespaceCDATA.ref`
Purpose: tests namespace declarations implied via DTD `#FIXED` CDATA attributes (`xmlns` and `xmlns:pre`); key symbols show namespace URIs assigned to `<foo>` and `<pre:bar>` without explicit xmlns in elements; depends on DTD default/fixed attribute application; integration role critical for DTD-driven namespace binding behavior; risk/study: many parsers skip applying defaults when non-validating.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/namespaceCDATA.xml`
Purpose: fixture with DTD fixing namespace attributes and body elements omitting explicit xmlns; key config `<!ATTLIST ... xmlns ... #FIXED ...>`; depends on DTD default attribute injection + namespace processing; integration role stimulus for implicit namespace resolution; risk/study: subtle interaction between DTD and namespace layers.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/namespaces`
Purpose: manifest/index for Richard Tobin XML Namespaces 1.0 test suite subset; key symbols are `<TEST ... URI=... TYPE=...>` metadata (valid/error/not-wf/invalid, section refs); depends on harness logic mapping URIs to `*.xml`/`*.ref`; integration role drives which cases run and expected classification provenance; risk/study: metadata may intentionally differ from Qt’s pass/fail semantics (historical compatibility).

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul0.ref`
Purpose: NUL-byte robustness baseline expecting premature EOF; key symbol `ERROR: Premature end of document`; depends on low-level reader handling of illegal chars at start; integration role hardening regression; risk/study: platform NUL treatment differences.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul0.xml`
Purpose: fixture containing only NUL byte; key config binary minimal file; depends on raw parser input handling; integration role source for nul0 error; risk/study: editors/tools can silently remove NUL.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul1.ref`
Purpose: malformed start `<` followed by NUL expecting premature EOF; key symbols include same EOF error; depends on tokenizer resilience mid-token; integration role incremental NUL corruption case; risk/study: ensures deterministic failure mode.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul1.xml`
Purpose: fixture bytes `<` + NUL; key config partial tag then binary; depends on lexer state transition on control chars; integration role input for nul1 failure; risk/study: confirms parser does not overrun buffers.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul2.ref`
Purpose: declaration-like prefix `<?` then NUL leading to name-start error; key symbol `Expected '[a-zA-Z]', but got ' '`; depends on PI/declaration target scanning; integration role targeted parser-state corruption check; risk/study: NUL rendering may appear as space in diagnostics.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul2.xml`
Purpose: fixture `<?` followed by NUL; key config incomplete PI start; depends on token target parser; integration role source for nul2 error; risk/study: binary chars in prolog are frequent fuzzing inputs.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul3.ref`
Purpose: partial `<?xml` then NUL expecting missing `version`; key symbol `Expected 'version'`; depends on declaration grammar under abrupt binary interruption; integration role malformed-declaration robustness case; risk/study: error text may vary with tokenizer internals.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul3.xml`
Purpose: fixture with `<?xml` then NUL; key config truncated declaration; depends on prolog parser continuation rules; integration role drives nul3 reference error; risk/study: file viewers can misrepresent embedded NUL.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul3bis.ref`
Purpose: variant of nul3 with trailing `>` after NUL but still missing `version`; key symbol same expected-version error; depends on parser ignoring post-NUL garbage for declaration completeness; integration role variant robustness coverage; risk/study: validates consistent diagnostics across near-equivalent corruptions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul3bis.xml`
Purpose: fixture `<?xml` + NUL + `>`; key config malformed declaration closure after control byte; depends on declaration scanner resilience; integration role input for nul3bis; risk/study: ensures parser doesn’t falsely recover.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul4.ref`
Purpose: partial `<?xml ` then NUL, expecting `version`; key symbol identical missing-version error; depends on declaration parser after whitespace; integration role additional corruption position coverage; risk/study: whitespace-state path can differ from nul3.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul4.xml`
Purpose: fixture `<?xml ` followed by NUL; key config declaration broken after required space; depends on next-token retrieval; integration role source for nul4; risk/study: helps isolate grammar vs character-validity failures.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul4bis.ref`
Purpose: nul4 variant with trailing `>` still expecting version token; key symbol same error; depends on parser’s inability to skip missing mandatory token; integration role consistency check for malformed declaration closure; risk/study: protects against accidental silent acceptance.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul4bis.xml`
Purpose: fixture `<?xml ` + NUL + `>`; key config broken declaration with explicit close marker; depends on strict declaration grammar enforcement; integration role source for nul4bis; risk/study: catches overly permissive recovery behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul5.ref`
Purpose: valid XML declaration followed by NUL where start tag expected; key symbol error `Start tag expected`; depends on post-prolog document element detection; integration role corruption-after-prolog robustness case; risk/study: ensures parser stops cleanly on illegal byte.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/nul5.xml`
Purpose: fixture `<?xml version="1.0"?>` then NUL; key config prolog is valid before corruption; depends on transition from prolog to root element state; integration role drives nul5 failure expectation; risk/study: differentiates declaration parsing from document-body validation.

