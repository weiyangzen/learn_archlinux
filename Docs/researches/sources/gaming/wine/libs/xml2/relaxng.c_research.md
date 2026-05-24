# Research: sources/gaming/wine/libs/xml2/relaxng.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/xml2/relaxng.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/xml2/relaxng.c/chunk-a27bc777d64f-00001-of-00002_research.md` |
| 2 | 262144-358103 | `Docs/researches/chunks/sources/gaming/wine/libs/xml2/relaxng.c/chunk-a27bc777d64f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a27bc777d64f-00001-of-00002`

### `sources/gaming/wine/libs/xml2/relaxng.c` (Chunk `a27bc777d64f` 00001/00002)

**Purpose**
- Implements core Relax NG schema support in libxml2: schema parsing, cleanup/simplification, rule checks, partial automata compilation, and early validation/runtime scaffolding.
- This chunk covers the pipeline from raw schema document loading through internal AST/grammar construction and preprocessing, plus the start of compiled-content validation.

**Important Symbols / Configuration**
- Compile gate: `#ifdef LIBXML_SCHEMAS_ENABLED`.
- Namespace matcher: `xmlRelaxNGNs`, `IS_RELAXNG(...)`.
- Core model types:
- `xmlRelaxNG`, `xmlRelaxNGGrammar`, `xmlRelaxNGDefine`, `xmlRelaxNGDocument`, `xmlRelaxNGInclude`.
- Enums/flags:
- `xmlRelaxNGType` (pattern node kinds), `xmlRelaxNGContentType`, combine enum, many bitflags (`IS_NULLABLE`, `IS_COMPILABLE`, `XML_RELAXNG_IN_*`, `FLAGS_*`).
- Contexts:
- Parse context `xmlRelaxNGParserCtxt`, validate context `xmlRelaxNGValidCtxt`, state containers `xmlRelaxNGValidState` / `xmlRelaxNGStates`.
- Error infrastructure:
- `xmlRngPErr*`, `xmlRngVErr*`, stacked validation errors (`xmlRelaxNGValidErrorPush/Pop/Dump`).
- Datatype library hooks:
- `xmlRelaxNGTypeLibrary` with `have/check/comp/facet/freef`.
- Built-ins registered by `xmlRelaxNGInitTypes()`:
- W3C XML Schema datatypes (`http://www.w3.org/2001/XMLSchema-datatypes`)
- Relax NG default (`string`, `token`).

**Dependencies**
- Heavy libxml2 internals: parser tree, hash, URI, regexp/automata, XML Schema types/values.
- Key modules: `xmlautomata`, `xmlregexp`, `xmlschemastypes`, plus private helpers (`private/error.h`, `private/regexp.h`, `private/string.h`).

**Integration Role**
- Entry path: `xmlRelaxNGNew*ParserCtxt` -> `xmlRelaxNGParse`.
- Preprocesses source schema (`xmlRelaxNGCleanupDoc/Tree`) including `include` and `externalRef` loading/normalization.
- Builds grammar/define graph (`xmlRelaxNGParse*` family), resolves refs/combines, checks cycles and spec constraints, simplifies patterns, computes interleave partitions, and attempts regex compilation (`xmlRelaxNGTryCompile`).
- Produces a compiled `xmlRelaxNGPtr` consumed later by validation; this chunk begins compiled validation (`xmlRelaxNGValidateCompiledContent`).

**Risks / Gotchas**
- Recursive processing with sentinel magic values in `define->depth` (`-20`, `-25`, etc.) is fragile and hard to reason about.
- Multiple TODO/unimplemented paths (`TODO` macro, incomplete dump handling for some types).
- Global mutable type registry (`xmlRelaxNGRegisteredTypes`, init flag) has global-state lifecycle concerns.
- Manual memory ownership is complex (document/include lists, pooled states, duplicated error args); leaks/double-free regressions are easy.
- External resource loading (`xmlReadFile` for includes/externalRef) can recurse and fail; recursion checks exist but behavior depends on URL normalization.
- Validation error reporting is capped/deduped (`MAX_ERROR`), so some errors may be suppressed.

**Study Notes**
- Read in this order for flow clarity:
1. `xmlRelaxNGParse` and `xmlRelaxNGCleanupDoc/Tree`
2. `xmlRelaxNGParseDocument` + `xmlRelaxNGParseGrammar*` + `xmlRelaxNGParsePattern`
3. `xmlRelaxNGCheck*` (`Combine`, `Reference`, `Cycles`, `Rules`, `Interleave`)
4. `xmlRelaxNGTryCompile` / `xmlRelaxNGCompile`
5. `xmlRelaxNGValidateCompiledContent` callback path
- Watch the dual data structures:
- Graph-like grammar/define links (`content`, `next`, `nextHash`, `parent`)
- Runtime validation state pools/stacks (`state`, `states`, `freeState`, `errTab`).

### Chunk 2: `chunk-a27bc777d64f-00002-of-00002`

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
