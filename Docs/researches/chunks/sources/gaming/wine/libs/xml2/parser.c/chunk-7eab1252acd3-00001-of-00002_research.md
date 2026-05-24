## `sources/gaming/wine/libs/xml2/parser.c` (chunk `00001/00002`)

### Purpose
Core XML 1.0 parser implementation (libxml2-style) for tokenization + grammar parsing, with SAX-driven event emission, DTD handling, namespace processing, and entity expansion control.  
This chunk covers foundational machinery and most declaration/content parsers, ending mid-`xmlParseAttValueInternal`.

### Important symbols and configuration
- **Safety/limits**
  - `xmlParserMaxDepth` (default `256`, bypassable with `XML_PARSE_HUGE`)
  - Entity expansion controls: `XML_PARSER_ALLOWED_EXPANSION`, `XML_ENT_FIXED_COST`, `xmlParserEntityCheck()`
  - Saturating arithmetic helpers: `xmlSaturatedAdd`, `xmlSaturatedAddSizeT`
- **Feature gating**
  - `xmlHasFeature()` reflects compile-time `LIBXML_*` options (`THREAD`, `SAX1`, `CATALOG`, `ZLIB`, etc.)
- **SAX mode setup**
  - `xmlDetectSAX2()` decides SAX2 behavior and interns `"xml"`, `"xmlns"`, XML namespace URI in dict
- **Namespace runtime DB**
  - `xmlParserNsData` + hash buckets/extras
  - `xmlParserNsPush/Pop/Lookup/LookupUri/UpdateSax`
  - Handles duplicate namespace decl checks, `XML_PARSE_NSCLEAN`, default namespace index restoration
- **Parser stack/state helpers**
  - `inputPush/inputPop`, `nodePush/nodePop`, `nameNsPush/namePush/...`, `spacePush/spacePop`
  - Macro layer for scanner performance: `CUR`, `NXT`, `NEXT`, `SKIP`, `GROW`, `SHRINK`
- **Grammar parsing implemented here (subset of full file)**
  - Name/NCName/Nmtoken/QName parsers
  - Attribute/entity value parsers and normalization
  - Char data, comments, PI, DTD declarations (`ELEMENT`, `ATTLIST`, `ENTITY`, `NOTATION`)
  - External/internal subset handling and PE/general entity reference resolution

### Dependencies and integration role
- Heavily depends on libxml internals:
  - Public headers: `parser.h`, `tree.h`, `valid.h`, `entities.h`, `xmlIO.h`, `uri.h`, `SAX2.h`
  - Private headers: `private/parser.h`, `private/dict.h`, `private/entities.h`, etc.
- Integration points:
  - SAX callbacks drive DOM build/consumer behavior (`characters`, `startElement`, `entityDecl`, etc.)
  - Validation hooks via `vctxt` and DTD callbacks
  - I/O + encoding detection for external entities/subsets
  - Dict interning used pervasively for pointer-stable symbol comparison

### Risks / maintenance concerns
- **Very high complexity + macro-heavy scanner**: pointer/line/col correctness is fragile.
- **Security-sensitive paths**: external entity loading and recursive expansion require strict option handling; protections exist but are easy to regress.
- **State-machine coupling**: many branches depend on `ctxt->instate`, `inputNr`, `external`, `replaceEntities`.
- **Legacy/deprecated APIs still active**: large compatibility surface (`LIBXML_SAX1_ENABLED`, deprecated internal entry points).
- **Known semantic caveat**: explicit FIXME around namespace handling when expanding cached parsed entities in different namespace scopes.
- **Boundary-sensitive parsing**: many entity-boundary checks (`input->id`) and recursion depth checks; failures can cascade into hard-to-debug parser halts.

### Study notes
- Start with these anchor flows:
  1. `xmlParseMarkupDecl()` dispatch tree for DTD declarations
  2. `xmlParseReference()` entity expansion lifecycle (`PARSED`, `CHECKED`, `EXPANDING`)
  3. `xmlParserNsPush/Pop()` for in-scope namespace state
- Track these context fields while reading: `instate`, `depth`, `inputNr`, `sizeentities`, `sizeentcopy`, `options`.
- Compare fast-path ASCII parsers vs complex UTF-8 fallback paths (`xmlParseName`/`xmlParseNameComplex`, char data fast table).
- Chunk ends inside `xmlParseAttValueInternal`; full attribute fast-path logic and later parser stages are in chunk `00002/00002`.
