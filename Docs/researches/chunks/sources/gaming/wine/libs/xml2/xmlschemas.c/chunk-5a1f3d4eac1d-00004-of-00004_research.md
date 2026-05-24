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
