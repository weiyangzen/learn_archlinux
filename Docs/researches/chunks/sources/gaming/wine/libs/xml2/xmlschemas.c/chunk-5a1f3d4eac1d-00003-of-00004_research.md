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
