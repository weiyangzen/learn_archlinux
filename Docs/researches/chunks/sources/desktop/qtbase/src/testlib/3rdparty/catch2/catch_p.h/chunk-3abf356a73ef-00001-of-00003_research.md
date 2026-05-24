## `sources/desktop/qtbase/src/testlib/3rdparty/catch2/catch_p.h` (chunk 1/3)

### Purpose
This chunk is the front half of Catch2 v2.13.10’s single-header amalgamation (vendored in Qt testlib). It defines core compile-time configuration, assertion/macro machinery, test auto-registration, stringification, matchers, generators, reporter interfaces, and the start of benchmarking internals.

### Important symbols and configuration
- Version/entry macros: `CATCH_VERSION_*`, `CATCH_IMPL`, `CATCH_CONFIG_ALL_PARTS`, `CATCH_CONFIG_MAIN`, `CATCH_CONFIG_RUNNER`.
- Platform/compiler detection: `CATCH_PLATFORM_*`, `CATCH_CONFIG_*` feature toggles (exceptions, POSIX signals, SEH, async, C++17 optional/string_view/variant/byte, etc.).
- Warning control macros: `CATCH_INTERNAL_START_WARNINGS_SUPPRESSION`, `CATCH_INTERNAL_SUPPRESS_*`.
- Core types: `SourceLineInfo`, `StringRef`, `NonCopyable`, `NameAndTags`, `AutoReg`, `ITestInvoker`, `IResultCapture`, `IConfig`.
- Registration macros: `INTERNAL_CATCH_TESTCASE*`, template test macros, `CATCH_REGISTER_TAG_ALIAS`.
- Assertion pipeline: `Decomposer`, `ExprLhs`, `BinaryExpr`, `UnaryExpr`, `AssertionHandler`, `INTERNAL_CATCH_TEST`, `INTERNAL_CATCH_THROWS*`, `INTERNAL_CHECK_THAT`.
- Stringification: `StringMaker<T>` plus specializations (STL, ranges, chrono, enums).
- Matchers: string/floating/vector/generic predicate matchers and composition (`&&`, `||`, `!`).
- Generators: `GENERATE`, `value/values/table/range/random/from_range/filter/map/repeat/chunk/take`.
- Reporter-facing structures/interfaces: `AssertionStats`, `SectionStats`, `TestCaseStats`, `IStreamingReporter`, `IReporterRegistry`, reporter base classes.

### Dependencies
- Heavy standard library usage: `<string>`, `<vector>`, `<tuple>`, `<type_traits>`, `<chrono>`, `<random>`, `<memory>`, `<ostream>`, etc.
- Conditional platform/compiler branches for Clang/GCC/MSVC, Apple ObjC runtime, Windows SEH, POSIX signals.
- Relies on runtime hubs/context APIs (`getMutableRegistryHub`, `getResultCapture`, `getCurrentContext`) declared here and implemented later in file/other parts.

### Integration role
- Serves as the infrastructure layer that user-facing Catch macros expand into.
- Connects compile-time declarations (macros/templates) to runtime registries and result capture.
- In Qt’s tree, this is third-party test framework plumbing; project tests using Catch macros depend on this behavior directly.

### Risks and sharp edges
- Extremely macro-heavy; debugging expansion/diagnostics is difficult.
- Static initialization registration (`AutoReg`, translator/reporter registrars) can create order/linkage surprises.
- Behavior varies significantly by config macros (`CATCH_CONFIG_DISABLE_EXCEPTIONS`, `CATCH_CONFIG_FAST_COMPILE`, matcher/stringifier toggles).
- Compile-time and binary-size overhead is substantial, especially with template test/matcher/generator features.
- Pointer/int comparison helpers and platform-specific branches may hide portability edge cases.

### Study notes
- Best reading order for behavior tracing:
  1. `INTERNAL_CATCH_TEST*` macros  
  2. `Decomposer`/`ExprLhs`/`ITransientExpression`  
  3. `AssertionHandler` + `IResultCapture`
- For test discovery/registration, trace `TEST_CASE`-style macros to `AutoReg` and registry hub calls.
- For data-driven tests, trace `GENERATE` to `Generators::generate` and `IGeneratorTracker`.
- Chunk ends mid-benchmark implementation (`ExecutionPlan` area), so full benchmarking flow needs chunks 2/3 and 3/3.
