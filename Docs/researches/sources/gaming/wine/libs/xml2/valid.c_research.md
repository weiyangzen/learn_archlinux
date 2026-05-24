# Research: sources/gaming/wine/libs/xml2/valid.c

Source group: `group-020281-41774955f505`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/xml2/uri.c`

**Purpose**
- Core URI parsing/serialization/normalization implementation for libxml2 (RFC 3986 with legacy RFC 2396 behavior where needed).
- Provides both low-level component parsers and public APIs (`xmlParseURI`, `xmlSaveUri`, `xmlBuildURI`, `xmlPathToURI`, etc.).

**Important symbols/configuration**
- `MAX_URI_LENGTH` (1 MiB) is enforced on output growth (`xmlSaveUriRealloc`) as a safety cap.
- Parsing helpers/macros (`ISA_*`, `IS_*`, `NEXT`) drive grammar token checks and `%xx` skipping.
- `uri->cleanup` flags alter behavior:
- bit `1`: tolerate legacy “unwise” chars in query/fragment parsing.
- bit `2`: keep raw escaped data instead of unescaping components.
- Port sentinels: `PORT_EMPTY` (`0`), `PORT_EMPTY_SERVER` (`-1`).

**Dependencies**
- libxml memory/error/runtime APIs: `xmlMalloc/xmlFree/xmlRealloc`, `__xmlRaiseError`, `xmlStr*`.
- URI struct/API contract from `<libxml/uri.h>`.
- Standard C: `snprintf`, `strlen`, integer bounds (`INT_MAX`).

**Integration role**
- Upstream plumbing for XML parser/entity loading code that needs URI resolution and canonicalization.
- `xmlBuildURI` and `xmlBuildRelativeURI` are central for base URI resolution in document processing.
- `xmlCanonicPath`/`xmlPathToURI` bridge filesystem paths and URI forms (with Windows-specific behavior branches).

**Risks / edge cases**
- Mixed RFC3986 + legacy allowances may accept strings stricter consumers reject.
- Very long URIs fail at save time due to `MAX_URI_LENGTH`.
- Behavior differs if `query_raw` exists (raw query preserved on re-serialization).
- Subtle parsing logic is macro-heavy; e.g., `xmlParse3986DecOctet` has dense conditions that are easy to misread and regress.
- Windows path handling is conditional and has special-case exceptions (`\\?\`).

**Study notes**
- Best reading path: `xmlParse3986URIReference` → `xmlParse3986URI`/`xmlParse3986RelativeRef` → authority/path/query/fragment helpers.
- Then follow output path: `xmlSaveUri` + `xmlSaveUriRealloc`.
- For resolution semantics, focus on `xmlBuildURI` step comments (maps directly to RFC2396 section 5.2 algorithm).

---

## `sources/gaming/wine/libs/xml2/valid.c`

**Purpose**
- DTD declaration management + XML validity checking engine (elements, attributes, IDs/IDREFs, notations, content models).
- Implements both declaration-time checks and document-instance validation workflows.

**Important symbols/configuration**
- Feature gates:
- `LIBXML_VALID_ENABLED` enables most validation APIs.
- `LIBXML_REGEXP_ENABLED` switches content-model validation to regexp automata runtime.
- `LIBXML_OUTPUT_ENABLED` enables DTD dump/print helpers.
- `LIBXML_TREE_ENABLED` enables copy helpers for declaration tables.
- Core context/state:
- `xmlValidCtxt` carries callbacks, validity flag, stacks/tables.
- `xmlValidState` has two incompatible layouts depending on regexp mode.
- Key entry points: `xmlValidateDocument`, `xmlValidateDtd`, `xmlValidateElement`, `xmlValidateDocumentFinal`.
- Table APIs manage DTD metadata: `xmlAddElementDecl`, `xmlAddAttributeDecl`, `xmlAddNotationDecl`, plus getters/free/copy.

**Dependencies**
- libxml subsystems: hash tables, URI utilities, parser internals, list APIs, dictionaries, regexp/automata (optional).
- Error channel integration via `__xmlRaiseError` and context-specific routing.
- XML name-char classification and UTF-aware char walking (`xmlStringCurrentChar`).

**Integration role**
- Called by parser/validator flows to:
- register DTD declarations during parsing,
- validate nodes/attributes incrementally or post-parse,
- maintain runtime ID/IDREF cross-reference tables (`doc->ids`, `doc->refs`).
- Supports streaming-reader mode (`XML_PARSE_READER`) by storing minimal ID/REF metadata when full attr nodes won’t persist.

**Risks / edge cases**
- Behavior varies significantly by compile-time feature flags; debugging must confirm build options.
- Non-regexp fallback validator is complex state-machine code with recursion/depth constraints (`MAX_RECURSE`, bitfield-based occurrence tracking).
- Namespace+DTD matching is intentionally “non-strict” in places to improve compatibility.
- Several APIs are explicitly deprecated (`xmlAddRef`, `xmlIsRef`, `xmlRemoveRef`, `xmlGetRefs`) but still active in code paths.
- Large amount of manual allocation and ownership transfer; declaration insertion/redefinition paths are easy leak/double-free risk areas if modified.

**Study notes**
- Validate pipeline to learn first:
- `xmlValidateDocument` → `xmlValidateDtdFinal` → `xmlValidateRoot` → `xmlValidateElement` → `xmlValidateDocumentFinal`.
- For declaration lifecycle:
- `xmlAdd*Decl` + `xmlGetDtd*Desc` + `xmlFree*Table`.
- For content model logic, read one mode only first:
- regexp mode: `xmlValidBuildContentModel`, `xmlValidatePushElement/PopElement`;
- fallback mode: `xmlValidateElementType`, `xmlValidateElementContent`.

