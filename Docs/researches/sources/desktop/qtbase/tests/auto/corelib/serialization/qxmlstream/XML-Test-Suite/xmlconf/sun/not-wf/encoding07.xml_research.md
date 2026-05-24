# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/not-wf/encoding07.xml

Source group: `group-015954-8b3199d31cae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attlist01.xml`
Purpose: negative XML conformance case for illegal ATTLIST type; key construct is `NUTOKEN` (SGML token, not XML); dependency/integration: standalone internal DTD used by `qxmlstream` not-wf suite; risk/study: parser must reject SGML attribute-type aliases instead of accepting legacy SGML syntax.

### `attlist02.xml`
Purpose: reject illegal attribute type; key construct `NUTOKENS` (invalid in XML); dependency/integration: self-contained DTD test input; risk/study: ensures tokenizer does not normalize to `NMTOKENS`.

### `attlist03.xml`
Purpose: reject malformed enumerated type syntax; key construct `(a,b,c)` uses commas (XML requires `|` separators); dependency/integration: internal subset only; risk/study: parser must enforce exact enumeration grammar.

### `attlist04.xml`
Purpose: reject SGML `NUMBER` attribute type; key construct `NUMBER`; dependency/integration: self-contained negative DTD case; risk/study: prevents permissive SGML compatibility mode.

### `attlist05.xml`
Purpose: reject SGML `NUMBERS` type; key construct `NUMBERS`; dependency/integration: internal subset; risk/study: confirms strict XML type vocabulary in ATTLIST declarations.

### `attlist06.xml`
Purpose: reject SGML `NAME` type; key construct `NAME`; dependency/integration: standalone negative sample; risk/study: XML parser should only allow `NMTOKEN/NMTOKENS/ID/...` standard XML names.

### `attlist07.xml`
Purpose: reject SGML `NAMES` type; key construct `NAMES`; dependency/integration: internal DTD only; risk/study: catches over-broad acceptance of SGML declaration sets.

### `attlist08.xml`
Purpose: reject illegal default declaration keyword; key construct `#CURRENT`; dependency/integration: no external refs; risk/study: parser must allow only `#REQUIRED/#IMPLIED/#FIXED` + literal default.

### `attlist09.xml`
Purpose: reject illegal default keyword; key construct `#CONREF`; dependency/integration: self-contained; risk/study: checks SGML-default leakage into XML parser behavior.

### `attlist10.xml`
Purpose: reject malformed start-tag attribute separation; key construct `att1="value1"att2="value2"` (missing required whitespace); dependency/integration: internal DTD defines both attrs; risk/study: lexical boundary enforcement between attributes.

### `attlist11.xml`
Purpose: same missing-whitespace error as `attlist10`, but empty-element form; key construct `<root .../>` with concatenated attributes; dependency/integration: self-contained; risk/study: ensures both normal and empty-element start-tag scanners enforce whitespace.

### `cond.dtd`
Purpose: external DTD used to test conditional section syntax robustness; key constructs `%MAYBE` parameter entity controlling `<![...[` plus typo `EMTPY`; dependency/integration: consumed by `cond01.xml`/`cond02.xml`; risk/study: parser must validate conditional-section keyword and PE-expanded grammar strictly.

### `cond01.xml`
Purpose: provoke invalid conditional-section keyword via PE override; key construct redefines `%MAYBE` as `CDATA`; dependency/integration: depends on external [`cond.dtd`]; risk/study: checks PE substitution interaction before conditional-section parse.

### `cond02.xml`
Purpose: provoke broken conditional section by empty PE value; key construct `%MAYBE` set to empty string; dependency/integration: depends on [`cond.dtd`]; risk/study: ensures parser rejects malformed `<![ ... [` after expansion.

### `content01.xml`
Purpose: reject whitespace before occurrence indicator; key construct `((root) ?)`; dependency/integration: internal element declaration only; risk/study: content-model parser must require `?` directly after token/group.

### `content02.xml`
Purpose: same class for `*`; key construct `((root) *)`; dependency/integration: self-contained; risk/study: verifies strict quantifier tokenization.

### `content03.xml`
Purpose: same class for `+`; key construct `(root +)`; dependency/integration: standalone; risk/study: prevents permissive whitespace-tolerant regex-like parsing.

### `decl01.ent`
Purpose: external parameter entity payload intentionally starting with XML declaration including `standalone`; key construct `<?xml ... standalone="yes"?>`; dependency/integration: referenced by `decl01.xml`; risk/study: only document entity may carry standalone declaration.

### `decl01.xml`
Purpose: ensure parser rejects illegal PE content that includes document-only declaration; key construct `%ent01;` inclusion from `decl01.ent`; dependency/integration: external file [`decl01.ent`]; risk/study: external-entity declaration context checks.

### `dtd00.xml`
Purpose: reject malformed content model sequence; key construct `(foo, bar? foo)` missing comma/operator before second `foo`; dependency/integration: internal declarations for `foo`/`bar`; risk/study: grammar recovery must still report fatal DTD syntax error.

### `dtd01.xml`
Purpose: reject mixed connector misuse; key construct `(foo, bar? | foo)` swapping sequence comma for choice pipe; dependency/integration: internal DTD only; risk/study: enforces deterministic connector grammar per group.

### `dtd02.xml`
Purpose: test PE reference lexing in DTD with illegal expansion target; key constructs `% foo;` (with space) and entity text `<!ATTLIST root>` incomplete declaration; dependency/integration: self-contained; risk/study: parser must both tokenize PE ref correctly and reject invalid injected markup.

### `dtd03.xml`
Purpose: test PE reference split across lines; key construct `%foo` newline `;`; dependency/integration: same bad PE payload as `dtd02`; risk/study: scanner must handle delimiter separation correctly and still flag invalid resulting declaration.

### `dtd04.xml`
Purpose: reject unquoted PUBLIC literal; key construct `PUBLIC -//BadCorp...` without quotes; dependency/integration: internal entity declaration only; risk/study: strict literal quoting in external IDs.

### `dtd05.xml`
Purpose: reject unquoted SYSTEM identifier; key construct `SYSTEM elvis.ent`; dependency/integration: self-contained; risk/study: URI/system-literal quoting validation.

### `dtd07.dtd`
Purpose: external entity with XML declaration missing mandatory `encoding` in text declaration context; key construct `<?xml version="1.0"?>`; dependency/integration: consumed as external subset/entity by `dtd07.xml` and indirectly by `encoding07.xml`; risk/study: distinction between XML declaration vs text declaration requirements.

### `dtd07.xml`
Purpose: ensure external DTD entity lacking required text-decl encoding is rejected; key construct `SYSTEM "dtd07.dtd"`; dependency/integration: depends on [`dtd07.dtd`]; risk/study: external parsed entity declaration validation path.

### `element00.xml`
Purpose: reject incomplete end tag token; key construct trailing `</ro`; dependency/integration: no DTD needed; risk/study: EOF handling in markup state.

### `element01.xml`
Purpose: reject unterminated full-name end tag; key construct `</root` missing `>`; dependency/integration: standalone; risk/study: end-tag close-delimiter enforcement.

### `element02.xml`
Purpose: reject illegal `<% ... %>` construct in element content; key construct server-side-script-like markup; dependency/integration: simple `html` DTD; risk/study: parser must treat `%`-based pseudo-tags as invalid XML markup.

### `element03.xml`
Purpose: same invalid `<% ... %>` class with different payload; key construct embedded script text; dependency/integration: same minimal DTD; risk/study: confirms error independent of attribute-like vs code-like body.

### `element04.xml`
Purpose: reject DTD declaration placed in document content; key construct `<!ELEMENT foo EMPTY>` inside `<root>` element body; dependency/integration: internal subset already closed; risk/study: declaration markup allowed only in DTD, not element content.

### `encoding01.xml`
Purpose: reject bad encoding pseudo-attribute lexical form; key construct `encoding=" utf-8"` (leading space in value); dependency/integration: standalone declaration test; risk/study: strict `EncName` grammar enforcement.

### `encoding02.xml`
Purpose: reject illegal character `/` in encoding name; key construct `encoding="a/b"`; dependency/integration: no external refs; risk/study: encoding-name character class checks.

### `encoding03.xml`
Purpose: reject character reference in encoding declaration; key construct `just&#41;word`; dependency/integration: standalone; risk/study: declaration parser must not expand refs inside encoding name.

### `encoding04.xml`
Purpose: reject illegal `:` in encoding name; key construct `utf:8`; dependency/integration: self-contained; risk/study: `EncName` allows letters/digits/._- only.

### `encoding05.xml`
Purpose: reject arbitrary expression-like encoding token; key construct `@import(sys-encoding)`; dependency/integration: standalone; risk/study: avoids non-standard resolver hooks masquerading as names.

### `encoding06.xml`
Purpose: test well-formed lexical name that may still be unsupported/illegal by processor policy; key construct `XYZ+999` (includes `+`, syntactically questionable and processor-fatal per test comment); dependency/integration: no external refs; risk/study: separation of WF lexical checks vs implementation-supported encodings.

### `encoding07.xml`
Purpose: trigger external general entity parse through malformed external text declaration; key construct `<!ENTITY empty SYSTEM "dtd07.dtd">` and `&empty;`; dependency/integration: depends on [`dtd07.dtd`]; risk/study: entity-expansion path must apply external-entity text-decl rules, not just DTD-subset path.

### `not-sa03.xml`
Purpose: standalone document violating standalone constraints via external entity in attribute value default/reference flow; key constructs `standalone='yes'` with SYSTEM DTD `../valid/sa.dtd` and `&number;` in attribute; dependency/integration: relies on external valid suite DTD; risk/study: non-validating mode may miss standalone VC/fatal handling around external markup declarations/entities.

### `pi.xml`
Purpose: reject malformed processing instruction syntax in DTD; key construct `<?bad-pi+?>` (invalid target/data formatting); dependency/integration: internal subset with PI before root; risk/study: PI grammar in prolog/DTD context.

### `pubid01.xml`
Purpose: reject illegal public identifier characters; key construct apostrophe via entity in PUBLIC literal content (`isn&apos;t` -> `'`); dependency/integration: internal entity declaration only; risk/study: strict `PubidChar` filtering.

### `pubid02.xml`
Purpose: reject `<`/`>` in PUBLIC identifier; key construct `"<illegal>"`; dependency/integration: self-contained; risk/study: catches XML-namechar confusion in public IDs.

### `pubid03.xml`
Purpose: reject `[`/`]` in PUBLIC identifier; key construct `"[illegal]"`; dependency/integration: standalone DTD subset; risk/study: parser must enforce limited pubid alphabet, not generic string literal acceptance.

### `pubid04.xml`
Purpose: reject `{`/`}` in PUBLIC identifier; key construct `"{ illegal }"`; dependency/integration: self-contained; risk/study: additional disallowed punctuation coverage.

### `pubid05.xml`
Purpose: reject SGML-style PUBLIC external ID without required SYSTEM literal; key construct `<!ENTITY e PUBLIC "this is not allowed">`; dependency/integration: standalone negative DTD case; risk/study: XML requires both public and system literals for external entity declarations.

### `sgml01.xml`
Purpose: reject omitted end-tag SGML minimization; key construct `<root>` without closing tag; dependency/integration: simple EMPTY declaration in DTD; risk/study: confirms XML no-tag-omission rule despite SGML heritage.

### `sgml02.xml`
Purpose: reject XML declaration not at document start; key construct leading whitespace before `<?xml ...?>`; dependency/integration: internal DTD then root; risk/study: byte-level prolog positioning rule.

### `sgml03.xml`
Purpose: reject SGML comment syntax feature (`--` inside comment content); key construct comment text containing double hyphen; dependency/integration: simple DTD and root; risk/study: comment lexical constraints.

### `sgml04.xml`
Purpose: reject SGML multi-element ATTLIST target syntax; key construct `<!ATTLIST (root|branch) ...>`; dependency/integration: internal declarations for `root` and `branch`; risk/study: XML ATTLIST name must be single `Name`.

### `sgml05.xml`
Purpose: reject SGML element declaration with grouped names; key construct `<!ELEMENT (bush|tree) ...>`; dependency/integration: internal DTD declarations; risk/study: XML ELEMENT decl requires single element type name.

### `sgml06.xml`
Purpose: reject WebSGML global ATTLIST shorthand; key construct `<!ATTLIST #ALL ...>`; dependency/integration: internal subset; risk/study: parser must not implement SGML global attribute extensions.

### `sgml07.xml`
Purpose: reject omitted-tag minimization flags in ELEMENT declaration; key construct `<!ELEMENT root - o EMPTY>`; dependency/integration: internal DTD only; risk/study: XML ELEMENT syntax has no minimization indicators.

### `sgml08.xml`
Purpose: same as `sgml07` with `- -`; key construct alternate minimization flags; dependency/integration: standalone; risk/study: broad SGML minimization rejection coverage.

### `sgml09.xml`
Purpose: reject SGML exception syntax in content model; key construct `(para*) -footnote`; dependency/integration: internal subset; risk/study: parser should fail on exclusion exceptions unsupported in XML.

### `sgml10.xml`
Purpose: reject SGML inclusion exception syntax; key construct `+(annotation|todo)` appended to model; dependency/integration: internal subset only; risk/study: ensures model parser does not accept SGML inclusions.

### `sgml11.xml`
Purpose: reject SGML `CDATA` declared content in ELEMENT declaration; key construct `<!ELEMENT ROOT CDATA>`; dependency/integration: internal DTD; risk/study: XML ELEMENT content specs are `EMPTY/ANY/Mixed/children`, not SGML declared-content keywords.

### `sgml12.xml`
Purpose: reject SGML `RCDATA` content type; key construct `<!ELEMENT ROOT RCDATA>`; dependency/integration: standalone; risk/study: same declared-content incompatibility class as `sgml11`.

### `sgml13.xml`
Purpose: reject SGML unordered connector `&` in content model; key construct `(a & b & c)`; dependency/integration: defines `a/b/c` and root instance; risk/study: XML allows `,` and `|` only, so connector table must be strict.

### `uri01.xml`
Purpose: reject SYSTEM literal containing URI fragment; key construct `"foo#bar"` in external entity system identifier; dependency/integration: internal DTD with entity `foo`; risk/study: checks URI/reference normalization policy and conformance on fragment prohibition in this test suite context.



