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
