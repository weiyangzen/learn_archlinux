## `sources/gaming/wine/libs/xml2/relaxng.c` (chunk `00002/00002`)

**Purpose**
- Implements the main Relax NG validation runtime for libxml2: progressive (push/pop) validation, full subtree fallback validation, interpreted pattern evaluation, and public validation-context APIs.
- Finalizes document-level validation and cleanup (`xmlRelaxNGValidateDoc`, `xmlRelaxNGCleanPSVI`).

**Important symbols and behavior**
- Progressive/streaming path:
  - `xmlRelaxNGValidatePushElement`, `xmlRelaxNGValidatePushCData`, `xmlRelaxNGValidatePopElement`, `xmlRelaxNGValidateFullElement`.
  - `xmlRelaxNGValidateProgressiveCallback` bridges regex content-model transitions to element-level validation; uses `ctxt->pstate` and `ctxt->pdef` to signal streamable vs fallback-required nodes.
  - `xmlRelaxNGElemPush` / `xmlRelaxNGElemPop` maintain a stack of regex exec contexts (`ctxt->elemTab`).
- Interpreted validation core:
  - `xmlRelaxNGValidateState` dispatches by define type (`ELEMENT`, `CHOICE`, `INTERLEAVE`, `LIST`, `DATATYPE`, `VALUE`, quantifiers, refs).
  - `xmlRelaxNGValidateDefinition` handles single vs multi-state execution (`ctxt->state` vs `ctxt->states`) and merges successful branches.
  - `xmlRelaxNGValidateInterleave` partitions children into group-specific chains, validates each partitioned rule, then restores sibling links.
- Value/datatype logic:
  - `xmlRelaxNGValidateValue`, `xmlRelaxNGValidateDatatype`, `xmlRelaxNGValidateValueList`, `xmlRelaxNGNextValue`, `xmlRelaxNGNormalize`.
  - Supports datatype-library hooks (`check`, `facet`, `comp`, `freef`) and list tokenization semantics.
- Attribute logic:
  - `xmlRelaxNGValidateAttribute`, `xmlRelaxNGValidateAttributeList`, `xmlRelaxNGAttributeMatch`.
  - Tracks unmatched attributes via `state->attrs[]` / `nbAttrLeft`; end-of-element checks in `xmlRelaxNGValidateElementEnd`.
- Error/state heuristics:
  - `xmlRelaxNGBestState`, `xmlRelaxNGLogBestError` choose a “best” failing branch to report.
  - Extensive use of `FLAGS_IGNORABLE` to suppress transient branch errors during nondeterministic tries.

**Configuration/macros affecting behavior**
- `FLAGS_IGNORABLE`, `FLAGS_MIXED_CONTENT` alter error emission and text-skipping behavior.
- `IS_MIXED`, `IS_TRIABLE`, `IS_DETERMINIST`, `IS_NEEDCHECK` enable optimizations for mixed/interleave/choice dispatch.
- `LIBXML_VALID_ENABLED` gates optional DTD-style final ID/IDREF validation via `xmlValidateDocumentFinal`.

**Dependencies**
- libxml2 tree types (`xmlNodePtr`, `xmlAttrPtr`, namespaces, text/cdata handling).
- libxml2 regex runtime (`xmlRegExecCtxt`, `xmlRegExecPushString*`, `xmlRegNewExecCtxt`).
- libxml2 hash utilities (`xmlHashLookup2`) for triage optimization.
- Relax NG internal structures (`xmlRelaxNGDefinePtr`, states containers, partition/interleave metadata).
- Optional XML validity layer (`xmlValidCtxt`) when compiled with validation support.

**Integration role**
- This chunk is the execution engine used after schema compilation: it consumes compiled grammar/defines and validates live XML nodes/documents.
- It connects low-level regex content models with high-level Relax NG constructs (attributes, interleave, choices, datatypes).
- Public entry points here are what callers use for full-doc validation and progressive validation workflows.

**Risks and fragility points**
- Multiple `TODO` branches remain in match/dispatch defaults; unexpected define/nameClass forms may degrade to generic failure.
- Interleave algorithm temporarily rewires `next` pointers; correctness depends on full restoration and is brittle under unexpected exits.
- Branch/state explosion risk in `CHOICE` and repetition paths due to state copying/merging.
- Error selection is heuristic (`best` state by leftover attrs/seq), so reported failure may not be the most semantically useful root cause.
- Uses `node->psvi` as a validation cache marker; requires explicit cleanup (`xmlRelaxNGCleanPSVI`) and can surprise external consumers if not cleaned.

**Study notes**
- Key mental model: validator alternates between single-state (`ctxt->state`) and NFA-style multi-state (`ctxt->states`) execution.
- Read order for understanding: `xmlRelaxNGValidateDefinition` -> `xmlRelaxNGValidateState` -> specific handlers (`INTERLEAVE`, `CHOICE`, `ELEMENT`, value/datatype).
- Progressive mode and full-tree mode share core attribute/value/state routines; progressive callbacks mainly decide when to switch to subtree validation.
