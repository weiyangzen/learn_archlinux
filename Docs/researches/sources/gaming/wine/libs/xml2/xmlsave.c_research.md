# Research: sources/gaming/wine/libs/xml2/xmlsave.c

Source group: `group-020285-9b559c5f60d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/xml2/xmlsave.c`

**Purpose**
- Core libxml2 serializer implementation for writing XML/HTML/XHTML trees to outputs (fd, filename, buffer, custom IO, FILE*, memory).
- Handles declaration/DTD emission, node traversal, escaping, indentation, encoding conversion, and compatibility front-ends.

**Important symbols and configuration**
- `struct _xmlSaveCtxt`: central save state (`buf`, `encoding`, `handler`, `options`, `level`, `format`, indent cache, escape callbacks).
- Escaping/encoding helpers:
- `xmlEscapeEntities`, `xmlSerializeHexCharRef`, `xmlBufAttrSerializeTxtContent`.
- `xmlSaveSwitchEncoding` / `xmlSaveClearEncoding` manage runtime encoder/conv buffers.
- Traversal engines:
- `xmlNodeDumpOutputInternal` (XML), `htmlNodeDumpOutputInternal` (HTML), `xhtmlNodeDumpOutput` (XHTML).
- Compile-time feature gates:
- `LIBXML_OUTPUT_ENABLED` (entire file), `LIBXML_HTML_ENABLED` (HTML/XHTML paths), `LIBXML_ZLIB_ENABLED` (compression path).
- Behavior globals used:
- `xmlTreeIndentString`, `xmlIndentTreeOutput`, `xmlSaveNoEmptyTags`.

**Dependencies**
- Public libxml APIs: tree, parser internals, output buffers, encoding handlers, HTML serializer helpers.
- Private internals: `private/buf.h`, `private/enc.h`, `private/error.h`, `private/save.h`.
- DTD/decl dumping delegates to `xmlDump*` routines via temporary `xmlBuffer`.

**Integration role**
- This is the serialization backend behind both modern context-based APIs (`xmlSaveTo*`, `xmlSaveDoc`, `xmlSaveTree`) and legacy convenience APIs (`xmlSaveFile*`, `xmlDocDump*`, `xmlNodeDump*`).
- It bridges DOM/tree structures to byte streams while selecting XML vs HTML vs XHTML behavior from document type and `XML_SAVE_*` options.

**Risks / quirks**
- `xmlSaveDoc` and `xmlSaveTree` are documented as incomplete and currently return `0` byte count on success.
- Serializer mutates transient document state (`doc->encoding`, HTML meta encoding) and restores later; fragile if reused concurrently.
- XHTML attr handling can modify tree content (`xhtmlAttrListDumpOutput` may create/fix boolean attribute text nodes).
- UTF-8 decoding/escaping is manual in multiple places; invalid sequences raise errors but continue emitting refs in some paths.
- Numerous format-sensitive branches (`XML_SAVE_FORMAT`, `XML_SAVE_WSNONSIG`, `XML_SAVE_NO_EMPTY`, `XML_SAVE_NO_DECL`) can alter exact output shape significantly.

**Study notes**
- Start from call chain: `xmlSaveTo*` → `xmlSaveDoc`/`xmlSaveTree` → `xmlDocContentDumpOutput` / `xmlNodeDumpOutputInternal`.
- For formatting behavior, trace `ctxt->format` transitions and `unformattedNode` logic (mixed-content suppression of pretty-print).
- For encoding bugs, inspect when `ctxt->escape` is nulled vs when output buffer encoder is active.
- For compatibility work, distinguish newer `xmlBuf*` APIs from deprecated `xmlBuffer` wrappers.

