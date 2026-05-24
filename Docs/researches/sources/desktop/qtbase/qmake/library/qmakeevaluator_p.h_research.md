# Research: sources/desktop/qtbase/qmake/library/qmakeevaluator_p.h

Source group: `group-013877-8380f366080b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/qmake/library/ioutils.cpp`
- Purpose: Fast, low-level path/file/shell helpers used by qmake evaluator code instead of heavier `QFileInfo/QDir` paths in hot code.
- Important symbols/config: `IoUtils::binaryAbsLocation`, `fileType`, `isRelativePath`, `resolvePath`, `shellQuoteUnix`, `shellQuoteWin`; gated extras under `PROEVALUATOR_FULL` (`touchFile`) and `QT_BUILD_QMAKE && Q_OS_UNIX` (`readLinkTarget`).
- Dependencies: Qt core (`QDir`, `QFile`, `QRegularExpression`), plus direct OS APIs (`stat`, `utime/utimensat`, `readlink`, Windows file APIs).
- Integration role: Shared utility layer for evaluator/builtins when resolving paths, checking existence/type, and preparing shell/process arguments.
- Risks: Quoting logic is subtle and platform-specific; mistakes can cause command misexecution/injection surfaces. Path semantics differ from `QFileInfo` (intentionally), so behavior differences are possible.
- Study notes: Read together with call sites in `qmakebuiltins.cpp` (`system_*`, `*_path`, `touch`) and `qmakeevaluator.cpp` (`QMAKESPEC`/feature path resolution).

### `sources/desktop/qtbase/qmake/library/ioutils.h`
- Purpose: Public declaration of `QMakeInternal::IoUtils` utility API for qmake library code.
- Important symbols/config: `FileType` enum, `exists` inline wrapper, platform-routed `shellQuote()`, optional APIs behind `PROEVALUATOR_FULL`.
- Dependencies: `qmake_global.h` for export/inline macros and `QString/QStringView`.
- Integration role: Thin interface boundary consumed broadly by evaluator/globals/builtins.
- Risks: Comment typo at namespace end (`ProFileEvaluatorInternal`) can mislead readers, though code namespace is `QMakeInternal`.
- Study notes: Use this as API map before diving into `ioutils.cpp` implementation details.

### `sources/desktop/qtbase/qmake/library/proitems.cpp`
- Purpose: Implements core data structures for qmake token/value handling (`ProString`, `ProKey`, `ProStringList`, `ProFile` helpers).
- Important symbols/config: Custom hash (`ProString::hash`), lazy hash caching (`m_hash` sentinel), efficient append/join/remove ops, token-string decoders `ProFile::getStr/getHashStr`.
- Dependencies: Qt containers/strings, `QDuplicateTracker` for dedup, `QFileInfo` for per-file directory canonicalization.
- Integration role: Fundamental value representation used by parser/evaluator and builtin execution.
- Risks: Manual memory/string copying and offset/length slicing require invariants; bugs here can corrupt evaluation behavior globally.
- Study notes: Understand `sourceFile` propagation and lazy hash behavior; both are central to include/discard and map key performance.

### `sources/desktop/qtbase/qmake/library/proitems.h`
- Purpose: Declares qmake’s core item model: string wrappers, token enum, variable map types, parsed file container, function definition handles.
- Important symbols/config: `ProString`, `ProKey`, `ProStringList`, `ProValueMap`, `ProToken` stream format, `ProFile`, `ProFunctionDef`, `ProFunctionDefs`; thread-safe refcount switch via `PROPARSER_THREAD_SAFE`.
- Dependencies: Qt core/container headers and `qmake_global.h` macros.
- Integration role: Shared contract between parser, evaluator, and writer-like components; token enum is a cross-module ABI.
- Risks: Token layout changes are high-impact; many routines depend on exact stream encoding semantics.
- Study notes: Start with `ProToken` docs, then trace how `QMakeEvaluator::evaluateExpression` consumes them.

### `sources/desktop/qtbase/qmake/library/qmake_global.h`
- Purpose: Central compile-time macro definitions for qmake library export/inlining behavior.
- Important symbols/config: `QMAKE_EXPORT`, `ALWAYS_INLINE`, `PROEVALUATOR_DEBUG` enablement under `PROEVALUATOR_FULL`.
- Dependencies: `qglobal.h`.
- Integration role: Included nearly everywhere; controls ABI visibility and perf-sensitive inlining.
- Risks: Toolchain-specific inlining branches (notably MinGW exception) affect performance/debuggability.
- Study notes: Keep this in mind when reading “ALWAYS_INLINE” constructors/helpers in hot types.

### `sources/desktop/qtbase/qmake/library/qmakebuiltins.cpp`
- Purpose: Implements builtin qmake replace/test functions and their registration/dispatch.
- Important symbols/config: `ExpandFunc`/`TestFunc` enums; `QMakeEvaluator::initFunctionStatics`; `evaluateBuiltinExpand`, `evaluateBuiltinConditional`; helpers (`quoteValue`, JSON parsing helpers, `getCommandOutput`, `testFunc_cache`).
- Dependencies: Evaluator/parser/VFS/globals/io utils, Qt JSON/regex/process/filesystem APIs, OS-specific process/registry/time headers.
- Integration role: Runtime behavior layer for most qmake language functions (`$$...` and test calls like `contains`, `include`, `system`, `cache`, `touch`, etc.).
- Risks: External command execution and file writes are security-sensitive; many legacy compatibility paths and macro gates increase branch complexity.
- Study notes: Map function name → enum → switch case path; this is the fastest way to reason about qmake language behavior.

### `sources/desktop/qtbase/qmake/library/qmakeevaluator.cpp`
- Purpose: Core interpreter for parsed `.pro/.prf` token streams, variable scopes, function calls, includes/features, and project/spec setup.
- Important symbols/config: `QMakeEvaluator` execution engine (`visitProBlock`, `evaluateExpression`, `visitProVariable`, `visitProLoop`), load pipeline (`prepareProject`, `loadSpec`, `visitProFile`), feature-path resolution, stack/scoping helpers.
- Dependencies: Parser (`QMakeParser`), VFS (`QMakeVfs`), globals/options (`QMakeGlobals`), `IoUtils`, Qt containers/regex/filesystem, optional thread sync under `PROEVALUATOR_THREAD_SAFE`.
- Integration role: Central orchestrator; almost all qmake semantics route through this file.
- Risks: High cyclomatic complexity, many compile-time modes (`FULL`, `CUMULATIVE`, `THREAD_SAFE`), and nontrivial control-flow tokens make regressions easy.
- Study notes: Trace one end-to-end path: `evaluateFile` → `visitProFile` → `visitProBlock` → assignment/test/function dispatch.

### `sources/desktop/qtbase/qmake/library/qmakeevaluator.h`
- Purpose: Public interface for the evaluator engine and handler callbacks.
- Important symbols/config: `QMakeHandler` message/eval callbacks; `QMakeEvaluator::LoadFlags`, `VisitReturn`, value/query APIs, file/function evaluation APIs; compile-time guard forbidding `PROEVALUATOR_FULL && PROEVALUATOR_THREAD_SAFE`.
- Dependencies: Parser/VFS/item/io headers; Qt process/mutex conditionals.
- Integration role: Declares evaluator contract used by qmake frontends and related internals.
- Risks: Large surface area with many public data members (historical style) increases coupling and makes invariants less explicit.
- Study notes: Use this file as the authoritative map of evaluator capabilities before reading implementation.

### `sources/desktop/qtbase/qmake/library/qmakeevaluator_p.h`
- Purpose: Private evaluator internals: debug macros and builtin/static metadata structures.
- Important symbols/config: `QMakeBuiltinInit`, `QMakeBuiltin`, `QMakeStatics`, `statics` global, debug formatting macros (`dbg*`, `traceMsg`, `debugMsg`) gated by `PROEVALUATOR_DEBUG`.
- Dependencies: `proitems.h`.
- Integration role: Bridges static builtin tables and debug instrumentation shared across evaluator/builtin implementation.
- Risks: Macro-heavy debug plumbing can hide control-flow/perf impact when debug flags change.
- Study notes: Understanding `QMakeStatics` is key for global evaluator state (builtin maps, deprecated var map, sentinel fake value).

### `sources/desktop/qtbase/qmake/library/qmakeglobals.cpp`
- Purpose: Implements global qmake runtime options/state: CLI parsing, environment/spec handling, path normalization, property parsing.
- Important symbols/config: `QMakeGlobals::addCommandLineArguments`, `commitCommandLineArguments`, `useEnvironment`, `setDirectories`, `shadowedPath`, `expandEnvVars`, `parseProperties`.
- Dependencies: Evaluator for quoting helper, `IoUtils`, Qt file/path/process utilities, OS APIs.
- Integration role: Supplies configuration/context consumed by `QMakeEvaluator` during project/spec evaluation.
- Risks: CLI/state machine parsing is permissive and legacy-driven; subtle ordering/phase behavior (`-early/-before/-after/-late`) can surprise.
- Study notes: Study with `qmakeglobals.h` and evaluator `loadSpec/visitProFile` to understand when each option becomes effective.

### `sources/desktop/qtbase/qmake/library/qmakeglobals.h`
- Purpose: Declares global config objects used across qmake evaluation lifecycle.
- Important symbols/config: `QMakeEvalPhase`, `QMakeBaseKey`/`QMakeBaseEnv` cache key+env holder, `QMakeCmdLineParserState`, `QMakeGlobals` option and property API.
- Dependencies: `qmake_global.h`, `proitems.h`, optional `property.h`, Qt threading/process headers via macros.
- Integration role: Central state carrier between command-line setup and evaluator execution, including shared base environments.
- Risks: Shared mutable state (`baseEnvs`, command-derived fields) is sensitive to lifecycle and threading mode.
- Study notes: Keep track of which methods are pre-evaluation setup (`setCommandLineArguments`, `setDirectories`) versus runtime lookup helpers (`propertyValue`, `expandEnvVars`).

