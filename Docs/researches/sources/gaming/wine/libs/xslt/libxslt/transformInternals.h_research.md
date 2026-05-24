# Research: sources/gaming/wine/libs/xslt/libxslt/transformInternals.h

Source group: `group-020295-4b094659ef3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/xslt/libxslt/transform.c`

**Purpose**
- Core libxslt execution engine for XSLT 1.0 transformation runtime: context lifecycle, template dispatch, instruction handlers, tree/namespace copying, variable scopes, output creation, and stylesheet application entrypoints.

**Important symbols / configuration**
- Global limits: `xsltMaxDepth`, `xsltMaxVars` (recursion/variable guardrails).
- Defaults/toggles: `xsltDoXIncludeDefault`, `xsltDefaultTrace`.
- Context stack helpers: `templPush/templPop`, `xsltLocalVariablePush/Pop`, `xsltTemplateParamsCleanup`.
- XPath precompiled eval helpers: `xsltPreCompEval`, `xsltPreCompEvalToBoolean`.
- Core execution: `xsltApplySequenceConstructor`, `xsltApplyXSLTTemplate`, `xsltProcessOneNode`, `xsltDefaultProcessOneNode`.
- Copying/canonicalization path: `xsltCopyTree`, `xsltShallowCopyElem`, `xsltShallowCopyAttr`, `xsltShallowCopyNsNode`, `xsltCopyText/String`.
- Public apply/run APIs: `xsltApplyStylesheet*`, `xsltRunStylesheet*`, `xsltRegisterAllElement`.
- Compile-time feature gates: `WITH_XSLT_DEBUG*`, `WITH_PROFILER`, `WITH_DEBUGGER`, `XSLT_REFACTORED`, `XSLT_FAST_IF`, `XSLT_GENERATE_HTML_DOCTYPE`.

**Dependencies**
- Heavy on libxml2 (`xmlDoc/xmlNode`, XPath eval/context, dicts, namespace APIs, HTML doc creation, URI/security/file I/O).
- Internal libxslt modules: templates, variables, keys, documents, namespaces, attributes, extensions, security, numbers, imports, preprocessors.

**Integration role**
- This is the central runtime coordinator: other modules provide compiled metadata (`psvi`/precomp structs), extension handlers, and helper services; this file binds them into the execution pipeline and exports user-facing transform APIs.

**Risks**
- High complexity and many mutable context fields (`ctxt->node/inst/insert/xpathCtxt/...`) create reentrancy and state-restoration risk.
- Namespace fixup/copy behavior has known TODOs and edge-case warnings (prefix changes, undeclarations, incomplete in-scope propagation cases).
- Extension callbacks can invalidate text-merge optimization state (`lasttext`), requiring defensive resets.
- Recursion/variable limits are global and tunable; misconfiguration can stop valid deep transforms or allow expensive workloads.
- Multiple output (`xsltDocumentElem`) includes file-write/security logic; path/URI handling and append mode semantics are sensitive.

**Study notes**
- Read in passes: (1) context lifecycle, (2) sequence constructor/template application, (3) instruction handlers, (4) top-level apply/run APIs.
- Track invariants on `ctxt` fields before/after each major routine.
- Compare `XSLT_REFACTORED` vs non-refactored branches to understand compatibility debt.

---

## `sources/gaming/wine/libs/xslt/libxslt/transform.h`

**Purpose**
- Public/semi-public interface for transform runtime: context management, stylesheet application APIs, core instruction callbacks, and variable stack helpers used by libexslt.

**Important symbols / configuration**
- Context APIs: `xsltNewTransformContext`, `xsltFreeTransformContext`.
- Execution APIs: `xsltApplyStylesheet*`, `xsltRunStylesheet*`, `xsltProfileStylesheet`.
- Node/template execution: `xsltProcessOneNode`, `xsltApplyOneTemplate`.
- Instruction entrypoints registered by runtime: `xsltApplyTemplates`, `xsltCallTemplate`, `xsltIf`, `xsltChoose`, etc.
- Debug hook export: `xslHandleDebugger`.
- Default XInclude controls: `xsltSetXIncludeDefault`, `xsltGetXIncludeDefault`.

**Dependencies**
- libxml2 parser/io types and libxslt internals (`xsltInternals.h`), plus export macros (`xsltexports.h`).

**Integration role**
- Contract layer between engine internals and external callers/modules (including libexslt and extension machinery).

**Risks**
- Header mixes public and “Private Interfaces”; consumers may depend on unstable internals.
- Several APIs expose raw internal structures/pointers, increasing misuse risk if lifecycle rules are not followed.

**Study notes**
- Map each declaration to implementation in `transform.c` and classify true public API vs internal callback.
- Pay attention to ownership expectations for params, contexts, and returned docs.

---

## `sources/gaming/wine/libs/xslt/libxslt/transformInternals.h`

**Purpose**
- Minimal internal header exposing `xsltCleanupSourceDoc(xmlDocPtr doc)`.

**Important symbols / configuration**
- Single internal cleanup routine for resetting source-node transform flags/PSVI markers.

**Dependencies**
- Relies on libxml2 `xmlDocPtr` and transform internals in `transform.c`.

**Integration role**
- Shared internal hook for post-transform source document sanitation when source nodes were marked during processing.

**Risks**
- Very narrow API but mutates source tree metadata globally; misuse timing could disrupt later processing that expects flags.

**Study notes**
- Review callers (mainly transform teardown paths) to confirm it is only invoked when `ctxt->sourceDocDirty` is set.

---

## `sources/gaming/wine/libs/xslt/libxslt/trio.h`

**Purpose**
- Public API header for Trio printf/scanf replacement library used for portable formatted I/O.

**Important symbols / configuration**
- Error model: `TRIO_E*`, `TRIO_ERROR_CODE`, `TRIO_ERROR_POSITION`, `trio_strerror`.
- Function families for stdio/fd/custom-stream/string/allocated output and input (`trio_printf`, `trio_snprintf`, `trio_asprintf`, `trio_scanf`, etc.).
- Locale controls: decimal point, thousand separator, grouping setters.
- Optional stdio symbol replacement via `TRIO_REPLACE_STDIO` macro remaps (`printf`→`trio_printf`, etc.).
- Entire header disabled by `WITHOUT_TRIO`.

**Dependencies**
- `triodef.h` portability macros/types, stdio/stdlib/varargs headers.

**Integration role**
- Compatibility layer for platforms lacking consistent C library formatting behavior; can be used transparently via macro replacement.

**Risks**
- Global macro replacement can create subtle ABI/behavior differences across translation units.
- Variadic wrappers and cross-compiler portability paths are historically fragile.
- If `WITHOUT_TRIO` differs across build units, symbol availability mismatches can occur.

**Study notes**
- Identify whether build enables `TRIO_REPLACE_STDIO`; this materially changes call sites without explicit code edits.
- Check link-time presence of Trio implementation when header is enabled.

---

## `sources/gaming/wine/libs/xslt/libxslt/triodef.h`

**Purpose**
- Portability/feature-detection macro layer underpinning Trio (compiler/platform detection, calling conventions, prototype/varargs compatibility).

**Important symbols / configuration**
- Compiler/platform tags: `TRIO_COMPILER_*`, `TRIO_PLATFORM_*`.
- Language capability tags: `TRIO_COMPILER_SUPPORTS_C89/C94/C99`, UNIX feature levels.
- API/type abstraction macros: `TRIO_CONST`, `TRIO_PROTO`, `TRIO_VA_START/END`, `trio_pointer_t`, `trio_long_double_t`.
- Inline abstraction: `TRIO_INLINE`.
- Ancient compiler fallback path (`TRIO_COMPILER_ANCIENT`) with K&R-style prototypes.

**Dependencies**
- Preprocessor-only; consumed by `trio.h` and Trio sources.

**Integration role**
- Determines how Trio APIs are declared/compiled per toolchain, directly affecting ABI and behavior.

**Risks**
- Complex conditional detection can misclassify modern/edge compilers.
- Macro-driven prototype changes may cause signature mismatches if compile flags differ.
- Legacy branches (K&R/ancient compiler support) are high-maintenance and low-test in modern environments.

**Study notes**
- Validate effective macro set in your target build (`gcc -dM` style inspection) before debugging Trio behavior.
- Treat this as configuration code: correctness depends more on build environment consistency than runtime logic.

