### Chunk Notes: `sources/gaming/dxvk-nvapi/inc/catch2/catch_amalgamated.hpp` (bytes `0-262144`, chunk `1/3`)

**Purpose**
- Amalgamated Catch2 v3.14.0 header that inlines most framework surface: platform/compiler feature detection, core runtime interfaces, assertion decomposition, benchmark subsystem, config/CLI parser, test registration macros, and stringification utilities.
- Designed for convenience include (`catch_all` style), trading faster adoption for heavier compile cost.

**Important symbols/configuration**
- Platform/compiler detection macros: `CATCH_PLATFORM_*`, `CATCH_CPP17_OR_GREATER`, `CATCH_CPP20_OR_GREATER`, warning suppression macros (`CATCH_INTERNAL_SUPPRESS_*`), exception mode (`CATCH_CONFIG_DISABLE_EXCEPTIONS`), signal/SEH toggles.
- Context/runtime globals: `Catch::Context`, `getCurrentContext()`, `getResultCapture()`, `IConfig`, `IResultCapture`, registry hub interfaces.
- Assertion model:
  - Decomposition pipeline: `Decomposer`, `ExprLhs`, `BinaryExpr`, `UnaryExpr`, `ITransientExpression`.
  - Execution/reporting: `AssertionHandler`, `AssertionInfo`, `AssertionResult`, result enums (`ResultWas`, `ResultDisposition`).
  - User macros families: `REQUIRE/CHECK/...`, prefixed `CATCH_*` variants, disabled-mode no-op variants.
- Benchmarking stack:
  - `Benchmark`, `ExecutionPlan`, `Chronometer`, `BenchmarkFunction`, `run_for_at_least`, environment estimation (`measure_environment`, clock resolution/cost).
  - Bench macros: `BENCHMARK`, `BENCHMARK_ADVANCED` (+ prefixed forms).
- Config/CLI:
  - `ConfigData`, `Config`, `Session`, Clara parser types (`Opt`, `Arg`, `Parser`, `Args`), reporter spec parsing.
- Utility/core types:
  - `StringRef`, `Optional`, lightweight `unique_ptr`, `ReusableStringStream`, `Approx`, `SourceLineInfo`, section/test registration helpers.

**Dependencies**
- Standard library heavy usage: `<string>`, `<vector>`, `<chrono>`, `<type_traits>`, `<optional>`, `<variant>`, `<tuple>`, `<map>`, `<ostream>`, etc., conditionally enabled by feature macros.
- OS/compiler intrinsics and pragmas: GCC/Clang/MSVC/NVCC/NVHPC branches, POSIX/Windows behavior differences.
- Internal module coupling is high because amalgamation flattens previously separate headers into one translation unit view.

**Integration role in repo**
- Vendor third-party test framework header under `dxvk-nvapi`; likely consumed by test sources via single include.
- Establishes compile-time behavior for tests across toolchains/platforms without external Catch2 dependency resolution.

**Risks / caveats**
- Large include footprint and macro density can increase compile time and macro-collision/debug complexity.
- Behavior is highly macro-config driven; small flag changes (`CATCH_CONFIG_*`) can materially alter exception handling, registration, output, and assertion semantics.
- Toolchain/version conditionals are complex (e.g., Clang/GCC/MSVC/NVCC branches), so edge regressions are possible when upgrading compilers.
- This chunk ends mid-template-test registration macro block, so full template test machinery and downstream definitions are incomplete in this view.

**Study notes**
- Read in layers: (1) capability/config macros, (2) assertion decomposition + handler flow, (3) registration macros, (4) config/session CLI pipeline, (5) benchmark pipeline.
- For debugging test behavior, trace from public macro (`REQUIRE`, `SECTION`, `BENCHMARK`) to corresponding `INTERNAL_CATCH_*` macro and then into `AssertionHandler`/`IResultCapture`.
- Treat as generated vendor file: prefer changing upstream Catch2 config or build flags rather than editing this amalgamated header directly.
