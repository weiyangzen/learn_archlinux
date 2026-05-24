# Research: sources/gaming/wine/dlls/msvcr120/msvcr120.spec

Source group: `group-019164-7570ec8e9b74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcr120/Makefile.in`

- **Purpose**: Build recipe for Wine’s `msvcr120.dll` (MSVC 2013 CRT compatibility layer).
- **Important configuration/symbols**:
  - `MODULE = msvcr120.dll`, `IMPORTLIB = msvcr120`
  - `EXTRADEFS = -D_CRTIMP=` strips/neutralizes CRT import decoration during build.
  - `PARENTSRC = ../msvcrt` indicates shared implementation lineage with Wine’s `msvcrt`.
  - `IMPORTS = $(MUSL_PE_LIBS) ntdll`; `DELAYIMPORTS = advapi32 user32`
  - Version metadata: `12,0,40664,0` and file description string.
  - `SOURCES` spans CRT startup (`crt_*`), exceptions (`except_*` per arch), C/C++ runtime (`cpp.c`, `exception_ptr.c`), libc domains (stdio/string/time/locale/process/thread/math).
- **Dependencies**:
  - Wine build system + parent `msvcrt` source tree.
  - Runtime DLL imports (`ntdll`, delayed `advapi32`/`user32`).
  - Arch-specific exception files (`except_arm*`, `except_i386`, `except_x86_64`).
- **Integration role**:
  - Central build manifest that determines what functionality is exposed in `msvcr120.dll` and which subsystems are compiled for ABI compatibility.
- **Risks**:
  - Source list drift can silently drop required exports/behavior.
  - Arch exception handling is split across files, so parity bugs are easy.
  - Delay-loaded DLL usage can fail late at runtime if code paths are reached unexpectedly.
- **Study notes**:
  - Cross-check this `SOURCES` list against `msvcr120.spec` for export coverage gaps.
  - Track changes near `PARENTSRC` and `except_*` first when debugging ABI regressions.

---

### `sources/gaming/wine/dlls/msvcr120/msvcr120.spec`

- **Purpose**: Export specification (ABI contract) for `msvcr120.dll`: symbol names, calling conventions, arch gates, forwarders, aliases, and stubbed entries.
- **Important symbols/configuration patterns**:
  - Entry types include `cdecl`, `thiscall`, `stdcall`, `varargs`, `extern`, `stub`.
  - Heavy use of `-arch=` filters (`i386`, `win64`, `arm`, etc.) to encode per-ABI mangling/calling convention differences.
  - Large C++ mangled export surface for:
    - `Concurrency` runtime (`SchedulerPolicy`, `Context`, locks, task collection methods, etc.).
    - RTTI/exception infrastructure (`type_info`, `bad_cast`, `bad_typeid`, `exception`, `__Cxx*`, `__ExceptionPtr*`).
    - Operators (`new/delete`, debug variants, `_U/_V` forms).
  - Extensive CRT C API coverage (narrow/wide variants, locale, stdio, memory, math), with many aliases/forwarders to internal helpers (`MSVCRT_*`) or system DLL calls (`kernel32.*`, `ntdll.*`).
  - Many `stub` exports indicate declared-but-unimplemented behavior.
- **Dependencies**:
  - Implementation files listed in `Makefile.in` (especially concurrency/exception/math/runtime pieces).
  - System DLL forward targets (`kernel32`, `ntdll`), plus linked imports from build config.
  - Correct platform name mangling and calling convention handling.
- **Integration role**:
  - Defines what Windows binaries can link/call at runtime; Wine tooling uses it to generate export tables/thunks and preserve MSVC 2013 compatibility expectations.
- **Risks**:
  - `stub` entries may compile/link but fail functionally at runtime in feature-heavy apps.
  - Any signature/calling-convention mismatch can cause stack/register corruption.
  - Manual maintenance of a very large spec is error-prone (duplicate/misaligned aliases, arch omissions).
  - C++ mangled symbol fragility makes cross-compiler/arch parity difficult.
- **Study notes**:
  - For missing-feature bugs: first check if symbol is `stub`, forwarded, or fully implemented.
  - For crash triage: verify exact arch-specific decoration and convention in spec vs implementation.
  - For behavior mismatch: inspect alias targets (`foo -> MSVCRT_foo`) and forwarded system calls before deeper debugging.

