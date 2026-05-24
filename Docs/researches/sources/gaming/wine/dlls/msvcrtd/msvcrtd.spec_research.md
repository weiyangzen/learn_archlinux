# Research: sources/gaming/wine/dlls/msvcrtd/msvcrtd.spec

Source group: `group-019187-ba03e62afbfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrtd/Makefile.in`

- **Purpose**: Build definition for `msvcrtd.dll` (debug CRT flavor) in Wine, reusing most source from `../msvcrt` while adding debug-runtime behavior.
- **Important symbols/configuration**:
  - `EXTRADEFS = -D_CRTIMP= -D_DEBUG=` forces debug-CRT compile mode and symbol visibility behavior.
  - `MODULE = msvcrtd.dll`, `IMPORTLIB = msvcrtd` define output DLL/import lib identity.
  - `PARENTSRC = ../msvcrt` indicates code sharing with base CRT implementation.
  - `IMPORTS = $(MUSL_PE_LIBS) ntdll`, `DELAYIMPORTS = advapi32 user32` control link/runtime dependency model.
  - `SOURCES` spans CRT domains (heap, file, process, exceptions, locale, i/o, math, mbcs/wcs, threading) including per-arch exception files.
- **Dependencies**:
  - Build-time: Wine build system macros/rules plus shared CRT sources.
  - Runtime: `ntdll` always; `advapi32`/`user32` delay-loaded.
- **Integration role**: Central wiring point that decides what code goes into debug CRT and how it links; consistency here determines export coverage promised by `.spec`.
- **Risks**:
  - Source list drift vs `msvcrtd.spec` exports can create missing/incorrect symbols.
  - Arch exception file mismatch can break SEH/C++ exception behavior on specific targets.
  - Delay-imported DLL usage paths may fail late if not guarded.
- **Study notes**:
  - Compare with sibling `msvcrt` makefile to isolate debug-only deltas.
  - Track which listed sources actually implement `_Crt*` and debug heap/report features.

## `sources/gaming/wine/dlls/msvcrtd/debug.c`

- **Purpose**: Minimal implementation of debug CRT control/report APIs and backing globals for compatibility with apps expecting MSVCRTD debug hooks.
- **Important symbols/configuration**:
  - Globals: `_crtAssertBusy = -1`, `_crtBreakAlloc = -1`, `_crtDbgFlag = 0`.
  - State mutators:
    - `_CrtSetBreakAlloc(int)` and `_CrtSetDbgFlag(int)` return old value then set new.
  - Accessor pointers:
    - `__p__crtAssertBusy`, `__p__crtBreakAlloc`, `__p__crtDbgFlag` expose addresses of globals.
  - Stub/no-op behaviors returning neutral values:
    - `_CrtSetDumpClient`, `_CrtSetReportHook` -> `NULL`
    - `_CrtSetReportMode`, `_CrtDbgReport`, `_CrtDumpMemoryLeaks` -> `0`
    - `_CrtCheckMemory` -> `TRUE` unconditionally.
- **Dependencies**:
  - Includes only `msvcrt.h`; no direct OS calls in this file.
  - ABI linkage depends on `.spec` exports for these functions/symbols.
- **Integration role**: Satisfies debug CRT symbol requirements with low-functional placeholders so binaries link/run even without full MS debug diagnostics.
- **Risks**:
  - Silent no-op diagnostics can hide memory/reporting bugs expected by callers.
  - Thread-safety is not explicit for global state updates/readers.
  - Return values may diverge from native edge-case semantics.
- **Study notes**:
  - Verify call sites in other CRT sources that read `_crtDbgFlag`/`_crtBreakAlloc`.
  - Map stubs here to `.spec` entries marked `stub` vs implemented to gauge compatibility gaps.

## `sources/gaming/wine/dlls/msvcrtd/msvcrtd.spec`

- **Purpose**: Export map/ABI contract for `msvcrtd.dll`, including C runtime, C++ runtime/RTTI/exception support, debug CRT APIs, and many architecture-specific symbol forms.
- **Important symbols/configuration**:
  - Large mix of directives: `cdecl`, `stdcall`, `thiscall`, `varargs`, `extern`, `stub`, `-arch=...`, `-ret64`, `-norelay`, aliases (`foo bar` form).
  - C++ decorated exports (`??...`, `?name@class@@...`) for constructors/destructors/operators, `type_info`, exception classes, handlers.
  - Debug CRT exports include `_Crt*` functions and externs `_crtAssertBusy`, `_crtBreakAlloc`, `_crtDbgFlag`.
  - Numerous exports forward/alias to `MSVCRT_*` symbols or kernel32 functions.
  - Explicit per-arch variants (i386/win64/arm) show ABI-surface parity goals across targets.
- **Dependencies**:
  - Relies on implementations across many source files plus forwarded symbols from other Wine CRT components and system DLLs.
  - Tight coupling to calling conventions and name mangling rules.
- **Integration role**: Canonical compatibility surface consumed by Windows binaries; governs loader-visible behavior more than internal source organization.
- **Risks**:
  - Any mismatch between export signature and implementation causes hard ABI failures.
  - `stub` coverage implies functional gaps; some apps may require non-stub semantics.
  - Arch-specific divergence can produce platform-only regressions that are hard to detect.
  - Decorated C++ symbol correctness is brittle (mangling/version/calling-convention sensitivity).
- **Study notes**:
  - Build a symbol matrix: `implemented` vs `stub` vs `forwarded/aliased`.
  - Prioritize auditing `_Crt*`, exception handling, and threading/process APIs for real-world app impact.
  - Cross-check spec entries against `SOURCES` ownership to identify missing implementations quickly.

