# Research: sources/gaming/wine/dlls/ucrtbase/ucrtbase.spec

Source group: `group-019521-9bbe80bf4593`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ucrtbase/Makefile.in`
- **Purpose:** Build recipe for Wine’s `ucrtbase.dll` module and import library.
- **Important symbols/config:**
  - `MODULE = ucrtbase.dll`, `IMPORTLIB = ucrtbase`
  - `EXTRADEFS = -D_CRTIMP=` neutralizes CRT import decoration during build.
  - `IMPORTS = $(MUSL_PE_LIBS) ntdll`, `DELAYIMPORTS = advapi32 user32`
  - `PARENTSRC = ../msvcrt` indicates shared/derived CRT code organization.
  - Version metadata set to Windows-like UCRT product version `10,0,14393,2247`.
  - `SOURCES` spans startup, exception, stdio, locale, heap, process, threading, math, etc., including arch-specific exception files.
- **Dependencies:** Wine build system, musl PE libs, `ntdll` plus delayed `advapi32`/`user32`.
- **Integration role:** Central assembly point for the ucrtbase implementation; ties source units to exported ABI (from `.spec`).
- **Risks:** Export/spec drift vs compiled objects; arch-specific exception path mismatches; delayed imports can fail late at runtime.
- **Study notes:** Cross-check `SOURCES` coverage against `ucrtbase.spec` non-stub exports and startup/teardown wiring.

## `sources/gaming/wine/dlls/ucrtbase/atexit.c`
- **Purpose:** Implements `atexit()` registration/execution for PE build mode.
- **Important symbols/config:**
  - Guarded by `#ifdef __WINE_PE_BUILD`.
  - `static _onexit_table_t atexit_table = { 0 };`
  - `atexit(_PVFV func)` delegates to `_register_onexit_function`.
  - `__wine_exec_atexit()` delegates to `_execute_onexit_table`.
  - `__ASM_SECTION_POINTER(".section .CRT$XTB", __wine_exec_atexit)` places executor in CRT termination section.
- **Dependencies:** `<process.h>` onexit APIs, Win headers, Wine asm helper macros.
- **Integration role:** Hooks process/CRT shutdown so callbacks registered via `atexit()` are invoked in termination sequence.
- **Risks:** Static table lifecycle/thread-safety relies on underlying onexit implementation; behavior differs if non-PE path is used.
- **Study notes:** Follow `_register_onexit_function` and `_execute_onexit_table` implementations to confirm ordering and reentrancy guarantees.

## `sources/gaming/wine/dlls/ucrtbase/printf.c`
- **Purpose:** Provides `_vsnprintf` as a thin wrapper over shared UCRT formatting core.
- **Important symbols/config:**
  - Calls `__stdio_common_vsprintf(...)`.
  - Uses options: `_CRT_INTERNAL_LOCAL_PRINTF_OPTIONS | _CRT_INTERNAL_PRINTF_STANDARD_SNPRINTF_BEHAVIOR`.
  - Passes `locale = NULL` (default locale path).
- **Dependencies:** `corecrt_stdio_config.h` option bits, common stdio engine symbol `__stdio_common_vsprintf`.
- **Integration role:** Keeps `_vsnprintf` semantics aligned with UCRT’s centralized formatter behavior.
- **Risks:** Correct truncation/return semantics depend entirely on `__stdio_common_vsprintf`; wrapper does no extra validation.
- **Study notes:** Compare with `_snprintf`/`_vsnprintf_s` wrappers to map semantic differences (especially error/termination behavior).

## `sources/gaming/wine/dlls/ucrtbase/ucrtbase.spec`
- **Purpose:** ABI contract for `ucrtbase.dll` exports: names, calling conventions, arch gates, forwarding, and stub status.
- **Important symbols/config:**
  - Entry forms like `@ cdecl`, `@ stdcall`, `@ varargs`, `@ stub`, with modifiers `-arch=...`, `-ret64`, `-norelay`.
  - Heavy use of aliases/forwarders (e.g., to `kernel32`, `ntdll`, `MSVCRT_*`, internal symbols).
  - Large `_o_*` compatibility alias surface mapping legacy/decorated names to canonical implementations.
  - Many internal CRT entrypoints exported (`__stdio_common_*`, C++ EH handlers, onexit helpers, locale/env accessors).
  - Numerous `stub` entries mark declared-but-unimplemented APIs.
- **Dependencies:** Wine loader/export machinery; forwarded DLLs (`kernel32`, `ntdll`) and shared CRT/math backends.
- **Integration role:** Defines what applications/import libs can link and call; mediates between implemented code, forwarded APIs, and placeholders.
- **Risks:** Stubbed exports can cause runtime failures for real apps; calling-convention/signature mistakes here are crash-prone; arch-conditional coverage gaps are easy to introduce.
- **Study notes:** Prioritize stub implementation by app telemetry; validate `.spec` signatures against source/prototypes; audit `_o_*` alias consistency and test coverage.

