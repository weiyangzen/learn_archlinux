# Research: sources/gaming/wine/libs/xslt/libxslt/extensions.h

Source group: `group-020293-3f96c54da23e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/xslt/libxslt/attributes.c`
- **Purpose:** Implements XSLT attribute instructions and `xsl:attribute-set` lifecycle: parse, resolve imports/`use-attribute-sets`, apply at runtime.
- **Important symbols/config:** `xsltAttrSet`, `xsltAttrElem`, `xsltUseAttrSet`; state machine `ATTRSET_UNRESOLVED/RESOLVING/RESOLVED`; recursion cap `depth > 100`; debug gates `WITH_XSLT_DEBUG_ATTRIBUTES`.
- **Dependencies:** libxml hash/tree/QName helpers; libxslt preprocess/transform/import/namespace helpers (`xsltStylePreCompute`, `xsltNextImport`, `xsltGetSpecialNamespace`).
- **Integration role:** Bridges compile-time (`xsltParseStylesheetAttributeSet`, `xsltResolveStylesheetAttributeSet`) and runtime (`xsltAttribute`, `xsltApplyAttributeSet`), central for attribute construction and namespace fixup.
- **Risks:** Deep recursion/cycle complexity in attribute-set references; merge dedup uses pointer-comparable precomp names/URIs; behavior differences when adding attributes after children (hard error); several TODOs around error policy consistency.
- **Study notes:** Trace order of import merge + `use-attribute-sets` resolution to understand precedence; verify how precomputed `psvi` is guaranteed before runtime calls.

### `sources/gaming/wine/libs/xslt/libxslt/attributes.h`
- **Purpose:** Public interface for attribute-set parsing, resolution, application, and cleanup.
- **Important symbols/config:** `xsltParseStylesheetAttributeSet`, `xsltResolveStylesheetAttributeSet`, `xsltApplyAttributeSet`, `xsltFreeAttributeSetsHashes`.
- **Dependencies:** `xsltInternals.h` types (`xsltStylesheetPtr`, `xsltTransformContextPtr`).
- **Integration role:** Contract used by parser/preprocessor and transform engine.
- **Risks:** API implies caller must respect resolution order before runtime use.
- **Study notes:** Map call sites to confirm `resolve` runs once before transform starts.

### `sources/gaming/wine/libs/xslt/libxslt/attrvt.c`
- **Purpose:** Compiles/evaluates AVTs (Attribute Value Templates) into alternating literal/xpath segments.
- **Important symbols/config:** `xsltAttrVT` flexible array `segments[]`; growth chunk `MAX_AVT_SEG`; `strstart` parity model.
- **Dependencies:** XPath compiler/evaluator (`xsltXPathCompile`, `xsltEvalXPathStringNs`), namespace capture via `xmlGetNsList`.
- **Integration role:** Compile phase stores AVT in `attr->psvi`; runtime `xsltEvalAVT` materializes final strings for instructions using AVTs.
- **Risks:** Realloc pointer movement requires relinking (`style->attVTs` hack); unmatched `{`/`}` parsing edge cases; mixed string/XPath segment ownership is delicate.
- **Study notes:** Review all AVT consumers to ensure they expect compiled `psvi` shape and cleanup through `xsltFreeAVTList`.

### `sources/gaming/wine/libs/xslt/libxslt/documents.c`
- **Purpose:** Document loading/caching for stylesheet includes/imports and runtime `document()` access.
- **Important symbols/config:** global loader hook `xsltDocDefaultLoader`; loader setter `xsltSetLoaderFunc`; per-context/style doc lists.
- **Dependencies:** libxml parser context APIs, optional XInclude, security checks (`xsltCheckRead`), key cleanup (`xsltFreeDocumentKeys`), import-space stripping.
- **Integration role:** Shared document registry for transform and compile pipelines, ensuring URI de-dup and lifecycle management.
- **Risks:** Global loader mutation impacts process-wide behavior; URL-based cache equality can miss canonicalization nuances; ownership flags (`doc->main`) must be correct to avoid frees/leaks.
- **Study notes:** Track who sets `main` and when style/source docs are exempt from `xmlFreeDoc`.

### `sources/gaming/wine/libs/xslt/libxslt/documents.h`
- **Purpose:** API and types for document management and loader extensibility.
- **Important symbols/config:** `xsltLoadType` enum (`START/STYLESHEET/DOCUMENT`); `xsltDocLoaderFunc`; exported `xsltDocDefaultLoader`.
- **Dependencies:** stylesheet/transform internal structs.
- **Integration role:** Extension point for custom URI resolution/parsing and core doc cache functions.
- **Risks:** Custom loader must preserve expectations (modifiable doc, caller-owned lifecycle).
- **Study notes:** Verify ABI/API use by Wine/libxslt embedding code for custom loaders.

### `sources/gaming/wine/libs/xslt/libxslt/extensions.c`
- **Purpose:** Full extension subsystem: module registration, function/element/top-level lookup, context/style init/shutdown, optional dynamic plugin loading.
- **Important symbols/config:** global hashes (`xsltExtensionsHash`, `xsltFunctionsHash`, `xsltElementsHash`, `xsltTopLevelsHash`, `xsltModuleHash`), global mutex `xsltExtMutex`; dynamic loader path env `LIBXSLT_PLUGINS_PATH`; `WITH_MODULES`.
- **Dependencies:** libxml hash/mutex/xpath APIs; platform loaders (`dlopen`/`LoadLibrary`); import traversal.
- **Integration role:** Central broker connecting stylesheet-declared extension namespaces to runtime callbacks and module state.
- **Risks:** Global mutable registries + threading require strict init/cleanup ordering; dynamic module naming heuristic from URI can collide; partial init failures require careful shutdown to avoid stale state.
- **Study notes:** Audit lock coverage around every hash access and cross-check cleanup paths (`xsltCleanupGlobals`) for plugin unload safety.

### `sources/gaming/wine/libs/xslt/libxslt/extensions.h`
- **Purpose:** Public extension API (module lifecycle, function/element/top-level registration, context data retrieval).
- **Important symbols/config:** callbacks (`xsltExtInitFunction`, `xsltStyleExtInitFunction`, shutdown variants), lookup/registration entry points.
- **Dependencies:** XPath and XSLT core internal types.
- **Integration role:** Main contract for third-party/custom extension authors.
- **Risks:** Deprecated APIs (`xsltRegisterExtFunction/Element`) still exposed; users can mix old/new models.
- **Study notes:** Distinguish stylesheet-level vs transform-level ext data semantics when implementing modules.

### `sources/gaming/wine/libs/xslt/libxslt/extra.c`
- **Purpose:** Built-in non-standard extras: `node-set()` and extension elements like `debug`/multi-output aliases.
- **Important symbols/config:** namespace constants consumed from `extra.h`; `xsltRegisterAllExtras` wires functions/elements to extension framework.
- **Dependencies:** extensions API, transform internals, preproc handlers (`xsltDocumentComp`, `xsltDocumentElem`).
- **Integration role:** Compatibility layer for historical processor-specific namespaces (Saxon/XT/Xalan/libxslt).
- **Risks:** `xsltDebug` can dump internal state noisily; legacy extension behavior may differ across processors.
- **Study notes:** Confirm whether all registered namespaces are required for target compatibility profile.

### `sources/gaming/wine/libs/xslt/libxslt/extra.h`
- **Purpose:** Declares extra feature APIs and compatibility namespace URIs.
- **Important symbols/config:** `XSLT_LIBXSLT_NAMESPACE`, `XSLT_SAXON_NAMESPACE`, `XSLT_XT_NAMESPACE`, `XSLT_XALAN_NAMESPACE`.
- **Dependencies:** transform/xpath types.
- **Integration role:** Shared constants used during extension registration and stylesheet interoperability.
- **Risks:** Hardcoded legacy URIs; misuse could widen extension surface unexpectedly.
- **Study notes:** Map which namespaces are actually exercised by in-repo stylesheets.

### `sources/gaming/wine/libs/xslt/libxslt/functions.c`
- **Purpose:** Implements XSLT-defined runtime functions not in core XPath (`document`, `key`, `format-number`, etc.) and function lookup bridge.
- **Important symbols/config:** `xsltXPathFunctionLookup`; `DOCBOOK_XSL_HACK`; helpers for `document()` fragment/XPointer handling.
- **Dependencies:** documents/keys/extensions/imports modules; libxml XPath/XPointer/URI parsers; decimal format internals.
- **Integration role:** Core runtime execution surface for many XSLT expressions.
- **Risks:** `document()` URI/base resolution and fragment handling are complex; recursion/re-entrancy in `key()` context switching; ownership/memory of XPath objects must stay balanced.
- **Study notes:** Step through `xsltDocumentFunction` and `xsltKeyFunction` with debugger on nested calls to verify context restoration paths.

### `sources/gaming/wine/libs/xslt/libxslt/functions.h`
- **Purpose:** Declares XSLT function implementations and registration helper.
- **Important symbols/config:** macro `XSLT_REGISTER_FUNCTION_LOOKUP` wiring XPath func lookup callback.
- **Dependencies:** XPath internals + `xsltInternals`.
- **Integration role:** Used during transform context/XPath context setup.
- **Risks:** Macro assumes `ctxt->xpathCtxt` shape; fragile if context struct contracts change.
- **Study notes:** Locate initialization sequence to ensure lookup hook is set before expression evaluation.

### `sources/gaming/wine/libs/xslt/libxslt/imports.c`
- **Purpose:** Handles stylesheet `xsl:import`/`xsl:include`, import traversal order, space-stripping lookup, named-template lookup.
- **Important symbols/config:** cycle guard `XSLT_MAX_NESTING 40`; traversal primitive `xsltNextImport`.
- **Dependencies:** documents loader, security checks, parser/preproc entry points, pattern normalization.
- **Integration role:** Defines import precedence graph used by templates, attribute sets, keys, strip-space behavior.
- **Risks:** Depth-based cycle protection can reject very deep legitimate hierarchies; include processing mutates `style` temporarily (stateful and error-prone).
- **Study notes:** Understand `parent/imports/next` linked topology since many other modules iterate precedence through `xsltNextImport`.

### `sources/gaming/wine/libs/xslt/libxslt/imports.h`
- **Purpose:** Public imports/include API and precedence helper macros.
- **Important symbols/config:** `XSLT_GET_IMPORT_PTR`, `XSLT_GET_IMPORT_INT`.
- **Dependencies:** stylesheet/template internals.
- **Integration role:** Utility layer for reading cascading stylesheet properties.
- **Risks:** Macro semantics (default `NULL`/`-1`) rely on sentinel conventions in fields.
- **Study notes:** Verify field-specific sentinel usage before applying macros to new properties.

### `sources/gaming/wine/libs/xslt/libxslt/keys.c`
- **Purpose:** Implements compile-time key definitions (`xsl:key`) and runtime per-document key table computation/lookup.
- **Important symbols/config:** `xsltKeyDef`, `xsltKeyTable`; on-demand init via `xsltGetKey`; recursion guard `ctxt->keyInitLevel`.
- **Dependencies:** XPath compile/eval, import traversal, transform context/doc tracking.
- **Integration role:** Backend for `key()` function and key-based matching performance.
- **Risks:** Complex context save/restore during key computation; recursive key definitions can stop transform; key tables keyed by string values can grow large.
- **Study notes:** Pay attention to namespace context (`keyDef->nsList`) and how match/use expressions are compiled with no-variable policy when available.

### `sources/gaming/wine/libs/xslt/libxslt/keys.h`
- **Purpose:** Exposes key-definition and key-lookup APIs.
- **Important symbols/config:** `xsltAddKey`, `xsltGetKey`, `xsltFreeDocumentKeys`; legacy macro `NODE_IS_KEYED` (looks suspicious: `1 >> 15`).
- **Dependencies:** transform/doc types.
- **Integration role:** Used by parser (key declaration), runtime functions (`key()`), and doc cleanup paths.
- **Risks:** `NODE_IS_KEYED` appears ineffective as written (right-shift to zero); may be unused/legacy but worth confirming.
- **Study notes:** Check whether node-key flags now exclusively use newer source-node flag helpers.

### `sources/gaming/wine/libs/xslt/libxslt/libxslt.h`
- **Purpose:** Internal build header for libxslt compilation environment and platform portability macros.
- **Important symbols/config:** large-file macros, Windows config branch, `LIBXSLT_PUBLIC`, `ATTRIBUTE_UNUSED`, Win32 `mkdir` remap.
- **Dependencies:** `config.h`/`win32config.h`, libxml/libxslt config headers.
- **Integration role:** Included first by C modules to normalize platform/compiler settings.
- **Risks:** Must remain include-order sensitive; macro changes can affect ABI/visibility and file-offset behavior globally.
- **Study notes:** Any refactor should preserve “no includes above this block” constraint.

### `sources/gaming/wine/libs/xslt/libxslt/namespaces.c`
- **Purpose:** Namespace alias processing and runtime namespace fixup/copy utilities for generated result trees.
- **Important symbols/config:** `xsltNamespaceAlias`, `xsltGetSpecialNamespace`, `xsltGetNamespace`; `UNDEFINED_DEFAULT_NS` behavior in non-refactored path.
- **Dependencies:** libxml namespace search/creation; import traversal for old alias cascade.
- **Integration role:** Critical for correct QName/namespace emission in generated elements/attributes and alias semantics.
- **Risks:** Namespace collision handling is subtle (prefix shadowing, undeclaration cases, attribute prefix conflicts); behavior diverges across `XSLT_REFACTORED` branches.
- **Study notes:** Build targeted tests around default-namespace undeclaration and prefix reuse under nested literals/attributes.

### `sources/gaming/wine/libs/xslt/libxslt/namespaces.h`
- **Purpose:** Namespace handling API declarations and special alias sentinel.
- **Important symbols/config:** `UNDEFINED_DEFAULT_NS`; export of copy/fixup/alias functions.
- **Dependencies:** tree/xslt types.
- **Integration role:** Shared namespace toolkit used by transform/attribute/literal-result code paths.
- **Risks:** Sentinel pointer constant requires careful comparisons, never dereference.
- **Study notes:** Confirm all callers treat sentinel by identity checks only.

