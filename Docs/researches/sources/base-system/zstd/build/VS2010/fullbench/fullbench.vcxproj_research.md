# Research: sources/base-system/zstd/build/VS2010/fullbench/fullbench.vcxproj

Source group: `group-009529-7a070900f0ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/build/VS2010/fullbench/fullbench.vcxproj`

**Purpose**
- Visual Studio 2010 C++ project for building `fullbench` as a console benchmark executable (from `tests/fullbench.c`) on Windows.
- It compiles Zstandard core sources directly into the binary instead of linking against a prebuilt `zstd` library project.

**Important symbols/configuration**
- Config matrix: `Debug|Win32`, `Debug|x64`, `Release|Win32`, `Release|x64`.
- Output layout:
  - `OutDir`: `$(SolutionDir)bin\$(Platform)_$(Configuration)\`
  - `IntDir`: `$(SolutionDir)bin\obj\fullbench_$(Platform)_$(Configuration)\`
- IncludePath extends solution defaults with:
  - `..\..\lib`, `..\..\programs`, `..\..\lib\legacy`, `..\..\lib\common`, plus `$(UniversalCRT_IncludePath)`.
- Compiler policy:
  - Warning level `Level4` everywhere.
  - `TreatWarningAsError=true` in Debug, `false` in Release.
  - Debug: optimization off.
  - Release: `MaxSpeed`, function-level linking, intrinsic functions, whole-program optimization.
  - Release uses `RuntimeLibrary=MultiThreaded` (static CRT, `/MT` style).
- Linker:
  - Console subsystem, debug info enabled even in Release.
  - COMDAT folding + reference optimization in Release.
- Preprocessor:
  - Debug: `WIN32;_DEBUG;_CONSOLE`
  - Release: `WIN32;NDEBUG;_CONSOLE`

**Dependencies**
- Source-level dependency set is broad and explicit:
  - `lib/common`, `lib/compress`, `lib/decompress`, `lib/legacy`
  - `programs` helpers (`util`, `timefn`, `datagen`, `lorem`, `benchfn`)
  - benchmark driver `tests/fullbench.c`
- Header list includes key public/internal APIs (`zstd.h`, `zstd_internal.h`, `zstd_errors.h`, codec internals, threading/pool, bench helpers).

**Integration role**
- Acts as a self-contained Windows benchmark build target inside the VS2010 solution tree.
- Useful for performance/testing workflows on Windows without requiring separate library artifact wiring.

**Risks / maintenance concerns**
- `WIN32` is defined even for `x64`; usually tolerated but can confuse platform-conditional code.
- `TreatWarningAsError` differs by config, so Debug/Release can diverge in build health.
- Static CRT in Release (`/MT`) may conflict with projects expecting dynamic CRT (`/MD`) when mixing binaries.
- Manual source enumeration is brittle: new/renamed zstd files must be mirrored here or the benchmark build silently drifts from upstream code paths.
- VS2010-era project settings may lag modern MSVC/toolchain expectations (CRT/include behavior, analyzer settings).

**Study notes**
- To track benchmark fidelity, compare this file list with upstream `lib/*` and `tests/fullbench.c` includes whenever zstd is upgraded.
- If diagnosing Windows-only benchmark variance, inspect config deltas first: CRT mode, optimization flags, and threading-related source set (`pool.c`, `threading.c`, `zstdmt_compress.c`).

