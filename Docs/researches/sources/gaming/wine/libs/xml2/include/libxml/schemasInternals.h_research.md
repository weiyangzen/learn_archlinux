# Research: sources/gaming/wine/libs/xml2/include/libxml/schemasInternals.h

Source group: `group-020289-8bbf6557577f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/xml2/include/libxml/HTMLparser.h`
- **Purpose:** Public HTML 4.x non-validating parser API, designed to tolerate broken “real world” HTML while reusing XML parser infrastructure.
- **Important symbols/config:** `htmlParserCtxt` aliases XML parser types; `htmlElemDesc`/`htmlEntityDesc`; parser options `HTML_PARSE_*` (`RECOVER`, `NONET`, `NOIMPLIED`, `IGNORE_ENC`, etc.); many legacy APIs marked `XML_DEPRECATED`.
- **Dependencies:** `xmlversion.h`, `parser.h`; optional behavior gated by `LIBXML_HTML_ENABLED`, `LIBXML_PUSH_ENABLED`, `LIBXML_SAX1_ENABLED`, `LIBXML_THREAD_ENABLED`.
- **Integration role:** Bridge between HTML-specific parsing/repair semantics and core libxml parser/SAX/doc tree APIs (`htmlRead*`, `htmlCtxtRead*`, push parser).
- **Risks:** Deprecated SAX1/legacy entrypoints; permissive recovery can hide malformed input issues; network behavior depends on `HTML_PARSE_NONET` and external entity/I/O setup.
- **Study notes:** Focus on `htmlRead*` + `htmlCtxtUseOptions`; treat `htmlElemDesc` constraints as heuristic (header itself notes model limitations).

### `sources/gaming/wine/libs/xml2/include/libxml/HTMLtree.h`
- **Purpose:** HTML-specific tree utilities, especially serialization/output and meta-encoding handling.
- **Important symbols/config:** Node-type compatibility macros (`HTML_TEXT_NODE`, etc.); `htmlNewDoc*`, `htmlGetMetaEncoding`/`htmlSetMetaEncoding`; many dump/save functions under `LIBXML_OUTPUT_ENABLED`.
- **Dependencies:** `tree.h`, `HTMLparser.h`, stdio.
- **Integration role:** Output/serialization layer for documents parsed/constructed as HTML.
- **Risks:** Output code availability is compile-time dependent; encoding metadata must match actual serialized encoding.
- **Study notes:** Pair with `tree.h` generic node APIs; use HTML-specific dump/save when HTML serialization rules matter.

### `sources/gaming/wine/libs/xml2/include/libxml/SAX.h`
- **Purpose:** Deprecated SAX1 callback interface.
- **Important symbols/config:** SAX1-style callbacks (`startElement`, `endElement`, `characters`, etc.); default handler initializers under `LIBXML_SAX1_ENABLED`.
- **Dependencies:** `parser.h`; only active with `LIBXML_LEGACY_ENABLED`.
- **Integration role:** Backward compatibility shim for older SAX1 consumers.
- **Risks:** Legacy-only and deprecated; new code should avoid this surface.
- **Study notes:** Use `SAX2.h` + `parser.h` `xmlSAXHandler` for modern integrations.

### `sources/gaming/wine/libs/xml2/include/libxml/SAX2.h`
- **Purpose:** Modern SAX2 default interface callbacks used by parser/DOM builder.
- **Important symbols/config:** `xmlSAX2*` callback set; `xmlSAXVersion`, `xmlSAX2InitDefaultSAXHandler`; compatibility hooks for SAX1 and HTML defaults.
- **Dependencies:** `parser.h`, `xmlversion.h`.
- **Integration role:** Canonical event layer between parser state machine and tree-building or custom event consumers.
- **Risks:** Mixed SAX1/SAX2 configuration can be error-prone in old versions; legacy init functions remain for compatibility.
- **Study notes:** Understand with `parser.h` `xmlSAXHandler` fields (`initialized`, `startElementNs`, `serror`).

### `sources/gaming/wine/libs/xml2/include/libxml/catalog.h`
- **Purpose:** XML/SGML catalog APIs for entity/system/public/URI resolution.
- **Important symbols/config:** `xmlCatalogPtr`; global vs per-catalog operations (`xmlLoadCatalog`, `xmlCatalogResolve*`, `xmlACatalogResolve*`); policy enums `xmlCatalogPrefer`, `xmlCatalogAllow`.
- **Dependencies:** `xmlstring.h`, `tree.h`, stdio; enabled by `LIBXML_CATALOG_ENABLED`.
- **Integration role:** Resolution layer used by parser/entity loader to remap external identifiers/URIs.
- **Risks:** Global mutable catalog state/policies can affect unrelated parses; defaults (`ALLOW_*`) change resolution scope.
- **Study notes:** Distinguish global catalog APIs from per-document local catalog helpers (`xmlCatalogAddLocal`, `xmlCatalogLocalResolve*`).

### `sources/gaming/wine/libs/xml2/include/libxml/chvalid.h`
- **Purpose:** Unicode/XML character-class validation primitives.
- **Important symbols/config:** Range structs (`xmlChSRange`, `xmlChLRange`, `xmlChRangeGroup`); macros `xmlIs*Q` and `_ch` fast paths; exported range groups/tables.
- **Dependencies:** `xmlstring.h`; auto-generated header.
- **Integration role:** Foundation for parser lexical checks and name/token validation.
- **Risks:** Generated from older definitions (dated in header); behavior is spec-version-coupled.
- **Study notes:** `_ch` macros are byte-fast-path; `xmlCharInRange` handles non-ASCII lookup.

### `sources/gaming/wine/libs/xml2/include/libxml/debugXML.h`
- **Purpose:** Tree/debug dump APIs and interactive XML shell helpers.
- **Important symbols/config:** `xmlDebugDump*`, `xmlDebugCheckDocument`; shell context `xmlShellCtxt` and commands (`xmlShellList`, `xmlShellCat`, etc.).
- **Dependencies:** `tree.h`, `xpath.h`; gated by `LIBXML_DEBUG_ENABLED`, shell parts also by `LIBXML_XPATH_ENABLED`.
- **Integration role:** Diagnostics and developer tooling, not core parse path.
- **Risks:** Debug/shell surfaces are not for untrusted interactive exposure; compile-time optional.
- **Study notes:** Useful for introspection during parser/tree research; map shell commands to tree/XPath operations.

### `sources/gaming/wine/libs/xml2/include/libxml/dict.h`
- **Purpose:** String interning dictionary to reduce allocations and enable pointer-sharing.
- **Important symbols/config:** `xmlDictCreate`, `xmlDictLookup`, `xmlDictQLookup`, `xmlDictOwns`, `xmlDictSetLimit`, reference counting via `xmlDictReference`.
- **Dependencies:** `xmlstring.h`.
- **Integration role:** Widely used by parser/tree/hash to optimize memory and comparisons.
- **Risks:** Lifetime coupling (interned pointers valid while dict lives); limits can affect large documents.
- **Study notes:** Track `doc->dict` and parser `dict/docdict/dictNames` behavior in `parser.h`.

### `sources/gaming/wine/libs/xml2/include/libxml/encoding.h`
- **Purpose:** Character encoding detection, conversion handlers, alias management.
- **Important symbols/config:** `xmlCharEncoding` enum, `xmlCharEncodingHandler` with optional `iconv`/ICU state; `xmlDetectCharEncoding`, `xmlCharEncInFunc/OutFunc`.
- **Dependencies:** `xmlversion.h`; optional `iconv.h`; optional ICU fields.
- **Integration role:** Conversion layer under parser input and serializer output buffering.
- **Risks:** Legacy custom handlers may be non-stateful; encoding mismatches cause parse/output failures; alias table is global mutable state.
- **Study notes:** Follow flow with `xmlIO.h` buffers and parser input handling.

### `sources/gaming/wine/libs/xml2/include/libxml/entities.h`
- **Purpose:** Entity declaration/storage/lookup/encoding APIs.
- **Important symbols/config:** `xmlEntityType`; `_xmlEntity` struct (content, external IDs, `expandedSize`); doc/DTD entity table APIs (`xmlAddDocEntity`, `xmlGetDtdEntity`, etc.).
- **Dependencies:** `tree.h` internals.
- **Integration role:** Supports DTD/entity substitution, parser callbacks, and entity serialization.
- **Risks:** External/general entities are security-sensitive if combined with network/entity expansion permissive settings.
- **Study notes:** Cross-reference parser options (`XML_PARSE_NOENT`, `DTDLOAD`, `NONET`) and parser `depth/maxAmpl` controls.

### `sources/gaming/wine/libs/xml2/include/libxml/globals.h`
- **Purpose:** Deprecated access to libxml global state wrappers.
- **Important symbols/config:** `xmlGlobalState`, `xmlInitializeGlobalState`, `xmlGetGlobalState` (deprecated).
- **Dependencies:** Includes parser/error/I/O/save/thread headers for compatibility.
- **Integration role:** Backward-compatibility umbrella since globals moved/modernized.
- **Risks:** Using deprecated global state APIs complicates thread-safety and upgrade path.
- **Study notes:** Prefer explicit per-context APIs rather than global state access.

### `sources/gaming/wine/libs/xml2/include/libxml/hash.h`
- **Purpose:** Generic chained hash table utilities (1/2/3-key variants).
- **Important symbols/config:** `xmlHashAdd/Update/Lookup/Remove` families, QName lookups (`xmlHashQLookup*`), scanners/copy/deallocator callbacks.
- **Dependencies:** `dict.h`, `xmlstring.h`.
- **Integration role:** Core container reused across DTDs, schemas, catalogs, and parser internals.
- **Risks:** Callback ownership/deallocation correctness is caller responsibility.
- **Study notes:** `xmlHashCreateDict` is key for dictionary-backed key storage/perf.

### `sources/gaming/wine/libs/xml2/include/libxml/list.h`
- **Purpose:** Generic list abstraction with sorting/walking/search helpers.
- **Important symbols/config:** `xmlListCreate/Delete`; insert/append/remove/pop/push; `xmlListDataCompare`, `xmlListWalker`.
- **Dependencies:** Minimal (`xmlversion.h`).
- **Integration role:** Utility container used by validation and other modules.
- **Risks:** Ordering semantics depend entirely on provided compare callback.
- **Study notes:** Used in `valid.h` legacy IDREF APIs (`xmlGetRefs` returns `xmlListPtr`).

### `sources/gaming/wine/libs/xml2/include/libxml/nanoftp.h`
- **Purpose:** Minimal FTP client API (explicitly deprecated).
- **Important symbols/config:** session/context APIs (`xmlNanoFTPOpen`, `Connect`, `Get`, `List`, etc.); callbacks for list/data.
- **Dependencies:** `LIBXML_FTP_ENABLED`; socket portability macros (`SOCKET`, `INVALID_SOCKET`).
- **Integration role:** Legacy network fetch backend for external resources.
- **Risks:** Deprecated transport surface; FTP is insecure/legacy; avoid for new code.
- **Study notes:** Prefer modern I/O callback registration in `xmlIO.h` or disable FTP feature.

### `sources/gaming/wine/libs/xml2/include/libxml/nanohttp.h`
- **Purpose:** Minimal HTTP client API used for resource fetching.
- **Important symbols/config:** `xmlNanoHTTPMethod*`, open/read/close, metadata getters (`ReturnCode`, `MimeType`, `Encoding`, redirect/auth headers).
- **Dependencies:** `LIBXML_HTTP_ENABLED`.
- **Integration role:** Backend for HTTP URI input (and optional output save path).
- **Risks:** “Minimal” client; must pair with parser/network policy (`NONET`) in security-sensitive contexts.
- **Study notes:** For parser integration, primary abstraction is usually `xmlIO.h` callbacks, not direct nanohttp usage.

### `sources/gaming/wine/libs/xml2/include/libxml/parser.h`
- **Purpose:** Core parser API/types, SAX definitions, parser context, high-level read APIs, options, and feature flags.
- **Important symbols/config:** central structs `xmlParserCtxt`, `xmlParserInput`, `xmlSAXHandler`; parser options `XML_PARSE_*`; entity loader hooks; push/I/O parse APIs; global parser defaults (many deprecated).
- **Dependencies:** Broad core graph (`tree`, `dict`, `hash`, `valid`, `entities`, `xmlerror`, `encoding`, `xmlIO`, `SAX2`, `threads`).
- **Integration role:** Main entrypoint for XML parsing and configuration, feeding tree, SAX, validation, I/O, and entity subsystems.
- **Risks:** Option combinations materially change security/perf (`NOENT`, `DTDLOAD`, `NONET`, `HUGE`, `NODICT`, `COMPACT`); many legacy APIs retained for compatibility.
- **Study notes:** Prioritize `xmlRead*`/`xmlCtxtRead*` and `xmlCtxtUseOptions`; treat legacy SAX1/recover APIs as migration targets.

### `sources/gaming/wine/libs/xml2/include/libxml/parserInternals.h`
- **Purpose:** Internal parser routines/macros/limits exposed for low-level consumers.
- **Important symbols/config:** safety limits (`XML_MAX_TEXT_LENGTH`, `XML_MAX_NAME_LENGTH`, `xmlParserMaxDepth`, etc.); token macros (`IS_CHAR`, `IS_BLANK`, ...); many low-level parse helpers (mostly deprecated).
- **Dependencies:** `parser.h`, `HTMLparser.h`, `chvalid.h`, `SAX2.h`.
- **Integration role:** Internal glue for parser implementation and specialized low-level tooling.
- **Risks:** Not stable app-facing API; many deprecated entrypoints; bypassing high-level APIs increases fragility.
- **Study notes:** Key for understanding parser guards and lexical macros; avoid new dependencies on deprecated productions.

### `sources/gaming/wine/libs/xml2/include/libxml/pattern.h`
- **Purpose:** Compiled pattern matching (XPath-derived) plus streamable matching interfaces.
- **Important symbols/config:** `xmlPatterncompile`, `xmlPatternMatch`; flags `XML_PATTERN_XPATH/XSSEL/XSFIELD`; streaming context `xmlStreamCtxt` push/pop APIs.
- **Dependencies:** `tree.h`, `dict.h`; enabled by `LIBXML_PATTERN_ENABLED`.
- **Integration role:** Selector engine used by schema/stream-processing workflows.
- **Risks:** Different flag modes imply different expression subsets; streamability constraints apply.
- **Study notes:** Inspect `xmlPatternStreamable`, `MaxDepth`, `FromRoot` when designing streaming validators/selectors.

### `sources/gaming/wine/libs/xml2/include/libxml/relaxng.h`
- **Purpose:** Relax NG schema parse/compile/validate APIs.
- **Important symbols/config:** parser/valid contexts, error callback types, `xmlRelaxNGValidateDoc`, push validation APIs, validation error enum `xmlRelaxNGValidErr`.
- **Dependencies:** `xmlerror.h`, `tree.h`, `xmlstring.h`; gated by `LIBXML_SCHEMAS_ENABLED`.
- **Integration role:** Alternative schema-validation subsystem parallel to DTD/XSD flows.
- **Risks:** Cleanup/init lifecycle and callback wiring must be correct; progressive validation requires strict call ordering.
- **Study notes:** Separate parser context errors from validation context errors; use structured errors where possible.

### `sources/gaming/wine/libs/xml2/include/libxml/schemasInternals.h`
- **Purpose:** Internal XML Schema component model definitions and flags (explicitly unstable/WIP).
- **Important symbols/config:** large enums for value/type/content kinds; core structs (`xmlSchemaType`, `xmlSchemaElement`, `xmlSchemaFacet`, `xmlSchemaWildcard`, `xmlSchema`); many `XML_SCHEMAS_*` bit flags.
- **Dependencies:** `xmlregexp.h`, `hash.h`, `dict.h`, `tree.h`; gated by `LIBXML_SCHEMAS_ENABLED`.
- **Integration role:** Internal representation used by XSD parser/validator engines.
- **Risks:** Header explicitly warns API/ABI instability; many fields marked deprecated/obsolete/not used.
- **Study notes:** Treat as internal research surface, not stable extension API; map flags to spec concepts during debugging.

### `sources/gaming/wine/libs/xml2/include/libxml/threads.h`
- **Purpose:** Threading primitives and library-level locking/TLS checks.
- **Important symbols/config:** `xmlMutex`/`xmlRMutex` create/lock/free; `xmlLockLibrary`/`xmlUnlockLibrary`; several deprecated thread-global helpers.
- **Dependencies:** `xmlversion.h`.
- **Integration role:** Concurrency support for global libxml resources and per-thread global state access.
- **Risks:** Deprecated thread APIs should be avoided; incorrect lock usage can deadlock.
- **Study notes:** Prefer scoped internal locking patterns; watch interactions with global catalogs/encoding aliases/callback registries.

### `sources/gaming/wine/libs/xml2/include/libxml/tree.h`
- **Purpose:** Core DOM-like tree model and manipulation/serialization APIs for XML/HTML documents.
- **Important symbols/config:** primary structs (`xmlNode`, `xmlDoc`, `xmlAttr`, `xmlNs`, `xmlDtd`, etc.); creation/edit/navigation/content APIs; buffer APIs (`xmlBuffer`, `xmlBuf`); output APIs gated by `LIBXML_OUTPUT_ENABLED`.
- **Dependencies:** wide foundational header; circular compatibility with `parser.h`.
- **Integration role:** Central data model consumed by parser, validators, serializers, XPath/XInclude, schema layers.
- **Risks:** Ownership/lifetime complexity (nodes, namespaces, dictionaries); some APIs compile-conditionally available; legacy buffer APIs are limited/deprecated directionally.
- **Study notes:** Understand common-node-layout invariants and doc-dict usage; pair structural edits with namespace reconciliation when moving nodes across docs.

### `sources/gaming/wine/libs/xml2/include/libxml/uri.h`
- **Purpose:** URI parsing/building/escaping utilities (RFC2396-oriented).
- **Important symbols/config:** `xmlURI` struct with deprecated `query` vs preferred `query_raw`; parse/build/save/escape/unescape/canonicalize helpers.
- **Dependencies:** `xmlstring.h`, stdio.
- **Integration role:** URI normalization/resolution support used by I/O, entity loading, and document base handling.
- **Risks:** `query` field caveat (incorrectly unescaped) is explicitly documented.
- **Study notes:** Prefer `query_raw` semantics; compare with `xmlNodeGetBase`/`xmlBuildURI` call flows.

### `sources/gaming/wine/libs/xml2/include/libxml/valid.h`
- **Purpose:** DTD declaration tables and document/element/attribute validity checking APIs.
- **Important symbols/config:** `xmlValidCtxt` and callbacks; declaration add/get/copy/free APIs; `xmlValidate*` suite; optional regexp-based push validation.
- **Dependencies:** `tree.h`, `list.h`, `xmlautomata.h`, `xmlregexp.h`, `xmlerror.h`.
- **Integration role:** DTD validation engine and ID/IDREF bookkeeping integrated with parser/tree.
- **Risks:** Many legacy/deprecated IDREF APIs remain; validation behavior depends on compile flags and parser options.
- **Study notes:** Distinguish declaration-table management from runtime validation calls; inspect `xmlValidCtxt` state stack for incremental validation flows.

### `sources/gaming/wine/libs/xml2/include/libxml/xinclude.h`
- **Purpose:** XInclude processing API for documents/subtrees and explicit contexts.
- **Important symbols/config:** XInclude namespace/tag/attr macros; `xmlXIncludeProcess*` convenience APIs; context APIs (`xmlXIncludeNewContext`, `SetFlags`, `ProcessNode`).
- **Dependencies:** `tree.h`; gated by `LIBXML_XINCLUDE_ENABLED`.
- **Integration role:** Post-parse inclusion expansion step, optionally controlled via parser flags or explicit calls.
- **Risks:** Inclusion can trigger external resource loading unless constrained by parser/I/O policies.
- **Study notes:** Compare explicit XInclude calls vs `XML_PARSE_XINCLUDE` parser option behavior.

### `sources/gaming/wine/libs/xml2/include/libxml/xmlIO.h`
- **Purpose:** Pluggable input/output transport and buffered I/O layer for parser/serializer.
- **Important symbols/config:** callback typedefs (`xmlInput*`, `xmlOutput*`); buffer structs (`xmlParserInputBuffer`, `xmlOutputBuffer`); registry APIs for custom protocol handlers; built-in file/http/ftp helpers; no-network loader helper.
- **Dependencies:** `encoding.h`, `tree.h`, stdio; output side gated by `LIBXML_OUTPUT_ENABLED`.
- **Integration role:** Core transport abstraction under `xmlRead*`/entity loading and document saving.
- **Risks:** Global callback registries are mutable process-wide; protocol availability is compile-time; network control must be explicit.
- **Study notes:** Key choke point for sandboxing inputs (`xmlNoNetExternalEntityLoader`, custom callbacks).

### `sources/gaming/wine/libs/xml2/include/libxml/xmlautomata.h`
- **Purpose:** API to construct finite automata and compile them into regex automata.
- **Important symbols/config:** `xmlAutomata*` builders (`NewState`, transitions, counters, epsilon), `xmlAutomataCompile`, `xmlAutomataIsDeterminist`.
- **Dependencies:** `xmlstring.h`; gated by both `LIBXML_REGEXP_ENABLED` and `LIBXML_AUTOMATA_ENABLED`.
- **Integration role:** Low-level engine used by validation subsystems (notably content model handling).
- **Risks:** Only present when both features enabled; correctness depends on transition/counter construction discipline.
- **Study notes:** Useful when tracing DTD/XSD content model compilation paths and determinism checks.

