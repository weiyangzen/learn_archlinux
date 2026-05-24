# Research: sources/gaming/wine/libs/xml2/xmlschemas.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/xml2/xmlschemas.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/xml2/xmlschemas.c/chunk-5a1f3d4eac1d-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/xml2/xmlschemas.c/chunk-5a1f3d4eac1d-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/libs/xml2/xmlschemas.c/chunk-5a1f3d4eac1d-00003-of-00004_research.md` |
| 4 | 786432-824561 | `Docs/researches/chunks/sources/gaming/wine/libs/xml2/xmlschemas.c/chunk-5a1f3d4eac1d-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5a1f3d4eac1d-00001-of-00004`

## `sources/gaming/wine/libs/xml2/xmlschemas.c` (chunk `00001/00004`, bytes `0-262144`)

### Purpose
Implements the core of XML Schema (XSD) handling in libxml2: schema parsing, component construction, constraint/error reporting, and part of runtime validation support (including identity constraints, wildcards, and type/value checks).

### Important symbols and configuration
- Compile-time gates/features:
  - `LIBXML_SCHEMAS_ENABLED` (main guard), optional `LIBXML_PATTERN_ENABLED`, `LIBXML_READER_ENABLED`.
  - Internal toggles like `ENABLE_REDEFINE`, `DUMP_CONTENT_MODEL`.
- Namespace constants:
  - `xmlSchemaNs`, `xmlSchemaInstanceNs`, `xmlNamespaceNs`.
- Core macro families:
  - `WXS_*` access/type-cast helpers and component predicates.
  - `WXS_ADD_LOCAL/GLOBAL/PENDING` for construction-time registration.
- Key internal structures introduced here:
  - Contexts: `xmlSchemaParserCtxt`, `xmlSchemaValidCtxt`, `xmlSchemaConstructionCtxt`.
  - Schema graph/buckets: `xmlSchemaBucket`, `xmlSchemaImport`, `xmlSchemaInclude`, `xmlSchemaSchemaRelation`.
  - Component bases: `xmlSchemaBasicItem`, `xmlSchemaAnnotItem`, `xmlSchemaTreeItem`.
  - Validation/IDC machinery: `xmlSchemaIDC*`, `xmlSchemaPSVIIDC*`, `xmlSchemaNodeInfo`, `xmlSchemaAttrInfo`.
- High-use helper/error functions:
  - Formatting: `xmlSchemaFormatQName`, `xmlSchemaFormatItemForReport`, `xmlSchemaFormatNodeForError`.
  - Error dispatch: `xmlSchemaPErr*`, `xmlSchemaErr*`, `xmlSchemaCustomErr*`.
  - Canonical value helpers: `xmlSchemaGetCanonValueWhtspExt*`, `xmlSchemaGetCanonValueHash`.

### Dependencies
- Relies heavily on libxml2 internals/APIs:
  - memory/dict/hash (`xmlmemory`, `dict`, `hash`)
  - parser/tree/ns (`parser`, `parserInternals`)
  - regex/automata/pattern (`xmlregexp`, `xmlautomata`, `pattern`)
  - schema types/value engine (`xmlschemastypes`, `schemasInternals`)
- Uses private helpers: `private/error.h`, `private/string.h`.

### Integration role
- Acts as the central “construction and validation glue” layer:
  - Parses XSD nodes into internal component objects.
  - Organizes multi-document schema sets via import/include/redefine buckets.
  - Tracks unresolved references via pending lists for later fixup.
  - Prepares structures later consumed by validation paths.

### Risks and sharp edges
- Many explicit `TODO`/`URGENT TODO` markers (notably IDC augmentation after xsi-driven schema acquisition).
- Redefinition handling is complex and partially deferred; correctness depends on later fixup phases.
- Some logic depends on interned-string pointer identity (safe only if dictionary invariants hold).
- Manual allocation/free and linked-list choreography is dense; high maintenance/leak/regression risk.
- Error recovery often continues after reporting; partially built components can propagate.
- This chunk ends mid-`xmlSchemaParseSimpleType`, so final handling of `final`/flags and completion flow is not visible here.

### Study notes
- Follow lifecycle by tracing `xmlSchemaAdd*` creators -> `WXS_ADD_*` registration -> fixup references -> `xmlSchemaComponentListFree`/`xmlSchemaFree`.
- For behavior analysis, focus first on:
  1. QName/reference validation (`xmlSchemaPValAttrNodeQName*`, `xmlSchemaCheckReference`)
  2. wildcard parsing (`xmlSchemaParseWildcardNs`, `xmlSchemaParseAny*`)
  3. IDC parse/compile flow (`xmlSchemaParseIDC*`, `xmlSchemaCheckCSelectorXPath`)

### Chunk 2: `chunk-5a1f3d4eac1d-00002-of-00004`

## CHUNK: `sources/gaming/wine/libs/xml2/xmlschemas.c` (bytes 262144–524288)

### Purpose
This chunk covers the core middle layer of libxml2 XML Schema handling in Wine: parsing schema documents (`<schema>`, `<import>`, `<include>`, `<redefine>`), building internal component graphs (types, model groups, wildcards), compiling complex-type content models into automata, and enforcing many XML Schema correctness constraints during fixup.

### Important symbols and configuration
- Parsing/graph construction:
  - `xmlSchemaParseSchemaElement`, `xmlSchemaParseSchemaTopLevel`
  - `xmlSchemaAddSchemaDoc`, `xmlSchemaParseImport`, `xmlSchemaParseIncludeOrRedefine`
  - `xmlSchemaBucket*` lookups and relation wiring (`xmlSchemaGetSchemaBucket*`, `xmlSchemaSchemaRelation*`)
- Type/model parsing:
  - `xmlSchemaParseComplexType`, `xmlSchemaParseSimpleContent`, `xmlSchemaParseComplexContent`
  - `xmlSchemaParseRestriction`, `xmlSchemaParseExtension`
  - `xmlSchemaParseModelGroup`, `xmlSchemaParseModelGroupDefRef`, `xmlSchemaParseModelGroupDefinition`
- Content model automata:
  - `xmlSchemaBuildAContentModel`, `xmlSchemaBuildContentModelForElement`, `xmlSchemaBuildContentModelForSubstGroup`, `xmlSchemaBuildContentModel`
- Wildcard algebra:
  - `xmlSchemaUnionWildcards`, `xmlSchemaIntersectWildcards`, `xmlSchemaCheckCOSNSSubset`, `xmlSchemaCheckCVCWildcardNamespace`
- Derivation/fixup checks:
  - `xmlSchemaResolveTypeReferences`, `xmlSchemaResolveElementReferences`, `xmlSchemaResolveUnionMemberTypes`
  - `xmlSchemaCheckSTPropsCorrect`, `xmlSchemaCheckCOSSTRestricts`, `xmlSchemaCheckCTPropsCorrect`
  - `xmlSchemaCheckCOSCTExtends`, `xmlSchemaCheckDerivationOKRestriction`, `xmlSchemaCheckCOSSTDerivedOK`
  - `xmlSchemaDeriveAndValidateFacets`, `xmlSchemaFixupSimpleTypeStageOne/Two`, `xmlSchemaFixupComplexType`
- Compile-time gates/TODO areas:
  - `#ifndef ENABLE_REDEFINE` disables real redefine path.
  - `#if 0` blocks unfinished/disabled APIs and some particle-restriction logic.
  - Wine-specific determinism check disabled in `xmlSchemaBuildContentModel` (`#if 0  /* disabled in Wine */`).

### Dependencies
- Heavy libxml2 internals:
  - DOM/tree (`xmlNodePtr`, `xmlDocPtr`, attrs, namespace APIs)
  - parser context and error systems (`xmlParserCtxt`, `xmlError`, schema error helpers)
  - dictionaries (`xmlDict*`) with pointer-identity assumptions for interned strings/QNames.
  - automata/regexp engine (`xmlAutomata*`, compiled content models).
- Internal schema utility macros/functions:
  - `WXS_*` macros, item/type casting helpers, pending-resolution queues, constraint error emitters.

### Integration role
- Sits between raw XML schema documents and final validator-ready schema objects.
- Performs:
  1. Document acquisition and normalization (including include/import/redefine graph management),
  2. Syntactic parsing into schema components,
  3. Semantic fixup/reference resolution/derivation checks,
  4. Content model compilation for runtime validation.
- This chunk is a critical bridge from schema text to executable validation behavior.

### Risks and fragility
- Many explicit TODO/URGENT TODO markers indicate incomplete spec coverage (notably particle restriction/extension details and redefine nuances).
- Pointer-comparison design for interned strings (`xmlDict`) is performance-sensitive but fragile if mixed dictionaries leak in.
- Chameleon include/redefine handling is correctness-aware but acknowledged as non-performant (reparse-per-namespace workaround).
- Error behavior differs by operation (e.g., import can warn/skip on unresolved locations, include/redefine usually error), which can surprise integrators.
- Duplicate error calls are visible in some paths (`simpleContent`/`complexContent` missing-child checks repeated), suggesting legacy or cleanup debt.
- Disabled determinism checking in Wine may allow nondeterministic models to pass parse/build stages.

### Study notes
- Track lifecycle in this order: `xmlSchemaAddSchemaDoc` → `xmlSchemaParseNewDoc*` → parse top-level declarations → fixup (`xmlSchemaTypeFixup*`) → automata build.
- For correctness debugging, focus first on:
  - bucket/relation state (`imported`, `parsed`, `targetNamespace`, chameleon behavior),
  - base-type and member-type resolution,
  - wildcard union/intersection and subset checks,
  - facet derivation (`xmlSchemaDeriveAndValidateFacets`) for subtle restriction failures.
- For Wine-specific behavior, pay attention to code under `#if 0` and `ENABLE_REDEFINE`; parser capability may differ from upstream expectations.

### Chunk 3: `chunk-5a1f3d4eac1d-00003-of-00004`

## `sources/gaming/wine/libs/xml2/xmlschemas.c` (chunk `00003/00004`)

### Purpose
This chunk covers the core **schema component fixup + constraint checking pipeline** and a large part of **runtime XML Schema validation** in libxml2/Wine’s copy, including:
- complex/simple type fixup,
- facet checking,
- reference resolution and circularity checks,
- attribute/element validation rules,
- wildcard/xsi handling,
- identity-constraint (IDC: `key`, `unique`, `keyref`) tracking and matching.

### Important symbols and configuration
- Type/content fixup:
  - `xmlSchemaTypeFixup`, `xmlSchemaFixupComplexType`, `xmlSchemaFixupSimpleTypeStageOne/Two`
  - Handles restriction/extension cases, mixed/empty/elements content transitions, and content model particle synthesis.
- Facets:
  - `xmlSchemaCheckFacet`, `xmlSchemaCheckFacetValues`, `xmlSchemaValidateFacets`
  - Supports numeric/string facets, regex compilation (`pattern`), enumeration checks, whitespace handling.
- Group/attribute-group checks:
  - `xmlSchemaCheckGroupDefCircular`, `xmlSchemaCheckAttrGroupCircular`
  - `xmlSchemaExpandAttributeGroupRefs`, `xmlSchemaAttributeGroupExpandRefs`, wildcard intersection.
- Global component pass:
  - `xmlSchemaAddComponents`, `xmlSchemaFixupComponents`
  - Central multi-pass constructor pipeline: resolve refs → circularity checks → type fixup → property constraints → content model build.
- Redefine support:
  - `xmlSchemaCheckSRCRedefineFirst/Second`
  - Tracks redefined components and applies restriction checks later.
- Runtime validation:
  - `xmlSchemaValidateElem`, `xmlSchemaValidateChildElem`, `xmlSchemaValidatorPopElem`
  - `xmlSchemaVAttributesComplex/Simple`, `xmlSchemaProcessXSIType`, `xmlSchemaValidateElemWildcard`.
- IDC subsystem:
  - Matcher/state machine: `xmlSchemaIDCRegisterMatchers`, `xmlSchemaIDCAddStateObject`, `xmlSchemaXPathEvaluate`, `xmlSchemaXPathProcessHistory`
  - Node/key storage and bubbling: `xmlSchemaIDCFillNodeTables`, `xmlSchemaBubbleIDCNodeTables`, `xmlSchemaCheckCVCIDCKeyRef`.

### Dependencies
- Heavy reliance on libxml2 internals:
  - regex: `xmlRegexpCompile`, `xmlRegExec*`
  - hash/list/dict/memory helpers: `xmlHash*`, `xmlSchemaItemList*`, `xmlDict*`, `xmlMalloc/xmlRealloc`
  - QName/ns utilities and XML node APIs.
- Uses many schema macros/flags (`WXS_*`, `XML_SCHEMAS_*`) to encode state and spec semantics.

### Integration role
- This is the **orchestrator layer** between parsed schema components and executable validators.
- `xmlSchemaFixupComponents()` is a key hub that turns parsed declarations into fully resolved, checked, and automaton-backed schema structures.
- Runtime entry paths (`xmlSchemaValidateElem` + SAX/Reader walkers) consume those structures for streaming/tree validation and PSVI-related behaviors.

### Risks and weak points
- Numerous `TODO`/`URGENT TODO` branches indicate incomplete spec coverage or deferred behavior (notably redefine/group restrictions and some IDC/attr edge paths).
- Complex ownership/lifetime rules (`owned` flags, pooled matchers, moved node-table pointers) create high memory-safety/regression risk.
- Error propagation mixes return codes and side effects (`pctxt->err`, `nberrors`, `goto` exits), making control flow fragile.
- Dynamic schema assembly via `xsi:schemaLocation` mutates validation-time schema state; correctness depends on careful context resets.

### Study notes
- Best reading order:
  1. `xmlSchemaFixupComponents` (full pass order),
  2. `xmlSchemaValidateElem` + `xmlSchemaValidatorPopElem` (runtime lifecycle),
  3. IDC pipeline (`RegisterMatchers` → `XPathEvaluate/ProcessHistory` → `FillNodeTables` → `KeyRef` check).
- Track flags transitions (`XML_SCHEMAS_TYPE_*`, `XML_SCHEMA_NODE_INFO_*`) while reading; behavior is largely flag-driven.
- This chunk starts/ends mid-file, so some helper definitions and cleanup tails are outside current view.

### Chunk 4: `chunk-5a1f3d4eac1d-00004-of-00004`

### `sources/gaming/wine/libs/xml2/xmlschemas.c` (chunk `00004/00004`)

**Purpose**
- Implements the tail end of XML Schema validation runtime for libxml2-in-Wine: context teardown, validation entrypoints (`Doc`, `OneElement`, `Stream`, `File`), and SAX plug/unplug bridging for streaming validation.
- Handles both tree-walk validation and SAX-driven validation flows, including dynamic schema assembly from `xsi:*` hints when no schema is prebound.

**Important symbols and configuration**
- Context lifecycle:
  - `xmlSchemaClearValidCtxt`, `xmlSchemaFreeValidCtxt`, `xmlSchemaPreRun`, `xmlSchemaPostRun`
- Validation API surface:
  - `xmlSchemaValidateDoc`, `xmlSchemaValidateOneElement`, `xmlSchemaValidateStream`, `xmlSchemaValidateFile`, `xmlSchemaIsValid`
- Error callback wiring:
  - `xmlSchemaSetValidErrors`, `xmlSchemaSetValidStructuredErrors`, `xmlSchemaGetValidErrors`
- Options:
  - `xmlSchemaSetValidOptions`, `xmlSchemaValidCtxtGetOptions`
- Core walkers:
  - `xmlSchemaVDocWalk` (manual node traversal with element/text handling), `xmlSchemaVStart` (dispatches tree/reader/SAX modes)
- Streaming bridge:
  - `xmlSchemaSAXPlug`, `xmlSchemaSAXUnplug`, `xmlSchemaValidateStreamInternal`
  - Split callback family (`*Split`) forwards user SAX callbacks and schema callbacks.
- Compile-time gates:
  - `LIBXML_READER_ENABLED`, `XML_SCHEMA_READER_ENABLED`, `ENABLE_IDC_NODE_TABLES_TEST`, `LIBXML_SCHEMAS_ENABLED`

**Dependencies**
- Strongly coupled to libxml2 parser/tree/SAX internals (`xmlParserCtxt`, `xmlSAXHandler`, `xmlDoc`, `xmlNode`, parser input streams, dict/hash APIs).
- Uses many validator internals defined elsewhere in the same module family:
  - `xmlSchemaValidatorPushElem/PopElem`, `xmlSchemaValidateElem`, `xmlSchemaVPushText`, `xmlSchemaSAXHandle*`, IDC cleanup/augmentation utilities.

**Integration role**
- Acts as the runtime orchestration layer between:
  - user-facing schema validation APIs,
  - low-level XML input modes (DOM tree, reader, SAX stream),
  - and schema/IDC state management.
- In Wine, this is vendored behavior compatibility: applications calling libxml2 schema APIs rely on these exact lifecycles and callback semantics.

**Risks and sharp edges**
- `xmlSchemaSetValidOptions` currently rejects any bit except possibly bit 0 (loop checks `1<<i` for all `i >= 1`), making option extension fragile and maintenance-sensitive.
- `xmlSchemaVDocWalk` uses manual traversal + `goto`; correctness depends on tightly synchronized `depth`, `inode`, and skip logic.
- Entity references in tree mode are treated as unsupported and trigger internal-error path; documents requiring entity expansion must be preprocessed.
- Split varargs callbacks (`warningSplit/errorSplit/fatalErrorSplit`) contain `TODO`, implying incomplete forwarding in this snapshot.
- `referenceSplit` calls `xmlSchemaSAXHandleReference(ctxt->user_data, ...)` instead of validator ctxt pointer pattern used elsewhere; worth auditing for context mismatch.
- Pre/post-run ownership is subtle in streaming path (`SAXPlug`/`SAXUnplug` also run pre/post helpers); easy place for double-init/cleanup regressions if modified.

**Study notes**
- If auditing behavior bugs, trace end-to-end call graph:
  - `xmlSchemaValidateStream` -> `xmlSchemaValidateStreamInternal` -> `xmlSchemaSAXPlug` -> `xmlSchemaVStart` -> parser/SAX events -> `xmlSchemaSAXUnplug`.
- For memory issues, focus on dict recreation, IDC caches, and attr/elem info arrays during `Clear` vs `Free`.
- For compatibility work, prioritize callback ordering and forwarding parity (user SAX vs schema handler) since this layer multiplexes both.
