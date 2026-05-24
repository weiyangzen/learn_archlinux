# Research: sources/gaming/wine/dlls/msvcr110/msvcr110.spec

Source group: `group-019162-bac96f6a6b07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcr110/Makefile.in`

- **Purpose**: Build definition for Wine’s `msvcr110.dll` (MSVC 2012 CRT compatibility runtime) and its import library `msvcr110`.
- **Important configuration/symbols**:
  - `MODULE = msvcr110.dll`, `IMPORTLIB = msvcr110`
  - `EXTRADEFS = -D_CRTIMP=`: neutralizes CRT import decoration for this build.
  - `PARENTSRC = ../msvcrt`: indicates shared/borrowed implementation structure from base `msvcrt`.
  - `IMPORTS = $(MUSL_PE_LIBS) ntdll`, `DELAYIMPORTS = advapi32 user32`: core dependency wiring and lazy-loaded Win32 deps.
  - `SOURCES`: broad CRT surface split into runtime startup, exceptions per-arch (`except_*`), IO/filesystem, locale/mbcs/wcs, math, threading, process, etc.
- **Dependencies**: Build-time/runtime dependence on Wine CRT infrastructure plus low-level NT (`ntdll`) and delayed higher-level system APIs (`advapi32`, `user32`).
- **Integration role**: Central assembly point that chooses which implementation units become the exported VC++ 2012 runtime ABI.
- **Risks**:
  - Source list drift vs exported ABI in `.spec` can produce missing entry points or wrong behavior.
  - Arch-specific exception files imply high ABI sensitivity across i386/x86_64/ARM/ARM64.
- **Study notes**:
  - Map `SOURCES` modules to `.spec` export families (e.g., `concurrency.c` ↔ Concurrency exports, `except*.c` ↔ EH/RTTI exports).
  - Verify delayed imports are only used in code paths that tolerate late binding.

## `sources/gaming/wine/dlls/msvcr110/msvcr110.spec`

- **Purpose**: Authoritative export table/ABI contract for `msvcr110.dll`; defines exported names, calling conventions, arch filters, forwarding, and stub status.
- **Important symbols/config patterns**:
  - Export directives like `@ cdecl|thiscall|stdcall -arch=... mangled_name(args) impl_alias`.
  - `@ stub` marks declared-but-unimplemented APIs.
  - `@ extern` exposes CRT globals/vtables (`__argc`, `__argv`, RTTI vtables, locale globals, etc.).
  - Heavy presence of C++-mangled exports for Concurrency Runtime, exceptions/RTTI, plus large C/POSIX CRT API surface.
- **Dependencies**:
  - Internal bindings to implementation symbols expected in listed source files.
  - External forwarding/import use of `ntdll`, `kernel32` (and indirect system APIs referenced by helper exports).
- **Integration role**:
  - This file is the compatibility boundary apps actually link/load against.
  - Enables cross-arch ABI shape control (different calling convention/availability per target arch).
- **Risks**:
  - Large `@ stub` footprint means runtime gaps; applications may load but fail on feature use (notably advanced Concurrency/diagnostic paths).
  - Mangled-name + calling-convention mismatches are high-impact ABI break risks.
  - Arch-conditional coverage is uneven; behavior can diverge significantly by architecture.
- **Study notes**:
  - Prioritize auditing stubs in high-usage families: Concurrency scheduler/task APIs, exception handling helpers, debug/trace hooks.
  - Track aliasing/forwarded entries to ensure implementation parity with VC++ 2012 expectations.
  - Useful next pass: script-export inventory (implemented vs stubbed vs extern) to quantify compatibility gaps.

