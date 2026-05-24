# Research: sources/gaming/wine/libs/xml2/include/libxml/xmlschemastypes.h

Source group: `group-020290-656674a6274a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlerror.h`
- Purpose: Central error model and reporting API for libxml2 (global, per-context, structured callbacks).
- Important symbols/config:
  - `xmlErrorLevel`, `xmlErrorDomain`, `xmlError` struct (domain/code/message/location/context).
  - Huge `xmlParserErrors` enum spanning parser, DTD, RNG, XPath, IO, schemas, etc.
  - Callback types: `xmlGenericErrorFunc`, `xmlStructuredErrorFunc`.
  - Thread-global indirection via `XML_GLOBALS_ERROR` + `XML_GLOBAL_MACRO` when `LIBXML_THREAD_ENABLED`.
- Dependencies: `xmlversion.h` macros (`XMLPUBFUN`, `XML_DEPRECATED`, thread-global declarations, format attributes).
- Integration role: All major modules report through this interface; also consumed by reader/schema/xpath APIs for structured diagnostics.
- Risks:
  - Error code handling must not assume compact/contiguous ranges.
  - `xmlError` has ABI-frozen fields (`int2` comment indicates naming debt).
  - Global handlers can cause cross-thread surprises if app setup is inconsistent.
- Study notes: Track per-context APIs (`xmlCtxtGetLastError`) vs process-global (`xmlGetLastError`) to avoid conflating errors across parser instances.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlexports.h`
- Purpose: Platform export/import annotations for symbols.
- Important symbols/config:
  - `XMLPUBLIC` resolves to `__declspec(dllexport/dllimport)` on Windows/Cygwin unless `LIBXML_STATIC`.
  - `XMLPUBFUN`, `XMLPUBVAR`, compatibility macros (`XMLCALL`, `XMLCDECL`, `LIBXML_DLL_IMPORT`).
- Dependencies: Compile-time defines (`_WIN32`, `IN_LIBXML`, `LIBXML_STATIC`).
- Integration role: Included by `xmlversion.h`; effectively controls visibility for all public headers.
- Risks: Misconfigured `IN_LIBXML`/`LIBXML_STATIC` causes link/export failures.
- Study notes: In this vendored tree, these macros are the ABI boundary for consumers and DLL builds.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlmemory.h`
- Purpose: Memory allocator abstraction and debug-memory tooling.
- Important symbols/config:
  - Function pointer types (`xmlMallocFunc`, `xmlReallocFunc`, etc.).
  - Global hooks (`xmlMalloc`, `xmlFree`, `xmlMemStrdup`) or thread-local indirection if `LIBXML_THREAD_ALLOC_ENABLED`.
  - Setup/get APIs: `xmlMemSetup`, `xmlGcMemSetup`, `xmlMemGet`.
  - Debug APIs: `xmlMemUsed`, `xmlMemBlocks`, `xmlMemoryDump`, location-aware allocators (`xmlMallocLoc`).
- Dependencies: `xmlversion.h` for attributes/deprecation/thread-global macros; `stdio.h` for debug dumps.
- Integration role: Underpins allocation behavior library-wide; enables custom allocators and leak diagnostics.
- Risks:
  - Replacing allocators mid-lifecycle can corrupt ownership assumptions.
  - Mixing libxml-allocated memory with foreign `free()` is unsafe.
  - Debug-location macros only active with `DEBUG_MEMORY_LOCATION`.
- Study notes: Verify allocator setup occurs before parser/document creation in embedding apps.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlreader.h`
- Purpose: Streaming pull-parser API (`xmlTextReader`) modeled after .NET/C# reader semantics.
- Important symbols/config:
  - Reader states/types enums (`xmlTextReaderMode`, `xmlReaderTypes`, parser properties).
  - Constructors for file/memory/fd/custom-IO plus reusable `xmlReaderNew*` variants.
  - Cursor methods (`Read`, move-to-attribute, node metadata getters, expand/preserve).
  - Validation hooks (RelaxNG/XSD) behind `LIBXML_SCHEMAS_ENABLED`.
  - Reader-specific error callbacks: basic and structured.
- Dependencies: `tree.h`, `xmlerror.h`, `xmlIO.h`, `parser.h`, optional `relaxng.h`/`xmlschemas.h`.
- Integration role: Primary low-memory parse path; bridges parser/IO/tree/validation modules.
- Risks:
  - API returns mixed ownership (const vs newly allocated `xmlChar*`); leaks likely if misread.
  - Compile-time feature flags can remove validation/pattern functionality.
  - Streaming + expansion/preservation can reintroduce tree memory costs.
- Study notes: Prefer `xmlReaderFor*` and explicit options over legacy parser-prop toggles.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlregexp.h`
- Purpose: Regular-expression engine API used by XML Schema/validation logic.
- Important symbols/config:
  - Compile/execute API (`xmlRegexpCompile`, `xmlRegexpExec`, determinism check).
  - Progressive execution context (`xmlRegExecCtxt`) with transition callback.
  - Optional formal-expression subsystem (`LIBXML_EXPR_ENABLED`, currently often disabled).
- Dependencies: `xmlstring.h` (`xmlChar`), `xmlversion.h`, optional dictionary/buffer types via expression APIs.
- Integration role: Backend for schema facets/pattern constraints and automata-based validation.
- Risks:
  - Progressive API has stateful semantics; incorrect push sequence yields opaque failures.
  - `LIBXML_EXPR_ENABLED` gates many advanced symbols; consumer code must feature-check.
- Study notes: Determinism API is useful for pre-validating schema pattern behavior/perf expectations.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlsave.h`
- Purpose: Serializer/save-context API for documents and subtrees.
- Important symbols/config:
  - `xmlSaveOption` bitflags (`XML_SAVE_FORMAT`, `XML_SAVE_NO_DECL`, `XML_SAVE_AS_HTML`, etc.).
  - Destination constructors: fd, filename, buffer, custom IO callbacks.
  - Operations: `xmlSaveDoc`, `xmlSaveTree`, `xmlSaveFlush`, `xmlSaveClose`.
  - Escape customization hooks and thread-default formatting controls.
- Dependencies: `tree.h`, `encoding.h`, `xmlIO.h`; enabled by `LIBXML_OUTPUT_ENABLED`.
- Integration role: Output side counterpart to parser/tree APIs; used for persistence and transformation results.
- Risks:
  - Conflicting save flags can produce surprising serialization mode changes.
  - Must close/flush context to avoid truncated output.
- Study notes: Use save-context API for repeated writes instead of one-shot legacy dump functions.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlschemas.h`
- Purpose: XML Schema (XSD) parse + validation context API.
- Important symbols/config:
  - Opaque types: `xmlSchemaPtr`, parser/valid ctxt pointers.
  - Parser setup and error plumbing (`xmlSchemaSetParserErrors`, structured variant).
  - Validation entry points for doc/element/stream/file; options via `xmlSchemaSetValidOptions`.
  - SAX plug/unplug integration for inline validation in SAX pipelines.
  - Notes obsolete `xmlSchemaValidError` enum.
- Dependencies: `tree.h`, `encoding.h`, `xmlerror.h`; gated by `LIBXML_SCHEMAS_ENABLED`.
- Integration role: Central XSD engine consumed by reader and standalone validation workflows.
- Risks:
  - Deprecated/obsolete error enum may mislead new integrations.
  - Stream validation requires correct SAX/user_data wiring; easy misconfiguration.
  - Option bitmask expansion requires corresponding validation checks (comment warns maintainers).
- Study notes: Prefer structured errors for reliable machine-readable diagnostics.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlschemastypes.h`
- Purpose: XML Schema datatype/facet validation and value manipulation API.
- Important symbols/config:
  - Whitespace policy enum (`PRESERVE/REPLACE/COLLAPSE`).
  - Type lookup/validation for predefined built-ins and facets.
  - Value constructors/accessors/comparators (`xmlSchemaValPtr` lifecycle).
  - Canonicalization and whitespace-normalized comparison helpers.
- Dependencies: `schemasInternals.h`, `xmlschemas.h`; gated by `LIBXML_SCHEMAS_ENABLED`.
- Integration role: Datatype engine backing higher-level XSD validation decisions.
- Risks:
  - Mixed normalized/non-normalized entry points can create subtle mismatch bugs.
  - Ownership of returned values/strings must be tracked carefully (`xmlSchemaFreeValue`).
- Study notes: Focus on facet/whitespace interaction APIs; that is where most schema edge cases surface.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlstring.h`
- Purpose: Core `xmlChar` string and UTF-8 utility layer used across libxml2.
- Important symbols/config:
  - `xmlChar` typedef (unsigned byte) and `BAD_CAST`.
  - Duplicate/substring/concat/compare/printf-style helpers.
  - UTF-8 validation, sizing, indexing, and substring helpers (`xmlUTF8*` family).
- Dependencies: `xmlversion.h` for public/export/format attributes.
- Integration role: Foundation API for all text handling in parser/tree/xpath/schemas.
- Risks:
  - `BAD_CAST` can hide encoding/type mistakes.
  - `int` lengths/indexes may constrain very large buffers.
  - Distinguish byte-length vs character-length helpers to avoid Unicode bugs.
- Study notes: Treat `xmlChar*` as UTF-8 bytes; choose UTF-8-aware helpers when indexing by character.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlunicode.h`
- Purpose: Generated Unicode block/category predicate API.
- Important symbols/config:
  - Large set of `xmlUCSIs*` functions by block and category.
  - Generic queries: `xmlUCSIsBlock(code, block)` and `xmlUCSIsCat(code, cat)`.
  - Header notes generation from Unicode 4.0.1 data (dated 2006).
- Dependencies: `xmlversion.h`; gated by `LIBXML_UNICODE_ENABLED`.
- Integration role: Supports name/token/category checks in XML and regex/schema paths.
- Risks:
  - Unicode database is old; newer script/category expectations may diverge.
  - Many tiny predicate calls can add overhead in hot validation loops.
- Study notes: Version age is key when debugging modern-Unicode interoperability issues.

## `sources/gaming/wine/libs/xml2/include/libxml/xmlversion.h`
- Purpose: Compile-time feature matrix, version constants, attributes, and global-variable declaration macros.
- Important symbols/config:
  - Version constants (`LIBXML_DOTTED_VERSION "2.12.10"`, `LIBXML_VERSION 21210`), `xmlCheckVersion`, `LIBXML_TEST_VERSION`.
  - Feature toggles (`LIBXML_*_ENABLED`) controlling API surface in other headers.
  - Compiler attributes (`LIBXML_ATTR_FORMAT`, `LIBXML_ATTR_ALLOC_SIZE`, `XML_DEPRECATED`).
  - Thread-global declaration helpers (`XML_DECLARE_GLOBAL`, `XML_GLOBAL_MACRO`).
- Dependencies: `xmlexports.h`.
- Integration role: Root config header included by almost every public header; drives conditional compilation and ABI exposure.
- Risks:
  - Consumer code that ignores feature macros will fail on differently configured builds.
  - Header/library version mismatch can cause ABI/runtime faults despite successful compile.
- Study notes: This file is the quickest way to infer which subsystems are available in this vendored build.

## `sources/gaming/wine/libs/xml2/include/libxml/xpath.h`
- Purpose: Public XPath engine API (contexts, objects, compilation, evaluation).
- Important symbols/config:
  - Core enums (`xmlXPathError`, `xmlXPathObjectType`), structs (`xmlNodeSet`, `xmlXPathObject`, `xmlXPathContext`, parser context).
  - Function/variable lookup callback types for extension.
  - APIs for casting, context management, compile/eval, and resource limits (`opLimit`, `depth` in context struct).
  - Shared NaN/Inf globals and nodeset convenience macros.
- Dependencies: `xmlerror.h`, `tree.h`, `hash.h`; gated by `LIBXML_XPATH_ENABLED` (some utility APIs also available with schemas enabled).
- Integration role: Query/expression runtime used directly and by XPointer/XSLT/schema-related components.
- Risks:
  - Public context struct is mutable and complex; external mutation can destabilize evaluator.
  - Object ownership and stack semantics are easy to misuse.
  - Resource-limit fields need explicit setup to mitigate pathological expressions.
- Study notes: Prefer compiled expressions (`xmlXPathCompile` + `xmlXPathCompiledEval`) for repeated queries.

## `sources/gaming/wine/libs/xml2/include/libxml/xpathInternals.h`
- Purpose: Internal/extension-facing XPath helpers for building higher-level modules (XPointer, XSLT).
- Important symbols/config:
  - Error/arity/type macros (`xmlXPathSetError`, `CHECK_ARITY`, `XP_ERROR`).
  - Stack helpers (`valuePush`, `valuePop`, `xmlXPathPop*`, `xmlXPathReturn*` macros).
  - Registration APIs for namespaces/functions/variables and lookup forwarding.
  - Axis traversal helpers and built-in XPath function entry points.
- Dependencies: `xpath.h`, `xmlversion.h`; gated by `LIBXML_XPATH_ENABLED`.
- Integration role: Glue layer for implementing custom XPath functions/axes and internal evaluator operations.
- Risks:
  - Macro-heavy API can hide control flow; side effects and early returns are easy to miss.
  - Marked “internal”; external consumers risk breakage across versions.
- Study notes: When extending XPath, align strict stack/arity discipline with these macros to avoid latent parser-state corruption.

## `sources/gaming/wine/libs/xml2/include/libxml/xpointer.h`
- Purpose: XPointer API layered on XPath.
- Important symbols/config:
  - Main APIs: `xmlXPtrNewContext`, `xmlXPtrEval`.
  - Location-set and range APIs exist but are wrapped in `LIBXML_XPTR_LOCS_ENABLED` and mostly deprecated.
- Dependencies: `tree.h`, `xpath.h`; gated by `LIBXML_XPTR_ENABLED`.
- Integration role: Enables pointer-style addressing of XML fragments; optional extensions for location sets/ranges.
- Risks:
  - Most advanced location APIs are deprecated and often compiled out (`LIBXML_XPTR_LOCS_ENABLED` is off in this config).
  - Consumers expecting full historic XPointer range API may face missing symbols.
- Study notes: In this build profile, practical surface is mainly context creation + evaluation.

