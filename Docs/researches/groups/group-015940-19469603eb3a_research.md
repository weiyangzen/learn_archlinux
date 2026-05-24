### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/valid/P77/ibm77v01.dtd`
- **Purpose:** External DTD for a valid XML 1.1 case using a non-ASCII element name.
- **Key symbols/config:** `<!ELEMENT Ànode EMPTY>`, `<!ELEMENT root ANY>`, wrapped in conditional section `<![INCLUDE[ ... ]]>`; XML declaration is `version='1.0'`.
- **Deps/integration/risk/study:** Consumed by `ibm77v01.xml`; checks parser acceptance of `À` in names across XML 1.1 doc + XML 1.0 DTD mix.

### `.../P77/ibm77v01.xml`
- **Purpose:** Main test document for case v01.
- **Key symbols/config:** `<?xml version='1.1'?>`, external DOCTYPE `SYSTEM "ibm77v01.dtd"`, instance `<Ànode/>`.
- **Deps/integration/risk/study:** Depends on v01 DTD declarations; validates end-to-end name tokenization with extended Latin start char.

### `.../P77/ibm77v02.dtd`
- **Purpose:** DTD variant testing another high Unicode element name.
- **Key symbols/config:** Declares `῿node` and `root`; XML declaration `1.0`, UTF-8.
- **Deps/integration/risk/study:** Used by `ibm77v02.xml`; useful for boundary behavior around Greek/U+1FFF-class name chars.

### `.../P77/ibm77v02.xml`
- **Purpose:** XML 1.1 document instantiating `῿node`.
- **Key symbols/config:** External DTD `ibm77v02.dtd`; root contains `<῿node/>`.
- **Deps/integration/risk/study:** Confirms parser matches DTD-declared non-ASCII name exactly.

### `.../P77/ibm77v03.dtd`
- **Purpose:** DTD case using compatibility ideograph-like character in element name.
- **Key symbols/config:** `<!ELEMENT 更node EMPTY>`, `<!ELEMENT root ANY>`.
- **Deps/integration/risk/study:** Paired with `ibm77v03.xml`; stresses Unicode category handling for NameStartChar.

### `.../P77/ibm77v03.xml`
- **Purpose:** XML 1.1 instance for v03 name test.
- **Key symbols/config:** DOCTYPE to `ibm77v03.dtd`; contains `<更node/>`.
- **Deps/integration/risk/study:** Integration target is QName scanner/validator correctness for unusual BMP characters.

### `.../P77/ibm77v04.ent`
- **Purpose:** External general entity payload with repeated non-ASCII empty elements.
- **Key symbols/config:** `<Önode/><Önode/><Önode/>`; XML decl 1.0 UTF-8.
- **Deps/integration/risk/study:** Pulled by `ibm77v04.xml` entity `e`; checks expansion into content model `Önode*`.

### `.../P77/ibm77v04.xml`
- **Purpose:** Validates external entity expansion into element content.
- **Key symbols/config:** Internal DTD declares `doc (Önode*)`, `Önode EMPTY`, and `<!ENTITY e SYSTEM "ibm77v04.ent">`.
- **Deps/integration/risk/study:** Tests parser behavior for external parsed entity + non-ASCII element names in replacement text.

### `.../P77/ibm77v05.ent`
- **Purpose:** External entity variant using `῿node`.
- **Key symbols/config:** Repeated `<῿node/>`; XML 1.0 UTF-8 declaration.
- **Deps/integration/risk/study:** Consumed by v05 XML; similar coverage with different NameStartChar.

### `.../P77/ibm77v05.xml`
- **Purpose:** Entity expansion test for `῿node*` model.
- **Key symbols/config:** Declares `doc (῿node*)`, `῿node EMPTY`, external entity `e`.
- **Deps/integration/risk/study:** Ensures external content with high Unicode names validates against internal DTD.

### `.../P77/ibm77v06.ent`
- **Purpose:** External entity carrying `<更root/>` repeats.
- **Key symbols/config:** Three sibling `更root` elements; XML 1.0 UTF-8 declaration.
- **Deps/integration/risk/study:** Loaded by v06 XML; exercises non-ASCII name handling during entity replacement.

### `.../P77/ibm77v06.xml`
- **Purpose:** Valid XML 1.1 doc with external entity expansion.
- **Key symbols/config:** `doc (更root*)`, `更root EMPTY`, entity `e`.
- **Deps/integration/risk/study:** Integrates DTD validator + external entity reader; checks Unicode-name consistency.

### `.../P77/ibm77v07.dtd`
- **Purpose:** DTD written as XML 1.1 itself.
- **Key symbols/config:** XML decl `version='1.1'`; declares `Ønode` and `root`.
- **Deps/integration/risk/study:** Used by v07 XML; isolates effect of XML-version of external subset on name acceptance.

### `.../P77/ibm77v07.xml`
- **Purpose:** v07 document for `Ønode` declaration in XML 1.1 DTD.
- **Key symbols/config:** XML 1.1 doc + external DTD `ibm77v07.dtd`; `<Ønode/>`.
- **Deps/integration/risk/study:** Verifies parser handles XML 1.1 in both document and DTD streams.

### `.../P77/ibm77v08.dtd`
- **Purpose:** XML 1.1 DTD variant with `῿node`.
- **Key symbols/config:** `<!ELEMENT ῿node EMPTY>`, `root ANY`.
- **Deps/integration/risk/study:** Paired with v08 XML; cross-check against earlier XML 1.0 DTD variants.

### `.../P77/ibm77v08.xml`
- **Purpose:** XML 1.1 instance for v08.
- **Key symbols/config:** External subset `ibm77v08.dtd`; node `<῿node/>`.
- **Deps/integration/risk/study:** Valid-path test for Unicode name + XML 1.1 external subset.

### `.../P77/ibm77v09.dtd`
- **Purpose:** XML 1.1 DTD using `更node`.
- **Key symbols/config:** Declares `更node EMPTY`, `root ANY`.
- **Deps/integration/risk/study:** Paired with v09 XML; catches regressions in Name production tables.

### `.../P77/ibm77v09.xml`
- **Purpose:** XML 1.1 instance exercising v09 DTD.
- **Key symbols/config:** External DOCTYPE `ibm77v09.dtd`; element `<更node/>`.
- **Deps/integration/risk/study:** Integration focus is strict name-char acceptance under XML 1.1 parsing.

### `.../P77/ibm77v10.ent`
- **Purpose:** External entity with lowercase umlaut-start element names.
- **Key symbols/config:** `<öroot/>` repeated; XML 1.1 UTF-8 declaration.
- **Deps/integration/risk/study:** Injected by v10 XML; checks lower-case accented NameStartChar support.

### `.../P77/ibm77v10.xml`
- **Purpose:** Entity-expansion validation case for `öroot`.
- **Key symbols/config:** Internal DTD `doc (öroot*)`, `öroot EMPTY`, external entity `e`.
- **Deps/integration/risk/study:** Ensures external parsed entity content validates structurally and lexically.

### `.../P77/ibm77v11.ent`
- **Purpose:** External entity with `῿root` repeated.
- **Key symbols/config:** XML 1.1 declaration, three empty `῿root` elements.
- **Deps/integration/risk/study:** Used by v11 XML; similar Unicode boundary coverage.

### `.../P77/ibm77v11.xml`
- **Purpose:** XML 1.1 doc validating `῿root*` sequence from external entity.
- **Key symbols/config:** Declares `῿root` in internal subset and expands `&e;`.
- **Deps/integration/risk/study:** Integration role is parser+DTD+entity pipeline correctness.

### `.../P77/ibm77v12.ent`
- **Purpose:** External entity with `更root` repeats.
- **Key symbols/config:** XML 1.1 decl and triple `<更root/>`.
- **Deps/integration/risk/study:** Consumed by v12 XML; probes rare-codepoint name support during expansion.

### `.../P77/ibm77v12.xml`
- **Purpose:** Validates entity replacement with `更root*` content model.
- **Key symbols/config:** Internal DTD declares `doc`, `更root`, and external entity.
- **Deps/integration/risk/study:** Coverage for synchronization between declaration and expanded markup tokens.

### `.../P77/ibm77v13.dtd`
- **Purpose:** DTD without XML declaration, testing parser defaults.
- **Key symbols/config:** `<!ELEMENT ønode EMPTY>`, `<!ELEMENT root ANY>`, in `INCLUDE` conditional section.
- **Deps/integration/risk/study:** Used by v13 XML; studies behavior when external subset lacks explicit version/encoding decl.

### `.../P77/ibm77v13.xml`
- **Purpose:** XML 1.1 doc referencing declaration-less DTD.
- **Key symbols/config:** DOCTYPE `ibm77v13.dtd`; element `<ønode/>`.
- **Deps/integration/risk/study:** Checks default encoding/version handling does not break Unicode name parsing.

### `.../P77/ibm77v14.dtd`
- **Purpose:** Declaration-less DTD variant with `῿node`.
- **Key symbols/config:** `῿node EMPTY`, `root ANY`.
- **Deps/integration/risk/study:** Paired with v14 XML; same parser-default path with different code point.

### `.../P77/ibm77v14.xml`
- **Purpose:** XML instance for v14 DTD case.
- **Key symbols/config:** External DOCTYPE + `<῿node/>`.
- **Deps/integration/risk/study:** Ensures declaration omission in DTD still yields valid name recognition.

### `.../P77/ibm77v15.dtd`
- **Purpose:** Declaration-less DTD variant with `更node`.
- **Key symbols/config:** `更node` and `root` element declarations.
- **Deps/integration/risk/study:** Used by v15 XML; highlights compatibility-ideograph handling under implicit DTD parsing defaults.

### `.../P77/ibm77v15.xml`
- **Purpose:** XML 1.1 document for v15.
- **Key symbols/config:** DOCTYPE `ibm77v15.dtd`; contains `<更node/>`.
- **Deps/integration/risk/study:** Tests full parse path for external subset lacking prolog.

### `.../P77/ibm77v16.ent`
- **Purpose:** External entity without XML declaration containing `˿root`.
- **Key symbols/config:** `<˿root/><˿root/><˿root/>`.
- **Deps/integration/risk/study:** Loaded by v16 XML; exercises entity parsing defaults + Unicode name char near modifier range.

### `.../P77/ibm77v16.xml`
- **Purpose:** Valid document using external entity v16.
- **Key symbols/config:** Internal DTD `doc (˿root*)`, `˿root EMPTY`, `ENTITY e`.
- **Deps/integration/risk/study:** Integration role is validating declaration-less entity text as parsed markup.

### `.../P77/ibm77v17.ent`
- **Purpose:** Declaration-less external entity with `῿root`.
- **Key symbols/config:** Triple `<῿root/>`.
- **Deps/integration/risk/study:** Consumed by v17 XML; repeats coverage on another high-plane-adjacent character.

### `.../P77/ibm77v17.xml`
- **Purpose:** Entity expansion + DTD validation for `῿root*`.
- **Key symbols/config:** Internal subset declares `῿root` and entity `e`.
- **Deps/integration/risk/study:** Useful for regressions in tokenizer when entity file has no prolog.

### `.../P77/ibm77v18.ent`
- **Purpose:** Declaration-less entity with `更root`.
- **Key symbols/config:** Three `更root` empties.
- **Deps/integration/risk/study:** Used by v18 XML; tests default-encoded external entity + uncommon NameStartChar.

### `.../P77/ibm77v18.xml`
- **Purpose:** Completes v18 expansion/validation case.
- **Key symbols/config:** `doc (更root*)`, `更root EMPTY`, external `e`.
- **Deps/integration/risk/study:** Integration verifies parser keeps entity-expanded element names exact.

### `.../P77/ibm77v19.dtd`
- **Purpose:** DTD case for XML 1.1 control-character references in entity values.
- **Key symbols/config:** `root (#PCDATA)` plus internal entity `root_content` containing `&#x7F;`.
- **Deps/integration/risk/study:** Referenced by v19 XML (entity not used in instance); still tests DTD parser acceptance of `0x7F` char ref.

### `.../P77/ibm77v19.xml`
- **Purpose:** Minimal valid document to load v19 DTD.
- **Key symbols/config:** XML 1.1, external DTD, body `<root>Test</root>`.
- **Deps/integration/risk/study:** Indirectly validates DTD entity declaration parsing even when entity is unused.

### `.../P77/ibm77v20.dtd`
- **Purpose:** Same pattern as v19 with `&#x0080;`.
- **Key symbols/config:** PCDATA root and `root_content` entity containing control-range char ref.
- **Deps/integration/risk/study:** Used by v20 XML; probes XML 1.1-allowed C1 control char references.

### `.../P77/ibm77v20.xml`
- **Purpose:** Carrier document for v20 DTD parse.
- **Key symbols/config:** External DOCTYPE to `ibm77v20.dtd`, simple text node.
- **Deps/integration/risk/study:** Ensures parser doesn’t reject DTD solely due to `&#x0080;` entity value.

### `.../P77/ibm77v21.dtd`
- **Purpose:** DTD control-char ref variant with `&#x009E;`.
- **Key symbols/config:** Same structure (`root`, `root_content`).
- **Deps/integration/risk/study:** Feeds v21 XML; extends C1 range coverage.

### `.../P77/ibm77v21.xml`
- **Purpose:** Loads v21 DTD under XML 1.1.
- **Key symbols/config:** External subset and plain `Test` content.
- **Deps/integration/risk/study:** Integration point is DTD-level validity, not instance-level entity usage.

### `.../P77/ibm77v22.ent`
- **Purpose:** External entity containing only char ref `&#x007F;`.
- **Key symbols/config:** XML 1.1 declaration; single numeric reference.
- **Deps/integration/risk/study:** Expanded by v22 XML into `#PCDATA`; validates reference acceptance in external parsed entities.

### `.../P77/ibm77v22.xml`
- **Purpose:** Tests runtime expansion of control-char reference entity.
- **Key symbols/config:** Internal DTD defines `doc (#PCDATA)` and entity `e` from `ibm77v22.ent`; content `<doc>&e;</doc>`.
- **Deps/integration/risk/study:** Checks entity loader + character reference decoding path.

### `.../P77/ibm77v23.ent`
- **Purpose:** External entity with `&#x0080;`.
- **Key symbols/config:** XML 1.1 declaration, one numeric reference.
- **Deps/integration/risk/study:** Used by v23 XML; extends parsed-entity char-ref coverage into C1 controls.

### `.../P77/ibm77v23.xml`
- **Purpose:** Expands entity v23 into PCDATA.
- **Key symbols/config:** Declares `doc (#PCDATA)` and external entity `e`.
- **Deps/integration/risk/study:** Integration target is text decoder behavior under XML 1.1 char rules.

### `.../P77/ibm77v24.ent`
- **Purpose:** External entity with `&#x009F;`.
- **Key symbols/config:** XML 1.1 prolog + single numeric char reference.
- **Deps/integration/risk/study:** Pulled by v24 XML; verifies upper C1 boundary handling.

### `.../P77/ibm77v24.xml`
- **Purpose:** v24 driver document for external entity expansion.
- **Key symbols/config:** Internal entity declaration `e SYSTEM "ibm77v24.ent"` and `<doc>&e;</doc>`.
- **Deps/integration/risk/study:** Tests char-ref acceptance during entity substitution into document content.

### `.../P77/ibm77v25.dtd`
- **Purpose:** DTD entity value containing comment markup text plus control char refs.
- **Key symbols/config:** `root_content` value `"<!-- &#x007F;&#x008F;-->"`.
- **Deps/integration/risk/study:** Loaded by v25 XML; studies whether parser allows these refs inside markup-like replacement text in entity values.

### `.../P77/ibm77v25.xml`
- **Purpose:** Carrier XML for v25 DTD parse.
- **Key symbols/config:** XML 1.1 doc, external DTD, simple root text.
- **Deps/integration/risk/study:** Entity likely unused; primary check is DTD acceptance and non-fatal parsing of declaration.

### `.../P77/ibm77v26.dtd`
- **Purpose:** DTD entity value containing PI-like text and control char refs.
- **Key symbols/config:** `root_content` as `"<?PITarget &#x0080;&#x0090; PIData?>"`.
- **Deps/integration/risk/study:** Used by v26 XML; validates handling of control refs in entity values that resemble processing instructions.

### `.../P77/ibm77v26.xml`
- **Purpose:** Loads v26 DTD in XML 1.1 context.
- **Key symbols/config:** External DTD `ibm77v26.dtd`; body `Test`.
- **Deps/integration/risk/study:** Integration emphasis is DTD parser conformance, not replacement usage.

### `.../P77/ibm77v27.dtd`
- **Purpose:** DTD with XML declaration that omits version but sets UTF-8; tests entity with control refs.
- **Key symbols/config:** `<?xml encoding='UTF-8'?>`, `root_content "&#x009F;&#x0081;"`.
- **Deps/integration/risk/study:** Consumed by v27 XML; risk area is parser tolerance of minimal XML declaration in external subset.

### `.../P77/ibm77v27.xml`
- **Purpose:** Driver doc for v27 external DTD.
- **Key symbols/config:** XML 1.1 instance, external subset, plain text root.
- **Deps/integration/risk/study:** Checks compatibility of XML 1.1 document with atypical DTD prolog form.

### `.../P77/ibm77v28.ent`
- **Purpose:** External entity with multiple control char refs (`7F`, `9F`, `80`).
- **Key symbols/config:** No XML declaration; pure numeric-reference sequence.
- **Deps/integration/risk/study:** Expanded by v28 XML; tests declaration-less external entity decoding of multiple refs.

### `.../P77/ibm77v28.xml`
- **Purpose:** Applies `ibm77v28.ent` as PCDATA.
- **Key symbols/config:** Internal subset defines `doc (#PCDATA)` and `e`.
- **Deps/integration/risk/study:** Integration focus: entity resolver + char-ref parser with mixed control range values.

### `.../P77/ibm77v29.ent`
- **Purpose:** External entity with refs `&#x0085;&#x008F;`.
- **Key symbols/config:** No XML declaration.
- **Deps/integration/risk/study:** Used by v29 XML; includes `0x85`, historically line-break-sensitive in some parsers.

### `.../P77/ibm77v29.xml`
- **Purpose:** Entity-expansion case for v29 controls.
- **Key symbols/config:** `doc (#PCDATA)` and `e SYSTEM "ibm77v29.ent"`.
- **Deps/integration/risk/study:** Good regression probe for newline normalization vs literal character handling.

### `.../P77/ibm77v30.ent`
- **Purpose:** External entity with XML declaration (encoding only) and refs `&#x0001;&#x007F;`.
- **Key symbols/config:** `<?xml encoding='UTF-8'?>` plus two numeric references including very low control char `0x01`.
- **Deps/integration/risk/study:** Consumed by v30 XML; highest-risk compatibility case because some parsers reject low controls outside XML 1.1 rules.

### `.../P77/ibm77v30.xml`
- **Purpose:** Final driver document for external entity control-char test.
- **Key symbols/config:** XML 1.1 doc with internal DTD (`doc #PCDATA`, external entity `e`), content `&e;`.
- **Deps/integration/risk/study:** Integrates entity loading, XML declaration handling in entity file, and XML 1.1 character validity enforcement.
