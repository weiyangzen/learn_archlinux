# Research: sources/gaming/wine/libs/xslt/libxslt/win32config.h

Source group: `group-020296-c642aaa2e099`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/xslt/libxslt/variables.c`

**Purpose**
- Implements libxslt variable/parameter lifecycle: declaration parsing, runtime evaluation, scope lookup, and teardown.
- Also owns Result Value Tree (RVT / XSLT 1.0 result tree fragment) allocation, ownership tagging, and garbage-collection behavior.

**Important symbols / configuration**
- RVT ownership flags (stored in `xmlDoc.compression`): `XSLT_RVT_LOCAL`, `XSLT_RVT_FUNC_RESULT`, `XSLT_RVT_GLOBAL`.
- Local markers/flags: `xsltComputingGlobalVarMarker`, `XSLT_VAR_GLOBAL`, `XSLT_VAR_IN_SELECT`, `XSLT_TCTXT_VARIABLE`.
- Stack element management: `xsltNewStackElem`, `xsltFreeStackElem`, `xsltAddStackElem`, `xsltStackLookup`.
- Evaluation paths:
  - Local vars/params: `xsltEvalVariable`.
  - Globals: `xsltEvalGlobalVariable`, `xsltEvalGlobalVariables`.
  - User params CLI/API: `xsltProcessUserParamInternal`, `xsltEvalOneUserParam`, `xsltQuoteOneUserParam`.
- XPath hook: `xsltXPathVariableLookup` (bridge from XPath engine into XSLT variable model).

**Dependencies**
- Heavy libxml2 use: XPath compile/eval (`xmlXPathCtxtCompile`, `xmlXPathCompiledEval`), dict internment (`xmlDictLookup`), hash tables, doc/node memory APIs.
- Ties into libxslt runtime/compiler modules: `transform.h`, `preproc.h`, `imports.h`, `keys.h`, `xsltInternals.h`.

**Integration role**
- Core runtime service used by template execution and XPath evaluation.
- Coordinates variable scoping with RVT GC so temporary trees survive exactly as long as needed across variable scopes and extension return paths.
- Global variable table (`ctxt->globalVars`) is populated and then lazily/completely evaluated depending on code path.

**Risks / caveats**
- `xmlDoc.compression` is repurposed as RVT ownership metadata; brittle if assumptions change.
- Multiple comments flag known semantic gaps (e.g., proximity/context size correctness during deferred var evaluation in nested loops).
- Recursive global variable detection is runtime marker-based (not compile-time), so failures occur late.
- Large amount of manual context save/restore for XPath state; easy to regress on edge paths.

**Study notes**
- Follow with `transform.c` and function-call/EXSLT paths to trace RVT ownership transitions (`LOCAL` ⇄ `FUNC_RESULT` ⇄ `GLOBAL`).
- Verify where `ctxt->varsBase/varsNr` are pushed/popped to fully understand lexical scope boundaries.

---

## `sources/gaming/wine/libs/xslt/libxslt/variables.h`

**Purpose**
- Public interface for variable/parameter evaluation, parsing, and lookup.
- Defines RVT ownership constants and registration macro for XPath variable callback wiring.

**Important symbols / configuration**
- `XSLT_REGISTER_VARIABLE_LOOKUP(ctxt)`:
  - Registers `xsltXPathVariableLookup` with XPath context.
  - Registers XSLT functions/elements into XPath context.
  - Stores transform context in `xpathCtxt->extra`.
- RVT flags: `XSLT_RVT_LOCAL`, `XSLT_RVT_FUNC_RESULT`, `XSLT_RVT_GLOBAL`.
- Exported entrypoints include:
  - Global/user param evaluation.
  - Global/local var parse hooks.
  - Lookup APIs (`xsltVariableLookup`, `xsltXPathVariableLookup`).

**Dependencies**
- Includes `xsltInternals.h` and `functions.h`; depends on libxml2 XPath types.

**Integration role**
- Contract boundary between engine core and users/other modules for variable handling.

**Risks / caveats**
- Macro bundles several side effects (variable lookup + function registration + context pointer), so call ordering matters.

**Study notes**
- Cross-check all call sites of `XSLT_REGISTER_VARIABLE_LOOKUP` during transform context initialization.

---

## `sources/gaming/wine/libs/xslt/libxslt/win32config.h`

**Purpose**
- Windows-specific build configuration shim for libxslt in this tree.

**Important symbols / configuration**
- `MODULE_EXTENSION ".dll"`.
- For MSVC `< 1900`, provides inline C99-compatible wrappers:
  - `c99_vsnprintf`, `c99_snprintf`.
  - Macro remap: `snprintf`/`vsnprintf` to wrappers.
- Defines `HAVE_SYS_STAT_H` and `HAVE_STAT`.

**Dependencies**
- `<stdarg.h>`, `<stdio.h>` on old MSVC path.
- Uses `_vsnprintf_s` and `_vscprintf` from MS CRT.

**Integration role**
- Normalizes formatting API behavior across toolchains; unblocks older Visual Studio builds.

**Risks / caveats**
- Variadic formatting compatibility layer can diverge subtly from true C99 semantics on truncation/return values.
- Guarded by compiler version, so behavior differs across Windows build environments.

**Study notes**
- If debugging Windows-only formatting bugs, check this shim first before app code.

---

## `sources/gaming/wine/libs/xslt/libxslt/xslt.c`

**Purpose**
- Main XSLT engine implementation for stylesheet compilation/parsing and core stylesheet object lifecycle.
- In this excerpt: initialization, stylesheet object alloc/free, preprocessing, namespace gathering, and major parse/compile flows (including `XSLT_REFACTORED` and legacy branches).

**Important symbols / configuration**
- Global version exports: `xsltEngineVersion`, `xsltLibxsltVersion`, `xsltLibxmlVersion`.
- Init lifecycle: `xsltInit`, `xsltUninit`.
- Stylesheet lifecycle: `xsltNewStylesheetInternal`, `xsltFreeStylesheet`, `xsltParseStylesheet*`.
- Parsing pipeline highlights:
  - Preprocess tree (`xsltParsePreprocessStylesheetTree` / legacy `xsltPreprocessStylesheet`).
  - Top-level and template parsing (`xsltParseXSLTStylesheetElem*`, `xsltParseTemplateContent`, `xsltParseXSLTTemplate`).
  - Simplified stylesheet handling (literal-result-root stylesheets).
  - Include/import and namespace alias processing.
- Compile-time feature split:
  - `#ifdef XSLT_REFACTORED` introduces compiler context (`xsltCompilerCtxt*`), node info stacks, in-scope namespace containers, and stricter content-model handling.
  - Legacy branch keeps older parser behavior.

**Dependencies**
- Broad dependency surface: libxml2 parser/tree/hash/XPath/URI, plus many libxslt modules (`pattern`, `variables`, `namespaces`, `attributes`, `imports`, `documents`, `extensions`, `security`, etc.).

**Integration role**
- Central orchestrator for turning XML stylesheet docs into executable stylesheet structures and templates.
- Provides bridge between static compile artifacts (`psvi`, precomps, template structures) and runtime transform engine.

**Risks / caveats**
- Very high complexity with dual code paths (`REFACTORED` vs legacy), increasing maintenance and behavior divergence risk.
- Many manual tree rewrites during preprocessing (node deletion/move, namespace rewrites); prone to subtle ownership/semantic bugs.
- Multiple TODO/URGENT comments indicate known technical debt (QName resolution APIs, namespace handling correctness/performance, forwards-compat behavior, content-model corner cases).
- Error handling is partly warning-based in compatibility modes; malformed stylesheets may degrade non-obviously.

**Study notes**
- Read with `imports.c`, `preproc.c`, `transform.c`, and `xsltInternals.h` to map compile-time structs (`psvi`, precomp items) to runtime execution.
- For bug tracing, first identify whether build enables `XSLT_REFACTORED`; behavior can differ materially.

---

## `sources/gaming/wine/libs/xslt/libxslt/xslt.h`

**Purpose**
- Public core header defining engine constants, parse options, version globals, and init/cleanup APIs.

**Important symbols / configuration**
- XSLT identity constants:
  - `XSLT_DEFAULT_VERSION`, `XSLT_DEFAULT_VENDOR`, `XSLT_DEFAULT_URL`, `XSLT_NAMESPACE`.
- Parse flags for stylesheet loading: `XSLT_PARSE_OPTIONS` (`NOENT`, `DTDLOAD`, `DTDATTR`, `NOCDATA`).
- Global limits/metadata exports: `xsltMaxDepth`, `xsltMaxVars`, version variables.
- API declarations: `xsltInit`, `xsltCleanupGlobals`.

**Dependencies**
- Minimal: libxml tree types and export macros.

**Integration role**
- Primary public contract for basic engine-wide constants and initialization semantics.

**Risks / caveats**
- Parse options include entity expansion/DTD processing; security posture depends on surrounding loader/security prefs.
- Global limit variables imply shared mutable process-wide behavior.

**Study notes**
- Pair with security loader paths in `xslt.c` (`xsltParseStylesheetFile`, security prefs checks) to understand safe default loading behavior.

