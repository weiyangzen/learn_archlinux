# Research: sources/gaming/wine/dlls/msvcr100/msvcr100.spec

Source group: `group-019160-608a3c1b830d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcr100/Makefile.in`

- **Purpose**: Build definition for Wine’s `msvcr100.dll` (VC++ 2010 CRT compatibility DLL) and its import library `msvcr100`.
- **Important symbols/configuration**:
  - `MODULE = msvcr100.dll`, `IMPORTLIB = msvcr100`.
  - `EXTRADEFS = -D_CRTIMP=` indicates CRT import decoration handling at build time.
  - `PARENTSRC = ../msvcrt` shows this target reuses/shared code patterns from the base `msvcrt` implementation.
  - Version metadata is pinned to VC10-era values (`10,0,30319,0`).
  - `SOURCES` spans CRT domains: startup (`crt_*main`), exception handling (`except_*` per-arch), stdio/filesystem, locale/mbcs/wcs, math, process/thread/time, and C++ support (`cpp.c`, `exception_ptr.c`, `undname.c`).
- **Dependencies**:
  - Static/import deps: `$(MUSL_PE_LIBS)`, `ntdll`.
  - Delay-loaded deps: `advapi32`, `user32`.
- **Integration role**: This is the build orchestration layer that assembles ABI-facing CRT functionality and wires architecture-specific exception/runtime code into one Windows-compatible DLL used by VC++ 2010-linked applications.
- **Risks**:
  - Cross-arch exception files (`except_arm*`, `except_i386`, `except_x86_64`) imply high ABI fragility if any per-arch behavior diverges.
  - Delay-imported DLL usage can defer failures until runtime paths are hit.
- **Study notes**:
  - Correlate each source unit with `msvcr100.spec` exports to identify implemented vs missing APIs.
  - Prioritize startup/exception/object model files for compatibility-critical behavior.

## `sources/gaming/wine/dlls/msvcr100/msvcr100.spec`

- **Purpose**: Complete export/ABI contract for `msvcr100.dll`, mapping decorated VC++ 2010 symbols (C, C++, Concurrency Runtime, EH/RTTI, CRT internals) to Wine implementations, aliases, forwards, or stubs.
- **Important symbols/configuration**:
  - Heavy use of architecture gating: `-arch=arm/i386/win64/win32` with calling-convention specificity (`cdecl`, `thiscall`, `stdcall`, `varargs`).
  - C++ mangled exports for `Concurrency`, `std::exception` family, RTTI/type_info, EH handlers (`__CxxFrameHandler*`, `_CxxThrowException`).
  - Numerous `extern` bindings for CRT globals (`__argc`, `__argv`, `_environ`, `_timezone`, etc.).
  - Explicit aliases/forwards (e.g., mappings to `MSVCRT_*`, `kernel32.GetCurrentThread*`, and many `_...` wrappers).
  - Very large `@ stub` surface indicating declared-but-unimplemented behavior for many APIs.
- **Dependencies**:
  - Implied runtime coupling to `kernel32` and Wine CRT internals via forwarded symbols.
  - Coupled to implementation files listed in `Makefile.in`; spec correctness depends on exact symbol availability/signature parity.
- **Integration role**: Central ABI shim that makes Wine present the expected VC10 CRT symbol table so Windows binaries can link/load and dispatch calls correctly across architectures.
- **Risks**:
  - **Stubbed exports**: load/link may succeed but fail functionally when those paths execute.
  - **ABI mismatch risk**: incorrect calling convention, decoration, or arch signature can cause hard crashes/corruption.
  - **Maintenance risk**: huge manual symbol table is error-prone during updates/refactors.
  - **Behavioral drift**: forwarding to generic `MSVCRT_*` implementations may not always match VC10 semantics.
- **Study notes**:
  - Build a stub inventory by subsystem (`Concurrency`, secure CRT, mbcs, type_info/EH) to estimate real compatibility.
  - Validate high-impact C++ runtime paths first (exceptions, RTTI, new/delete, scheduler/task APIs).
  - Check per-arch parity for the same logical symbol to catch signature/callconv inconsistencies early.

