# Research: sources/gaming/wine/dlls/msvcrt/tests/Makefile.in

Source group: `group-019182-6ffae179dce0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt/tests/Makefile.in`
- **Purpose:** Declares the Wine test DLL target for `msvcrt` and lists all C test sources compiled into the test module.
- **Important symbols/config:** `TESTDLL = msvcrt.dll`, `IMPORTS = advapi32`, and `SOURCES` list (`cpp.c`, `data.c`, `dir.c`, `environ.c`, `file.c`, etc.).
- **Dependencies:** Wine test build system + `advapi32` runtime import.
- **Integration role:** Build manifest that defines test coverage scope for `dlls/msvcrt/tests`.
- **Risks:** If a file is omitted or misordered here, tests silently disappear from CI coverage.
- **Study notes:** Cross-check this list against new runtime areas (safe CRT, Unicode I/O, locale) to ensure future tests are wired in.

## `sources/gaming/wine/dlls/msvcrt/tests/cpp.c`
- **Purpose:** Verifies MSVCRT C++ runtime ABI behavior: exception classes, RTTI, dynamic cast helpers, and symbol demangling.
- **Important symbols/config:** Dynamic `GetProcAddress` binding in `InitFunctionPtrs`; architecture-dependent mangled names and calling conventions; `call_thiscall` thunk for i386; tests for `exception`, `bad_typeid`, `bad_cast`, `__non_rtti_object`, `type_info`, `__RTtypeid`, `__RTDynamicCast`, `__RTCastToVoid`, `__unDName`.
- **Dependencies:** `msvcrt.dll` exported C++ internals, Win32 memory APIs (`VirtualAlloc`), Wine test macros (`ok`, `todo_wine_if`, `skip`).
- **Integration role:** Acts as ABI compatibility guard for C++ exception/RTTI machinery used by Windows binaries under Wine.
- **Risks:** Highly version/arch-sensitive mangled exports; fragile assumptions on vtable layout and destructor slot indices; intentional native quirks (`todo_wine`, `broken`) can mask regressions if not revalidated.
- **Study notes:** Focus on `InitFunctionPtrs` branches (x64/x86/arm) first; then review `test_rtti` synthetic RTTI structures and `test_demangle` corpus for expected decoder behavior.

## `sources/gaming/wine/dlls/msvcrt/tests/data.c`
- **Purpose:** Tests CRT data/init interfaces: startup globals, `_initterm`, `_get_pgmptr`, `__getmainargs`, and arg/env pointer linkage.
- **Important symbols/config:** Optional pointers `p___p___argc`, `p___p___argv`, `p_initterm`, `p_get_pgmptr`; two-phase test flow where parent spawns child to validate wildcard expansion behavior.
- **Dependencies:** `msvcrt.dll` exports + process/file APIs (`CreateProcessA`, temp path/files, `_mkdir`, `_unlink`).
- **Integration role:** Validates process startup contract consistency between CRT global state and argument parsing behavior.
- **Risks:** Environment-dependent wildcard expansion order (`a` vs `test` ordering is tolerated); legacy OS/version field expectations may diverge on modern hosts.
- **Study notes:** Track parent/child branch in `START_TEST(data)` carefully; many assertions only make sense when invoked with crafted argv.

## `sources/gaming/wine/dlls/msvcrt/tests/dir.c`
- **Purpose:** Exercises directory/path utilities: `_makepath`, `_makepath_s`, `_fullpath`, `_splitpath`, `_searchenv` (+ wide/safe variants).
- **Important symbols/config:** Case tables `makepath_cases` and `makepath_s_cases` encode expected truncation/ERANGE semantics and overlapped-buffer behavior; `init()` resolves safe APIs dynamically.
- **Dependencies:** CRT path/env functions, Win32 codepage conversion (`MultiByteToWideChar`), temp directory and filesystem APIs.
- **Integration role:** Protects pathname composition/parsing semantics and safe-API error handling parity with native MSVCRT.
- **Risks:** Codepage-sensitive assertions (`_splitpath` with CP932 vs CP1252); tests mutate process env var `TEST_PATH`; quoting/semicolon parsing is implementation-fragile.
- **Study notes:** Reuse the case tables as authoritative behavior spec; they contain subtle native-compatible edge behavior for partial writes and null-termination.

## `sources/gaming/wine/dlls/msvcrt/tests/environ.c`
- **Purpose:** Validates ANSI/Unicode environment model, lazy `_wenviron` initialization, mutation APIs, process inheritance, and case-insensitive lookup.
- **Important symbols/config:** Export probes for `__p__environ`, `__p__wenviron`, `__p___initenv`, `__p___winitenv`, `_putenv_s`, `_wputenv_s`, `getenv_s`; helper checks for entry count and wide value lookup.
- **Dependencies:** CRT env APIs, Win32 process creation with explicit Unicode environment block, locale/unicode conversion functions.
- **Integration role:** Ensures Wine’s CRT environment cache and conversion behavior match Windows expectations across ANSI/Wide code paths.
- **Risks:** Pointer-stability expectations in `_environ[]` are subtle and allocator-sensitive; test assumes case-insensitive behavior and specific lazy-init transitions; child-process env tests can fail if launch environment is constrained.
- **Study notes:** Key invariant: `_wenviron` is initially null and materialized only after wide APIs; also note explicit test that `_putenv` does not resync from kernel env wholesale.

## `sources/gaming/wine/dlls/msvcrt/tests/file.c`
- **Purpose:** Comprehensive CRT file/descriptor I/O conformance suite (stream + low-level fd APIs, text/binary/unicode modes, inheritance, pipes, buffering, and internal fd table flags).
- **Important symbols/config:** Internal `ioinfo` mirror and `__pioinfo` access; many targeted tests (`test_readmode`, `test_asciimode`, `test_fopen_s`, `test_setmode`, `test_pipes`, `test_invalid_stdin`, `test_write_flush`, `test_close`, `test__open_osfhandle`, `test_fopen_hints/open_hints`, etc.); dynamic probes for `fopen_s`, `_wfopen_s`, `_get_fmode/_set_fmode`, `_setmaxstdio`.
- **Dependencies:** Broad CRT + Win32 surface (`CreateProcess`, handles, pipes, registry handle misuse cases, `NtQueryInformationFile` for mode hints, locale APIs).
- **Integration role:** Core regression net for MSVCRT compatibility, especially tricky text-mode CRLF/CTRL-Z semantics and fd/handle interoperability required by real Windows apps/toolchains.
- **Risks:** Very high flake/portability surface: locale availability, timing (`Sleep`/thread/child coordination), host std-handle state, undocumented internals (`__pioinfo`, `FILE` struct fields), and native behavioral inconsistencies (`todo_wine` cases).
- **Study notes:** Read in layers: (1) mode translation (text/binary/unicode), (2) fd-handle mapping/inheritance, (3) buffering/flush edge cases. The `START_TEST(file)` dispatcher plus child-mode argv paths are essential for understanding control flow.

