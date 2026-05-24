# Research: sources/gaming/wine/libs/xslt/libxslt/numbersInternals.h

Source group: `group-020294-6a62b7d6cb37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/xslt/libxslt/numbers.c`
- **Purpose**: Runtime implementation of `xsl:number` and `format-number()` behavior (XSLT 1.0, with some XSLT 2.0-inspired fallback choices).
- **Important symbols/config**
  - Formatting tokens: `xsltFormatToken`, `xsltFormat`, `MAX_TOKENS`, `default_token`.
  - Core formatters: `xsltNumberFormatDecimal`, `xsltNumberFormatAlpha`, `xsltNumberFormatRoman`.
  - Tokenization/insertion: `xsltNumberFormatTokenize`, `xsltNumberFormatInsertNumbers`.
  - Counting engines for `level=single|multiple|any`: `xsltNumberFormatGetMultipleLevel`, `xsltNumberFormatGetAnyLevel`, `xsltNumberFormatGetValue`.
  - Public entrypoints: `xsltNumberFormat`, `xsltFormatNumberConversion`.
  - Pattern cache interaction: `xsltCompMatchClearCache` called for `count/from` patterns.
- **Dependencies**
  - libxml2 buffers/XPath/UTF-8 utilities.
  - libxslt pattern engine (`xsltTestCompMatchList`, `xsltCompMatchClearCache`) and AVT evaluation (`xsltEvalAttrValueTemplate`).
- **Integration role**
  - Consumes precompiled `xsltNumberData` from preprocessing; emits final text into result tree (`xsltCopyTextString`).
  - Bridges stylesheet-time configuration (format, grouping, count/from patterns) with runtime node traversal.
- **Risks**
  - Uses floating-point (`double`) for integer-like numbering/rounding; edge precision issues possible at high magnitudes.
  - Decimal formatter uses fixed internal buffer (`temp_string[500]`); overflow is guarded and reported but still a hard limit.
  - Unicode digit-zero support is limited to XML 1.0 digit ranges.
  - Error recovery is permissive (e.g., negative values coerced to `0` for `xsl:number`).
- **Study notes**
  - Read with `preproc.c:xsltNumberComp` to see how `xsltNumberData` is populated.
  - Compare `xsl:number` path vs `format-number()` path; they are separate pipelines in this file.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/numbersInternals.h`
- **Purpose**: Internal structs shared by number preprocessing/runtime.
- **Important symbols/config**
  - `xsltNumberData`: holds `level/count/from/value/format`, grouping settings, and compiled pattern pointers (`countPat`, `fromPat`).
  - `xsltFormatNumberInfo`: parsed `format-number()` pattern details (digit counts, grouping, multiplier, flags).
- **Dependencies**
  - Depends on opaque `_xsltCompMatch` from pattern subsystem.
- **Integration role**
  - Contract between `preproc.c` (compile-time extraction) and `numbers.c` (runtime formatting).
- **Risks**
  - Grouping settings (`groupingCharacterLen`, `digitsPerGroup`) are trusted downstream; malformed values can degrade output quality.
- **Study notes**
  - This header is internal glue; behavior lives mostly in `numbers.c` and `preproc.c`.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/pattern.c`
- **Purpose**: Compiles XSLT match patterns into bytecode-like steps and executes matching for template selection and count/from pattern checks.
- **Important symbols/config**
  - Opcode enum `xsltOp` (`XSLT_OP_ELEM`, `XSLT_OP_PREDICATE`, `XSLT_OP_ANCESTOR`, etc.).
  - Core struct `_xsltCompMatch` (private): pattern text, mode/modeURI, priority, step array, ns context, template link.
  - Compile pipeline: `xsltCompilePatternInternal` + parser helpers (`xsltCompileStepPattern`, `xsltCompileLocationPathPattern`, etc.).
  - Runtime matching: `xsltTestCompMatch`, `xsltTestPredicateMatch`, `xsltTestCompMatchDirect`.
  - Template registry/lookup: `xsltAddTemplate`, `xsltGetTemplate`.
  - Cache maintenance: `xsltCompMatchClearCache`.
- **Dependencies**
  - libxml2 XPath compiler/evaluator, hash tables, tree types.
  - libxslt key subsystem (`xsltGetKey`), imports, template structs, transform runtime extras.
- **Integration role**
  - Central decision engine for `xsl:template match=...` dispatch.
  - Also reused by numbering (`count`/`from`) through `xsltTestCompMatchList`.
- **Risks**
  - Complexity/backtracking in ancestor/predicate matching can be costly for pathological patterns.
  - “Direct” mode (consecutive predicates) uses full XPath evaluation; caching logic is sensitive to document/RTF state.
  - Correctness relies on interned pointer equality for mode/modeURI comparisons.
- **Study notes**
  - Priority calculation after compile is crucial to match conflict resolution.
  - `xsltNormalizeCompSteps` exists to fix runtime-extra indices across imported stylesheets.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/pattern.h`
- **Purpose**: Public/semipublic API surface for pattern compilation/matching and template hash management.
- **Important symbols/config**
  - Opaque `xsltCompMatchPtr`.
  - APIs: `xsltCompilePattern`, `xsltTestCompMatchList`, `xsltAddTemplate`, `xsltGetTemplate`, `xsltCompMatchClearCache`.
- **Dependencies**
  - Pulls `xsltInternals.h` types (stylesheet/template/transform context).
- **Integration role**
  - Connects parser/preprocessor/runtime modules to pattern engine without exposing internals.
- **Risks**
  - API consumers must honor lifetime and context assumptions (compiled matches tied to stylesheet/runtime extras).
- **Study notes**
  - Keep this with `pattern.c` when tracing template selection bugs.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/preproc.c`
- **Purpose**: Stylesheet preprocessing/compilation pass: parse XSLT instruction attributes, precompile XPath/patterns, attach per-node `psvi` instruction data.
- **Important symbols/config**
  - Factory/destructor: `xsltNewStylePreComp`, `xsltFreeStylePreComp`, `xsltFreeStylePreComps`.
  - Per-instruction compilers: `xsltSortComp`, `xsltCopyOfComp`, `xsltValueOfComp`, `xsltNumberComp`, `xsltApplyTemplatesComp`, `xsltVariableComp`, etc.
  - Extension/multi-output support: `xsltDocumentComp`.
  - Dispatch entrypoint: `xsltStylePreCompute` (two major codepaths under `XSLT_REFACTORED`).
- **Dependencies**
  - Heavy dependence on `templates.c` helpers (`xsltEvalStaticAttrValueTemplate`), XPath compiler, pattern compiler (`xsltCompilePattern`), and many runtime instruction handlers.
- **Integration role**
  - Converts stylesheet XML into executable instruction metadata consumed by transform runtime.
  - Feeds numbering subsystem (`xsltNumberData`, compiled `countPat/fromPat`).
- **Risks**
  - Large conditional behavior split (`XSLT_REFACTORED` vs legacy) increases maintenance divergence risk.
  - Some features explicitly unimplemented/TODO (`xsl:number` `lang`, `letter-value`).
  - AVT static detection is conservative; dynamic cases defer to runtime and may cost more.
- **Study notes**
  - Best entry for “why instruction X behaves this way” debugging.
  - Follow `inst->psvi` lifecycle from here into runtime execution modules.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/preproc.h`
- **Purpose**: Header for stylesheet precompute interfaces.
- **Important symbols/config**
  - `xsltExtMarker` sentinel for unknown extension elements.
  - APIs: `xsltDocumentComp`, `xsltStylePreCompute`, `xsltFreeStylePreComps`.
- **Dependencies**
  - Uses internal stylesheet/transform types from `xsltInternals.h`.
- **Integration role**
  - Shared entrypoints for parser/style compilation phases.
- **Risks**
  - Minimal; mostly declarations and ABI surface.
- **Study notes**
  - Pair with `preproc.c` to map compilation stage boundaries.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/security.c`
- **Purpose**: Runtime security policy framework for file/network read/write restrictions during transformation.
- **Important symbols/config**
  - `xsltSecurityPrefs` callback table (`readFile`, `createFile`, `createDir`, `readNet`, `writeNet`).
  - Policy APIs: `xsltSetSecurityPrefs`, `xsltSetDefaultSecurityPrefs`, `xsltSetCtxtSecurityPrefs`.
  - Builtins: `xsltSecurityAllow`, `xsltSecurityForbid`.
  - Enforcement: `xsltCheckRead`, `xsltCheckWrite`, internal `xsltCheckWritePath`.
- **Dependencies**
  - libxml URI parsing and directory helpers; platform stat/Win32 file attribute checks.
- **Integration role**
  - Gatekeeper used before external resource access (documents, includes, output writes, network I/O).
- **Risks**
  - Path canonicalization is not comprehensive; policy callbacks must handle traversal/symlink rules if required.
  - Recursive directory handling in `xsltCheckWritePath` can be sensitive to unusual path forms.
  - Global default prefs pointer is process-wide shared state.
- **Study notes**
  - In deployments, robust behavior depends more on callback implementation than on framework defaults.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/security.h`
- **Purpose**: Public API for configuring and invoking libxslt security preferences.
- **Important symbols/config**
  - `xsltSecurityOption` enum and `xsltSecurityCheck` callback signature.
  - Constructors/setters/getters and check functions (`xsltCheckRead`/`xsltCheckWrite`).
- **Dependencies**
  - `xsltInternals.h` for transform context types.
- **Integration role**
  - Contract for embedding applications to impose sandbox rules.
- **Risks**
  - Misconfigured callbacks can unintentionally allow unsafe access.
- **Study notes**
  - Start here for integrating custom policy with host app.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/templates.c`
- **Purpose**: Template-time/runtime helpers around XPath evaluation, predicate evaluation, and AVT/literal-result-attribute processing.
- **Important symbols/config**
  - XPath wrappers with context preservation: `xsltEvalXPathPredicate`, `xsltEvalXPathStringNs`, `xsltEvalXPathString`.
  - Sequence-to-string helper: `xsltEvalTemplateString`.
  - AVT parsing/evaluation: `xsltAttrTemplateValueProcessNode`, `xsltEvalAttrValueTemplate`, `xsltEvalStaticAttrValueTemplate`.
  - LRE attribute instantiation: `xsltAttrTemplateProcess`, `xsltAttrListTemplateProcess`.
- **Dependencies**
  - libxml XPath engine, namespace lookup, dict internment.
  - Runtime execution (`xsltApplyOneTemplate`), namespace/attribute helpers.
- **Integration role**
  - Shared utility layer used by preprocessing and runtime instruction handlers.
  - Critical for correct XPath context isolation/restoration across nested evaluations.
- **Risks**
  - AVT parser is manual brace scanning; malformed templates rely on runtime error handling.
  - Header notes indicate known API awkwardness (`xsltEvalXPathString` namespace limitations).
  - Attribute processing mutates/overwrites existing properties; correctness depends on namespace resolution consistency.
- **Study notes**
  - Good file to inspect when debugging “wrong context node”, AVT output, or predicate oddities.

---

### FILE: `sources/gaming/wine/libs/xslt/libxslt/templates.h`
- **Purpose**: Public declarations for template/XPath/AVT helper APIs.
- **Important symbols/config**
  - Exposes predicate/string eval, AVT eval, and LRE attribute processing functions.
  - Includes explicit TODO comment: `xsltEvalXPathString` lacks namespace parameterization.
- **Dependencies**
  - libxml XPath headers + `xsltInternals.h`.
- **Integration role**
  - Shared API used by multiple libxslt modules (pattern, preproc, transform paths).
- **Risks**
  - Older API shapes can encourage namespace-context misuse unless callers use `...StringNs`.
- **Study notes**
  - Prefer `xsltEvalXPathStringNs` for namespace-aware string eval paths.

