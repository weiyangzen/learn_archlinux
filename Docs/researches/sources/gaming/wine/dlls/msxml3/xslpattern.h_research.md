# Research: sources/gaming/wine/dlls/msxml3/xslpattern.h

Source group: `group-019203-6f32cabe8547`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msxml3/xpath.c`

**Purpose**
- Core XPath 1.0 engine for Wine `msxml3`: parses XPath text, compiles to an internal op tree, evaluates against Wine DOM nodes, and returns typed XPath objects.
- Also hosts XSLPattern support hooks by registering extra pseudo-functions when `xpath=false`.

**Important symbols/config**
- Global limits/constants: `XPATH_MAX_RECURSION_DEPTH`, `XPATH_MAX_FRAC`, formatting constants, `XPATH_UPPER_DOUBLE`/`XPATH_LOWER_DOUBLE`.
- Core runtime types: `xpath_context`, `xpath_parser_context`, `xpath_comp_expr`, `xpath_step_op`, `xpath_object`, `xpath_nodeset`.
- Opcodes (`enum xpath_op`): parse/eval IR (`XPATH_OP_COLLECT`, `XPATH_OP_FUNCTION`, `XPATH_OP_PREDICATE`, `XPATH_OP_SORT`, etc.).
- Axis/node-test enums: `enum xpath_axis`, `enum xpath_test`, `enum xpath_type`.
- Resource guards: `opLimit/opCount` plus recursion/depth checks in compile/eval paths.
- Public entrypoints in this file: `xpath_eval`, `xpath_create_context`, `xpath_free_context`, `xpath_parse_selection_namespaces`, `xpath_free_object`.

**Dependencies**
- Internal DOM/MSXML layer: `msxml6.h`, `msxml_private.h` (`domnode_*`, `node_get_text`, namespace/property lists, node types).
- Math/runtime: `math.h` (`pow`, `fmod`, `floor`, `ceil`, `log10`, `isnan`, `isinf`).
- Wine debug infra: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE/WARN/FIXME`.

**Integration role**
- Central evaluator used by DOM selection APIs in `msxml3`.
- Namespace prefixes resolved through `domdoc_properties->namespaces`.
- Function table is dynamically built per context; standard XPath functions always registered, XSLPattern helper functions conditionally registered.

**Risks / correctness concerns**
- Multiple suspicious branches likely defects:
  - `xpath_builtin_concat`: `if (ctxt) return;` short-circuits valid calls.
  - `xpath_builtin_id`: `obj = xpath_convert_string(...); if (obj) return;` appears inverted.
  - `xpath_builtin_number` (`nargs==0`): branch using `ctxt->context->node` appears reversed.
  - `xpath_builtin_string_length`: stack/type checks appear inconsistent (`count=0`, then number-cast, then string check).
- Variables and ID lookup are stubbed (`FIXME`): semantic gaps.
- Performance hotspots: many O(n²) node-set merges/comparisons and repeated conversions/hashing.
- `xpath_nodeset_add_unique()` does not enforce uniqueness itself; correctness depends on callers.
- Namespace-axis behavior is specialized and brittle around synthetic `xmlns:xml` handling.
- Depth accounting is non-uniform (`+10/-10` in compile path, `+1/-1` in eval paths), making recursion semantics harder to reason about.

**Study notes**
- Good file to understand architecture: parse → compile op DAG → eval stack machine.
- Predicate optimization paths (`[1]`, `[last()]`, positional detection) are key for behavior/perf.
- Node ordering (`xpath_cmp_nodes` + `xpath_nodeset_sort`) is central to XPath semantics and worth focused validation tests.

---

## `sources/gaming/wine/dlls/msxml3/xpath.h`

**Purpose**
- Public/internal header defining XPath runtime data structures and callable API surface for this module.

**Important symbols/config**
- Data containers: `xpath_nodeset`, `xpath_object`, `xpath_namespace`.
- Type system enum: `_XPATH_NODESET`, `_XPATH_BOOLEAN`, `_XPATH_NUMBER`, `_XPATH_STRING`.
- API declarations: context lifecycle, evaluation, namespace parsing, object free, translate helper.

**Dependencies**
- Includes `msxml_private.h` for DOM/property/list types.

**Integration role**
- Contract used by other `msxml3` source files to call evaluator and consume results.

**Risks**
- `xpath_object` has extra generic fields (`user/index/user2/index2`) with unclear ownership semantics; misuse risk is high without conventions.
- No explicit constness/ownership annotations in signatures, so caller discipline is required.

**Study notes**
- Read this first to map object model, then follow implementation in `xpath.c`.

---

## `sources/gaming/wine/dlls/msxml3/xslpattern.h`

**Purpose**
- Shared lexer/parser interface for converting XSLPattern syntax into XPath-compatible expressions.

**Important symbols/config**
- `parser_param` carries scanner handle, libxml context, input/output buffers, parse state/error.
- Lexer/parser entrypoints: `xslpattern_lex*`, `xslpattern_parse`, `xslpattern_set_extra`.
- Bison/Flex glue macros: `XSLPATTERN_STYPE`, `YY_EXTRA_TYPE`.

**Dependencies**
- Libxml2 headers (`tree.h`, `xmlstring.h`, `xpath.h`) plus Wine basic types.

**Integration role**
- Bridge layer used by generated lexer/parser sources and callers needing XSLPattern translation.

**Risks**
- Mutable parser state in `parser_param` means failure-path cleanup/ownership must stay consistent.

**Study notes**
- Minimal but critical ABI between `.l`, `.y`, and caller.

---

## `sources/gaming/wine/dlls/msxml3/xslpattern.l`

**Purpose**
- Flex lexer for XSLPattern language; tokenizes XPath-like syntax plus Microsoft/XSLPattern-specific operators (`$ieq$`, `$all$`, etc.).

**Important symbols/config**
- Lex rules for axes, literals, numbers, names, path punctuation.
- Operator families mapped to parser tokens (`TOK_Op*`).
- Custom `YY_INPUT` pulls from `parser_param` buffer.
- Public wrapper: `XSLPattern_to_XPath(xmlXPathContextPtr, xmlChar const*)`.

**Dependencies**
- Depends on generated parser token header `xslpattern.tab.h`.
- Uses Wine debug macros and libxml allocation/string APIs.

**Integration role**
- Front half of XSLPattern translation pipeline before grammar rewrite in parser.

**Risks**
- Unexpected characters only emit `FIXME`; tolerant behavior may mask malformed input.
- On parse error, wrapper returns original pattern (`xmlStrdup(xslpat_str)`), which may shift failure mode downstream.

**Study notes**
- Lexer explicitly supports nonstandard boolean/relational tokens; useful when tracing legacy MSXML query behavior.

---

## `sources/gaming/wine/dlls/msxml3/xslpattern.y`

**Purpose**
- Bison grammar translating XSLPattern AST directly into rewritten XPath expression strings.

**Important symbols/config**
- Grammar covers location paths, predicates, function calls, boolean/equality/relational ops.
- Rewrites unprefixed names to `*[name()='...']` and conditionally rewrites prefixed names depending on `xmlXPathNsLookup`.
- Custom operator rewrites map case-insensitive ops to helper functions (`OP_IEq`, `OP_IGt`, etc.).
- `$all$`/`$any$` transformed into negated/composed XPath forms.

**Dependencies**
- Libxml XPath internals (`xmlXPathNsLookup`) and xml string API (`xmlStrcat/xmlStrdup/xmlFree`).
- Relies on helper functions registered in `xpath.c` when XSLPattern mode is active.

**Integration role**
- Core compatibility adapter from legacy XSLPattern syntax to evaluator-consumable XPath text.

**Risks**
- `%expect 14` indicates known shift/reduce conflicts; grammar ambiguity is accepted and could be fragile under extension.
- Heavy incremental string concatenation can be expensive and error-prone on malformed paths.
- Semantic rewrites are compatibility-centric, not strict XPath; behavior differences may appear on edge cases.

**Study notes**
- Best read alongside `xpath_register_xslpattern_functions()` in `xpath.c` to connect rewrite outputs with runtime function implementations.

