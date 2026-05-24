# Research: sources/base-system/zstd/build/VS2008/fullbench/fullbench.vcproj

Source group: `group-009523-2a3699cd8033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/build/VS2008/fullbench/fullbench.vcproj`

### Purpose
Defines a Visual Studio 2008 C/C++ project (`fullbench`) that builds a console benchmark executable for zstd performance testing on Windows (`ConfigurationType="1"`).

### Important configuration and symbols
- Project identity:
  - `Name="fullbench"`, fixed `ProjectGUID`, `Keyword="Win32Proj"`.
- Platforms:
  - `Win32` and `x64`.
- Build outputs:
  - `$(SolutionDir)bin\$(PlatformName)\$(ConfigurationName)` with per-config intermediates.
- Compiler includes:
  - Pulls from `lib`, `lib/common`, `lib/legacy`, `programs`, `programs/legacy`.
- Preprocessor:
  - Debug: `WIN32;_DEBUG;_CONSOLE`
  - Release: `WIN32;NDEBUG;_CONSOLE`
- Warning/strictness:
  - Warning level 4 across configs.
  - `WarnAsError="true"` only in Debug configs.
- Optimization profile:
  - Debug: no optimization, runtime checks enabled.
  - Release: optimization/intrinsics/frame-pointer omission + function-level linking + linker COMDAT/ref optimizations.
- CRT/link behavior:
  - Debug uses runtime library value `3` (debug DLL CRT in VS2008 terms).
  - Release uses value `0` (static CRT).
  - Console subsystem for all configs.
- Architecture-specific linker targets:
  - `TargetMachine="1"` (x86), `TargetMachine="17"` (x64).

### Dependencies
- Compiles zstd core sources directly (not just linking a prebuilt static lib), including:
  - `lib/common/*`, `lib/compress/*`, `lib/decompress/*`.
- Pulls benchmark/program support:
  - `programs/datagen.c`, `benchfn.c`, `util.c`, `timefn.c`.
- Benchmark entry/test harness:
  - `tests/fullbench.c`.
- Header set includes internal compression/decompression headers and public API (`lib/zstd.h`).

### Integration role
Acts as a Windows-specific legacy build target for the `fullbench` benchmark inside the zstd source tree, likely as part of a larger VS2008 solution. It mirrors core library composition so benchmark binaries track internal codec changes.

### Risks / maintenance concerns
- Hardcoded relative paths (`..\..\..`) are fragile to directory layout changes.
- VS2008 project format can drift from CMake/modern build definitions, causing source-list or flag skew.
- `WIN32` macro is present even for x64 configs; usually tolerated, but can confuse conditional code if assumptions are sloppy.
- Debug/Release CRT model mismatch (DLL debug CRT vs static release CRT) may affect comparability and integration expectations.
- `WarnAsError` only in Debug means release-only warnings may go unnoticed.

### Study notes
- Cross-check this source list against current canonical build manifests to detect missing/new zstd modules.
- Verify whether `legacy` include dirs are still needed for this target.
- If reproducible benchmarking matters, document CRT/optimization differences per config and align with non-Windows benchmark settings.

