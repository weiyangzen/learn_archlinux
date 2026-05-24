# Research: sources/gaming/wine/dlls/msvcr70/msvcr70.spec

Source group: `group-019167-07ba3795f579`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/dlls/msvcr70/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msvcr70/Makefile.in)
- Purpose: Build definition for Wine’s `msvcr70.dll` module (Microsoft VC++ 2002 CRT compatibility layer).
- Important symbols/configuration: `MODULE = msvcr70.dll`, `IMPORTLIB = msvcr70`, `PARENTSRC = ../msvcrt`, `EXTRADEFS = -D_CRTIMP=`.
- Important symbols/configuration: `IMPORTS = $(MUSL_PE_LIBS) ntdll` plus `DELAYIMPORTS = advapi32 user32` shows hard vs delayed runtime dependencies.
- Important symbols/configuration: `SOURCES` covers CRT startup (`crt_main.c`, `crt_winmain.c`, `crt_wmain.c`), exceptions per-arch (`except_arm*.c`, `except_i386.c`, `except_x86_64.c`), core libc areas (I/O, locale, heap, math, string, time, process, thread).
- Dependencies: Strong coupling to shared implementation in `../msvcrt`; module links against Wine internal CRT/libc shims and `ntdll`.
- Integration role: Acts as an ABI-specific CRT flavor (`msvcr70`) while reusing broad `msvcrt` source base; this is a compatibility surface for apps compiled with VC7.
- Risks: ABI drift if shared `../msvcrt` changes behavior; delayed imports can defer failures to runtime; per-arch exception source split increases chance of architecture-specific regressions.
- Study notes: Track startup/exception files first for compatibility bugs; compare exported symbol coverage in `.spec` against actual implementation files when triaging missing-entry issues.

## [sources/gaming/wine/dlls/msvcr70/msvcr70.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msvcr70/msvcr70.spec)
- Purpose: Export map/ABI contract for `msvcr70.dll`; defines symbol names, calling conventions, arch-specific decorations, aliases/forwards, extern globals, and stubs.
- Important symbols/configuration: Extensive C++ runtime exports (`exception`, `bad_cast`, `bad_typeid`, `type_info`, `__RTDynamicCast`, `__CxxFrameHandler`, `__CxxThrowException`) with `-arch` and calling-convention qualifiers (`cdecl`, `thiscall`, `stdcall`).
- Important symbols/configuration: Large C/POSIX-like CRT surface (`malloc/free`, stdio, string, locale, time, process/thread, wide-char and MBCS APIs), including 32/64-bit time/file variants mapped per arch (`_ftime32/_ftime64`, `_time32/_time64`, etc.).
- Important symbols/configuration: Internal/global state exported via `extern ... MSVCRT__*` aliases (e.g., `_environ`, `_timezone`, `__argc`), plus direct forwards to `kernel32` for some helpers (`__threadid`, `__threadhandle`, `_getdrives`).
- Dependencies: Relies on Wine implementations in CRT source files and on other DLL behavior (`kernel32`, exception machinery); many symbols mirror legacy MSVCRT internals.
- Integration role: Primary compatibility boundary for binary-linked VC7 applications; loader/export resolution depends on exact decorated names and signatures.
- Risks: High ABI fragility from decorated C++ names and per-arch conventions; `stub` entries indicate intentionally unimplemented APIs that may break specific apps; symbol aliasing and private exports (e.g., `atexit` note) can create toolchain conflict edge cases.
- Study notes: For failures, classify by symbol type first (C++ EH/RTTI vs C runtime vs global variable export); prioritize unresolved imports and `stub` hits; verify arch-specific decoration before suspecting functional logic bugs.

