## CHUNK: `sources/desktop/qtbase/src/testlib/3rdparty/catch2/catch_p.h` (chunk-3abf356a73ef-00002-of-00003)

### Purpose
This chunk is a large middle section of Catch2’s amalgamated implementation used by Qt’s testlib. It primarily covers:
- Benchmark execution + statistical analysis
- Assertion/result handling and test run orchestration
- Command-line parsing (embedded Clara)
- Reporter/registry/session infrastructure
- Platform abstractions (debugger detection, colors, fatal signals, output capture, RNG)

### Important symbols and configuration
- Benchmark path:
  - `Benchmark::ExecutionPlan::run`, `Detail::analyse_samples`, `bootstrap`, `jackknife`, `resample`, `classify_outliers`
  - `measure_environment`, `estimate_clock_resolution`, `estimate_clock_cost`
  - `Benchmark::Benchmark::prepare/run`
- Benchmark config gates:
  - `CATCH_CONFIG_ENABLE_BENCHMARKING`
  - runtime knobs from `IConfig`: `benchmarkSamples`, `benchmarkResamples`, `benchmarkConfidenceInterval`, `benchmarkNoAnalysis`, `benchmarkWarmupTime`
- Runtime core:
  - `RunContext` (implements `IResultCapture`/`IRunner`)
  - `TrackerContext`, `SectionTracker`, generator tracking in test cycles
  - `Session` (CLI apply + run lifecycle), `TestGroup`
- CLI:
  - `clara::Parser`, `Opt`, `Arg`, `ExeName`, `Help`
  - Catch CLI options map into `ConfigData` in `makeCommandLineParser`
- Platform/config conditionals:
  - `CATCH_CONFIG_POSIX_SIGNALS`, `CATCH_CONFIG_WINDOWS_SEH`
  - `CATCH_CONFIG_COLOUR_WINDOWS` / `_ANSI` / `_NONE`
  - `CATCH_CONFIG_NEW_CAPTURE`, `CATCH_CONFIG_DISABLE_EXCEPTIONS`, `CATCH_CONFIG_USE_ASYNC`

### Dependencies
- Heavy STL usage (`vector`, `algorithm`, `random`, `future`, `regex`, `iostream`, `chrono`, etc.)
- OS APIs:
  - POSIX: `signal`, `sigaction`, `sigaltstack`, `isatty`, `/proc/self/status`
  - Windows: SEH/debug APIs, console color APIs, CRT leak checker
- Internal Catch subsystems:
  - Config, reporters, registry hub, test case registry, tag aliases, exception translators, streams, string utilities

### Integration role
This chunk is the central “engine room” connecting:
- User-facing macros/assertions/benchmarks
- CLI/config parsing
- Test discovery/filtering/sorting
- Execution state tracking (sections + generators)
- Reporting and output transport
- Platform-specific diagnostics and safety handling

### Risks and edge cases
- Global/singleton-heavy design (`Context`, registry singleton, static caches) implies limited thread-safety assumptions.
- Benchmark environment cache (`static` heap pointer in `measure_environment`) is intentionally process-lifetime and never freed.
- CLI parser has fixed temporary array size (`parseInfos[512]`), guarded by `assert(totalParsers < 512)`; debug-only protection.
- Fatal signal/SEH handling is complex and platform-dependent; misconfiguration could affect debugger/signal interoperability.
- `TagAliasRegistry::expandAliases` performs first-match substring replacement, which may be surprising for overlapping aliases.
- Output redirection and low-level fd duplication are platform-fragile areas.

### Study notes
- Read execution flow in this order:
  1. `Session::runInternal`
  2. `TestGroup::execute`
  3. `RunContext::runTest` / `runCurrentTest`
  4. `AssertionHandler` + `RunContext::handle*`
- For benchmarks, trace:
  1. `Benchmark::run`
  2. `prepare`
  3. `ExecutionPlan::run`
  4. `Detail::analyse`
  5. `analyse_samples` (bootstrap/jackknife)
- Keep macro gates in mind; many codepaths compile out based on `CATCH_CONFIG_*`.
