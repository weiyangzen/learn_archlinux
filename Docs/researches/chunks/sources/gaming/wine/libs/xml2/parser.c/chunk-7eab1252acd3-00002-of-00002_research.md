## `parser.c` (chunk `262144-433894`) — Research Notes

### Purpose in this chunk
This chunk implements the core XML parsing flow for libxml2-style parsing in Wine’s `libs/xml2/parser.c`, covering:

- Attribute/value parsing and normalization (`xmlParseAttribute2`, `xmlParseAttValueInternal` path)
- Start/end tag parsing with namespace and duplicate-attribute checks (`xmlParseStartTag2`, `xmlParseEndTag2`)
- Content/CDATAs (`xmlParseContentInternal`, `xmlParseCDSect`)
- Full-document and external-entity entry points (`xmlParseDocument`, `xmlParseExtParsedEnt`, `xmlParseExternalEntityPrivate`)
- Push/incremental parser state machine (`xmlParseTryOrFinish`, `xmlParseChunk`)
- Context setup/reset/read front-ends (`xmlCreate*ParserCtxt`, `xmlRead*`, `xmlCtxtRead*`, `xmlCtxtReset`, option application)

### Important symbols and configuration
- Parser state machine:
  - `ctxt->instate` drives states like `XML_PARSER_START`, `XML_PARSER_XML_DECL`, `XML_PARSER_CONTENT`, `XML_PARSER_DTD`, `XML_PARSER_EPILOG`, `XML_PARSER_EOF`.
  - Push parser transition core is `xmlParseTryOrFinish`.
- Namespace/attribute handling:
  - Namespace stack via `xmlParserNsPush/xmlParserNsPop/xmlParserNsLookup`.
  - Attribute uniqueness via open-addressed hash helpers:
    - `xmlAttrHashInsert` (name+URI uniqueness)
    - `xmlAttrHashInsertQName` (fallback QName duplicate detection)
- Length/DoS guards:
  - `XML_PARSE_HUGE` toggles larger limits (`XML_MAX_HUGE_LENGTH`, name/text limits).
  - Attribute/CDATAs enforce max lengths; entity amplification tracked (`sizeentities`, `sizeentcopy`, `maxAmpl` setter exists).
- Parser options plumbing:
  - `xmlCtxtUseOptionsInternal` maps flags (`XML_PARSE_NOENT`, `DTDLOAD`, `DTDATTR`, `NOBLANKS`, `PEDANTIC`, `HUGE`, `NONET`, etc.) into context behavior.
- SAX integration:
  - Callbacks are central (`startDocument`, `startElementNs`, `characters/cdataBlock`, `endElementNs`, `endDocument`, `externalSubset`).

### Dependencies and coupling
- Heavy dependence on internal libxml2 infrastructure:
  - Input/buffer layer (`xmlParserInputBufferPush`, `xmlBufUpdateInput`, `xmlBufResetInput`)
  - Dictionary/hash (`xmlDictLookupHashed`, hash combine/compute)
  - URI parser (`xmlParseURI`)
  - Namespace DB (`ctxt->nsdb`, `ctxt->nsTab`)
  - DTD/default attribute tables (`ctxt->attsDefault`, `ctxt->attsSpecial`)
- Compile-time feature gates alter code paths:
  - `LIBXML_PUSH_ENABLED`, `LIBXML_SAX1_ENABLED`, `LIBXML_VALID_ENABLED`, `LIBXML_HTML_ENABLED`, `LIBXML_LEGACY_ENABLED`.

### Integration role
This chunk is the operational core between raw input bytes and SAX/DOM-visible structure:

- Pull-style full document parse (`xmlParseDocument`) and push-style chunked parse (`xmlParseChunk`) converge on shared low-level parsing primitives.
- Namespace resolution and attribute canonicalization here determine what upper layers (tree builder, validators, SAX consumers) observe.
- External entity and in-node-context parsing reuse context, options, dictionary, and namespace state to maintain semantic consistency across parse modes.

### Risks and edge cases
- Complex pointer/int repurposing in `ctxt->atts` during start-tag parse is fragile; incorrect reconstruction can corrupt attribute values/URIs.
- Incremental parse boundary logic (`checkIndex`, `endCheckState`, lookup helpers) is subtle; chunk-split bugs can mis-handle terminators/comments/CDATA.
- Namespace error behavior is nuanced: duplicate detection may emit namespace redefinition errors before QName duplicate fallback.
- Encoding and UTF-8 validation paths differ by mode; partial multibyte sequences at chunk boundaries are sensitive.
- Many legacy/deprecated APIs remain exposed; behavior compatibility constraints may limit cleanup/refactor safety.

### Study notes
- Read this chunk as two layers:
  1. Grammar-level parsers (`xmlParseStartTag2`, `xmlParseContentInternal`, `xmlParseXMLDecl`)
  2. Front-end orchestration/state (`xmlParseDocument`, `xmlParseTryOrFinish`, `xmlRead*`)
- For debugging parser bugs, inspect:
  - `ctxt->instate`, `ctxt->checkIndex`, `ctxt->endCheckState`
  - `nameNr/nodeNr/nsNr` stack consistency
  - SAX callback order around empty elements, CDATA, and external subsets
- Attribute bugs often involve:
  - `alloc` flag semantics
  - default-attribute merge logic
  - namespace index to URI reconstruction passes.
