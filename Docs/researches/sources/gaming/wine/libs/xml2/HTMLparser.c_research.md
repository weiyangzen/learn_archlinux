# Research: sources/gaming/wine/libs/xml2/HTMLparser.c

Source group: `group-020275-f8ee11975040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/xml2/AUTHORS`
- **Purpose**: Credits primary libxml2 contributors and port maintainers for this vendored XML2 code in Wine.
- **Important symbols/configuration**: None (metadata only).
- **Dependencies**: None.
- **Integration role**: Provenance/audit trail for ownership and historical maintenance.
- **Risks**: Attribution can become stale vs upstream; no functional impact.
- **Study notes**: Includes explicit Windows port attribution (Igor Zlatkovic), relevant for Wine portability history.

## `sources/gaming/wine/libs/xml2/COPYING`
- **Purpose**: License terms for most files in this subtree (MIT-like permissive grant + warranty disclaimer).
- **Important symbols/configuration**: Notes exceptions (`hash.c`, `list.c`, `trio` files) with similar but different notices.
- **Dependencies**: Legal dependency on preserving copyright/permission text.
- **Integration role**: Governs redistribution/compliance for Wine’s bundled libxml2.
- **Risks**: Compliance risk if exception files’ notices are not tracked separately.
- **Study notes**: Copyright range shown as `1998-2012` indicates this snapshot is not recent upstream.

## `sources/gaming/wine/libs/xml2/HTMLparser.c`
- **Purpose**: Core non-validating HTML 4 parser implementation (DOM/SAX-oriented), including tokenization, tag balancing, entity handling, encoding heuristics, and push/pull parsing entrypoints.
- **Important symbols/configuration**:
  - Compile guards: `LIBXML_HTML_ENABLED`, optional `LIBXML_PUSH_ENABLED`.
  - Parser knobs: `htmlOmittedDefaultValue`, options (`HTML_PARSE_NOIMPLIED`, `HTML_PARSE_NODEFDTD`, `HTML_PARSE_IGNORE_ENC`, `XML_PARSE_HUGE`, etc.).
  - Large static grammar tables: `html40ElementTable`, `htmlStartClose`, `htmlEndPriority`, `htmlScriptAttributes`, `html40EntitiesTable`.
  - Key APIs: `htmlParseDocument`, `htmlParseChunk`, `htmlRead*`, `htmlCtxtRead*`, `htmlTagLookup`, `htmlEntityLookup`, `htmlHandleOmittedElem`.
- **Dependencies**:
  - Public libxml headers (`parser`, `tree`, `entities`, `encoding`, `xmlIO`, `uri`, SAX types).
  - Internal/private helpers (`private/parser.h`, `private/error.h`, `private/io.h`, etc.).
  - Runtime callbacks via SAX handler (`startElement`, `endElement`, `characters`, `cdataBlock`, etc.).
- **Integration role**:
  - Central HTML parser backend consumed by higher-level read APIs and by HTML tree/output modules.
  - Drives parser context lifecycle (`htmlNewParserCtxt`, reset/free paths), encoding switching, and auto-generated implied tags (`html/head/body/p` behaviors).
- **Risks**:
  - Very large legacy C file with heavy macro/state-machine logic; high maintenance complexity.
  - Heuristic encoding detection (`meta http-equiv`) can mis-detect malformed documents.
  - Extensive permissive recovery/autoclose behavior may diverge from modern HTML5 parsing expectations.
  - Entity lookup is linear scan (explicit TODO), potential perf hotspot on heavy entity workloads.
- **Study notes**:
  - Two parsing styles coexist: older recursive (`htmlParseElement`) and newer non-recursive/internal state-machine paths.
  - Push mode (`htmlParseChunk` + `htmlParseTryOrFinish`) is critical for streaming/incremental consumers.
  - Whitespace handling (`areBlanks`, `keepBlanks`, DTD checks) materially affects output DOM text nodes.

## `sources/gaming/wine/libs/xml2/HTMLtree.c`
- **Purpose**: HTML tree utilities for metadata handling and serialization (node/doc dump, file/memory output, attribute formatting).
- **Important symbols/configuration**:
  - Meta charset helpers: `htmlGetMetaEncoding`, `htmlSetMetaEncoding`.
  - Boolean attribute minimization list: `htmlBooleanAttrs`, checked by `htmlIsBooleanAttr`.
  - Output APIs: `htmlNodeDump*`, `htmlDocDump*`, `htmlSaveFile*`, `htmlDocContentDump*`.
  - Compile guard for serializers: `LIBXML_OUTPUT_ENABLED`.
- **Dependencies**:
  - Parser/tree/entity/error/io internals plus URI escaping for URL-like attribute values.
  - Uses `htmlTagLookup` metadata to decide empty tags and formatting behavior.
- **Integration role**:
  - Bridges parsed DOM to emitted HTML text, including DOCTYPE emission and encoding handler selection.
  - Normalizes output conventions (minimized boolean attrs, script/style text handling, escaping rules).
- **Risks**:
  - Encoding source relies on meta tag inspection; can mismatch actual in-memory text encoding.
  - Formatting/newline heuristics are tag-table-driven and somewhat legacy, may not match modern formatter expectations.
  - Serialization behavior for URL attrs intentionally avoids escaping some printable ASCII for compatibility; could surprise strict consumers.
- **Study notes**:
  - `htmlSetMetaEncoding` updates/removes `<meta http-equiv="Content-Type"...>` rather than changing document byte encoding itself.
  - Serializer handles malformed/corrupted tree defensively in some paths (fallback recursion).

## `sources/gaming/wine/libs/xml2/Makefile.in`
- **Purpose**: Build manifest for static libxml2 archive in this Wine subtree.
- **Important symbols/configuration**:
  - `STATICLIB = libxml2.a`
  - `EXTRAINCL = $(XML2_PE_CFLAGS)`
  - `EXTRADEFS = -DHAVE_VA_COPY`
  - `SOURCES` includes HTML, SAX, parser, schema, XPath, IO, threading, etc.
- **Dependencies**:
  - Build depends on full listed C units; HTML functionality specifically ties `HTMLparser.c` and `HTMLtree.c`.
- **Integration role**:
  - Declares compilation unit composition for Wine’s bundled libxml2.
- **Risks**:
  - Manual source list can drift from upstream or from feature flags, causing missing symbols or dead code inclusion.
- **Study notes**:
  - Static-library-centric; useful for understanding why legacy SAX/HTML code remains compiled in.

## `sources/gaming/wine/libs/xml2/SAX.c`
- **Purpose**: Legacy SAX1 compatibility shim initializing default XML/HTML SAX handlers with SAX2 callbacks.
- **Important symbols/configuration**:
  - Compile guards: `LIBXML_LEGACY_ENABLED`, `LIBXML_SAX1_ENABLED`, optional `LIBXML_HTML_ENABLED`.
  - Initializers: `initxmlDefaultSAXHandler`, `inithtmlDefaultSAXHandler`.
  - Sets handler function pointers to SAX2 implementations (`xmlSAX2StartElement`, `xmlSAX2Characters`, etc.).
- **Dependencies**:
  - SAX2 core (`SAX2.h`) and parser/tree/validation/error subsystems.
- **Integration role**:
  - Backward compatibility layer for consumers still expecting SAX1 handler structs.
- **Risks**:
  - Deprecated surface area; easy place for behavior mismatch between legacy API expectations and SAX2-backed behavior.
  - Conditional compilation may hide regressions unless legacy-enabled builds are tested.
- **Study notes**:
  - HTML initializer intentionally nulls several XML-only callbacks (e.g., entity/DTD-related) and keeps HTML-appropriate defaults.

