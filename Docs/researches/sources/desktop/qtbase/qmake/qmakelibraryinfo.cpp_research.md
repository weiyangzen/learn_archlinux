# Research: sources/desktop/qtbase/qmake/qmakelibraryinfo.cpp

Source group: `group-013866-f108dc4a07d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/qmake/CMakeLists.txt`
- **Purpose:** Build wiring for qmake and shared qmake-support objects in Qt’s CMake build.
- **Important symbols/config:** `QT_WILL_BUILD_TOOLS`, `QT_FEATURE_qmake`, `qt_internal_add_tool`, `QtLibraryInfo` object lib, `QMAKE_VERSION_STR="3.1"`, `QT_HOST_MKSPEC`, `QT_TARGET_MKSPEC`, `QT_HOST_DATADIR`.
- **Dependencies:** Links `PlatformCommonInternal`, `Qt::CorePrivate`; includes `library/*`, generators, and core qmake sources.
- **Integration role:** Defines the `qmake` tool target, docs target (`qt_internal_add_docs`), and fallback `INTERFACE` target when tools are not built.
- **Risks:** Many behavior gates are compile-time; differing build flags across `QtLibraryInfo` and other libs can cause compiler issues (explicitly called out for clang-cl). Unity build exclusions indicate known ODR/symbol clashes.
- **Study notes:** Start here to map feature flags to source inclusion and to understand when qmake is fully built vs docs-only.

## `sources/desktop/qtbase/qmake/cachekeys.h`
- **Purpose:** Defines cache key types and cache cleanup hooks used across qmake runtime caches.
- **Important symbols/config:** `FixStringCacheKey`, `FileInfoCacheKey`, `qmakeAddCacheClear`, `qmakeClearCaches`, `qmakeDeleteCacheClear`, `qmakeFreeCacheClear`.
- **Dependencies:** `option.h`, `project.h`, Qt containers/IO, `qmake_getpwd()`.
- **Integration role:** Provides hash/equality semantics for caches in `Option::fixString` and file-related caching paths.
- **Risks:** Hash excludes `pwd` (commented out) while equality includes it; correctness is preserved but collision rate may increase. Relative-path detection is hand-rolled and platform-sensitive.
- **Study notes:** Track where these keys are instantiated to understand cache lifetime and invalidation.

## `sources/desktop/qtbase/qmake/main.cpp`
- **Purpose:** Main executable flow for qmake: CLI handling, mode dispatch, project evaluation, and makefile/project generation.
- **Important symbols/config:** `runQMake`, `doInstall`/`doQInstall` (plus Win-only `doSed`, `doLink`, `dumpMacros`), `qmake_getpwd`/`qmake_setpwd`, `Option::init`, `MetaMakefileGenerator::createMetaGenerator`.
- **Dependencies:** `Option`, `QMakeProject`, `QMakeParser`, `QMakeGlobals`, `QMakeProperty`, `QMakeVfs`, `IoUtils`.
- **Integration role:** Orchestrates all major subsystems and returns canonical qmake exit codes.
- **Risks:** Global mutable process state (`pwd`, `Option::*`), direct `exit()` paths in downstream code, platform-specific install emulation behavior, and filesystem mutation during `-install`.
- **Study notes:** Read this after `option.*` to follow end-to-end control flow by `qmake_mode`.

## `sources/desktop/qtbase/qmake/meta.cpp`
- **Purpose:** Loads and caches metadata variable maps from project/meta files.
- **Important symbols/config:** `QMakeMetaInfo::cache_vars`, `readLib`, `checkLib`.
- **Dependencies:** `QMakeProject`, `Option::normalizePath`, evaluator load flag `LoadProOnly`.
- **Integration role:** Reuses parsed variable maps across repeated metadata lookups.
- **Risks:** Cache has no staleness checks; file changes during process lifetime are not reflected unless process restarts.
- **Study notes:** Useful for understanding metadata reuse and avoiding repeated parser cost.

## `sources/desktop/qtbase/qmake/meta.h`
- **Purpose:** Interface for metadata variable access (`QMakeMetaInfo`).
- **Important symbols/config:** `isEmpty`, `values`, `first`, `variables`, static `checkLib`, `readLib`.
- **Dependencies:** `project.h` types (`ProKey`, `ProString`, `ProValueMap`).
- **Integration role:** Thin accessor layer around cached variable map for consumers in generation/evaluation logic.
- **Risks:** `values()` can create entries via `operator[]`; legacy compiler workaround branch in `first()` adds maintenance complexity.
- **Study notes:** Map these helpers to callsites to see where metadata values are expected to exist vs lazily created.

## `sources/desktop/qtbase/qmake/option.cpp`
- **Purpose:** Central command-line parsing, mode selection, global option state initialization, path/string normalization, and cache cleanup registry.
- **Important symbols/config:** `Option::init`, `parseCommandLine`, `prepareProject`, `postProcessProject`, `fixString`, `debug_msg_internal`, `warn_msg`, `EvalHandler`, `qmakeAddCacheClear`/`qmakeClearCaches`.
- **Dependencies:** `cachekeys.h`, `ioutils.h`, `QMakeGlobals`, `QMakeLibraryInfo`, `QLibraryInfoPrivate`, unordered_map caching.
- **Integration role:** Establishes runtime configuration consumed by parser/evaluator/generators and sets effective project files.
- **Risks:** Heavy static mutable globals (not thread-safe), custom `QMAKEFLAGS` tokenizer is simplistic, and `fixString` cache correctness relies on key/equality behavior.
- **Study notes:** This is the highest-leverage file for behavior changes in CLI semantics and path handling.

## `sources/desktop/qtbase/qmake/option.h`
- **Purpose:** Declares global `Option` state, modes, warning/debug APIs, and path-fixing helpers.
- **Important symbols/config:** `QMAKE_MODE`, `CmdLineFlags`, `StringFixFlags`, nested `prop/projfile/mkfile` option groups, `EvalHandler`.
- **Dependencies:** qmake core parser/evaluator/global headers.
- **Integration role:** Shared contract used nearly everywhere in qmake runtime.
- **Risks:** Global singleton-style design encourages cross-module coupling and ordering assumptions.
- **Study notes:** Use as index for where each knob is stored before drilling into implementation.

## `sources/desktop/qtbase/qmake/project.cpp`
- **Purpose:** `QMakeProject` implementation: project reading/evaluation, function test/expand helpers, and variable dumping.
- **Important symbols/config:** `read`, `test`, `expand` overloads, `dump`, internal `boolRet`.
- **Dependencies:** Inherits behavior from `QMakeEvaluator`; relies on `Option::globals/parser/vfs/evalHandler`.
- **Integration role:** Main evaluator wrapper used by `main.cpp`, metadata loader, and likely generators.
- **Risks:** `boolRet` and expand paths may `exit(3)` on evaluator errors, which bypasses higher-level recovery.
- **Study notes:** Compare call paths for built-in vs user-defined functions (`statics.functions` / `m_functionDefs`).

## `sources/desktop/qtbase/qmake/project.h`
- **Purpose:** Public-ish façade over `QMakeEvaluator` for qmake project operations.
- **Important symbols/config:** project path/root accessors, `read`, `expand`, `test`, `variables`, `intValue`, `using` re-exports of evaluator APIs.
- **Dependencies:** `qmakeevaluator.h` and Pro* types.
- **Integration role:** Defines the object contract consumed by CLI flow and support modules.
- **Risks:** Private inheritance + many `using` exports can obscure ownership boundaries between wrapper and base.
- **Study notes:** Use this file to identify stable entry points before examining evaluator internals.

## `sources/desktop/qtbase/qmake/property.cpp`
- **Purpose:** Implements qmake persistent/queryable property system, combining computed Qt install paths with user-scope overrides.
- **Important symbols/config:** `propList[]`, `QMakeProperty::reload/value/queryProperty/setProperty/unsetProperty`, return codes `0` and `101`.
- **Dependencies:** `QMakeLibraryInfo`, `QLibraryInfo`, `QSettings`, `PropertyPrinter`.
- **Integration role:** Handles `-query`, `-set`, `-unset` modes in `main.cpp`.
- **Risks:** Mixed dynamic/computed values can be confusing (`/raw`, `/get`, `/src`, `/dev` variants). Unknown properties return failure code 101 with `"**Unknown**"` output.
- **Study notes:** Understand `propList` first; it defines most user-visible property surface.

## `sources/desktop/qtbase/qmake/property.h`
- **Purpose:** Declares `QMakeProperty` API and internal storage.
- **Important symbols/config:** `QHash<ProKey, ProString> m_values`, `QSettings *settings`, `queryProperty` printer injection.
- **Dependencies:** `proitems.h`, `propertyprinter.h`.
- **Integration role:** Boundary between property computation and output formatting.
- **Risks:** Lazy `QSettings` init means state source is split across in-memory defaults and persisted user keys.
- **Study notes:** The printer callback parameter is key for alternate output formats/tests.

## `sources/desktop/qtbase/qmake/propertyprinter.cpp`
- **Purpose:** Output formatting for property queries (plain text and JSON).
- **Important symbols/config:** `qmakePropertyPrinter`, `jsonPropertyPrinter`.
- **Dependencies:** iostream plus Qt JSON classes.
- **Integration role:** Used by `QMakeProperty::queryProperty` to render CLI output.
- **Risks:** Single-value query prints only value (no key), which is convenient but format-sensitive for scripts.
- **Study notes:** JSON printer gives safer machine-readable output for tooling.

## `sources/desktop/qtbase/qmake/propertyprinter.h`
- **Purpose:** Declares property printer function type and default implementations.
- **Important symbols/config:** `using PropertyPrinter = std::function<...>`.
- **Dependencies:** Qt list/pair/string types, `<functional>`.
- **Integration role:** Enables output strategy injection without changing property retrieval logic.
- **Risks:** `std::function` indirection is fine here but can hide expensive captures if extended.
- **Study notes:** Good seam for tests and future structured output variants.

## `sources/desktop/qtbase/qmake/qmake_pch.h`
- **Purpose:** Precompiled-header aggregation for qmake compilation.
- **Important symbols/config:** `_CRT_RAND_S` pre-define, temporary `_POSIX_` define around Windows include, common C/Qt includes.
- **Dependencies:** Core Qt headers and C runtime headers.
- **Integration role:** Build-time performance and platform include normalization.
- **Risks:** Macro side effects (`_POSIX_`, `_CRT_RAND_S`) can subtly affect included headers/platform APIs.
- **Study notes:** Check this when debugging platform-specific compile issues or missing declarations.

## `sources/desktop/qtbase/qmake/qmakelibraryinfo.cpp`
- **Purpose:** Resolves Qt/qmake path metadata from built-ins and `qt.conf`, including host/target/sysroot handling.
- **Important symbols/config:** `QMakeLibrarySettings`, `QMakeLibraryInfo::rawLocation/path/reload/haveGroup/sysrootify`, fallback chain across `FinalPaths`, `EffectivePaths`, `EffectiveSourcePaths`, `DevicePaths`.
- **Dependencies:** `QLibraryInfoPrivate`, `QSettings`, compile-time macros like `QT_HOST_DATADIR`, `QT_TARGET_MKSPEC`, `QT_HOST_MKSPEC`.
- **Integration role:** Core path provider for property queries and build/evaluator configuration.
- **Risks:** Complex fallback/relativization logic is error-prone in cross-builds; environment substitution in config values may produce surprising results.
- **Study notes:** Trace one key (for example `PrefixPath`) through `rawLocation` to understand precedence and absolute-path resolution.

## `sources/desktop/qtbase/qmake/qmakelibraryinfo.h`
- **Purpose:** Declares qmake-specific path API and extra path enums beyond `QLibraryInfo`.
- **Important symbols/config:** `LibraryPathQMakeExtras` (`Host*`, `TargetSpecPath`, `HostSpecPath`, `SysrootPath`, `SysrootifyPrefixPath`), `PathGroup`.
- **Dependencies:** `qlibraryinfo.h`, Qt string types.
- **Integration role:** Type-level contract used by property and option subsystems for host/target path separation.
- **Risks:** Enum ordering constraints are strict (comment notes coupling to other code); additions require synchronized mapping updates.
- **Study notes:** Keep header comments in sync with `hostToTargetPathEnum()` in the `.cpp` when extending paths.

