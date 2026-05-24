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
