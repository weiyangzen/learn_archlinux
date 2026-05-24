# Research: sources/gaming/wine/dlls/dbghelp/tests/Makefile.in

Source group: `group-018718-90301af54e6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dbghelp/tests/Makefile.in`
- **Purpose:** Defines the Wine test module build for `dbghelp` tests.
- **Important configuration:** `TESTDLL = dbghelp.dll`, `IMPORTS = dbghelp user32`, and `SOURCES` includes `dbghelp.c`, `minidump.c`, `path.c`.
- **Dependencies:** Links against `dbghelp` API surface under test and `user32` for window/process visibility logic used in tests.
- **Integration role:** Entry point that wires all three test translation units into the `dlls/dbghelp/tests` suite.
- **Risks/notes:** Minimal logic here; test coverage scope is controlled entirely by included source files.

## `sources/gaming/wine/dlls/dbghelp/tests/dbghelp.c`
- **Purpose:** Large conformance/regression suite for core `dbghelp` symbol and module APIs, including stack walking, module lifecycle, cross-bitness enumeration, and refresh behavior.
- **Important symbols/configuration:** `test_stack_walk()`, `test_search_path()`, `test_modules()`, `test_modules_overlap()`, `test_loaded_modules()`, `test_live_modules()`, `test_refresh_modules()`, `test_function_tables()`; wrappers `wrapper_EnumerateLoadedModulesW64()` / `wrapper_SymRefreshModuleList()` retry transient Windows 11 failures; `SYMOPT_INCLUDE_32BIT_MODULES` toggled in multiple scenarios.
- **Dependencies:** Win32 process/thread/debug APIs (`CreateProcess`, `WaitForDebugEvent`, `ReadProcessMemory`, `IsWow64Process*`), PE parsing helpers (`RtlImageNtHeader`), `psapi` path/mapping helpers, and Wine test macros (`ok`, `broken`, `todo_wine`).
- **Integration role:** Validates Wine’s `dbghelp` behavior against native quirks, especially mixed 32/64-bit and WOW64 semantics, module overlap handling, and module enumeration consistency across APIs.
- **Key behavioral assertions:** `SymSetSearchPath` environment resolution order, `StackWalk64` frame progression and symbol resolution, `SymLoadModuleEx` overlap/error semantics, symbol persistence after overlaps, and non-removal behavior after `SymRefreshModuleList`.
- **Risks:** Highly platform-sensitive and timing-sensitive; many branches depend on Windows version/Wine mode, undocumented behavior, and hardcoded internals (e.g., Wine old WOW64 detection via PEB offset `0x460`), so flakes/regressions can appear from OS/runtime drift.
- **Study notes:** Use this file as the canonical map of expected edge-case behavior for module enumeration/loading and WOW64 differences; retry wrappers and `broken()/todo_wine` markers indicate known compatibility fault lines.

## `sources/gaming/wine/dlls/dbghelp/tests/minidump.c`
- **Purpose:** Tests `MiniDumpWriteDump` content correctness, stream presence by dump flags, callback contract behavior, and exception-stream fidelity.
- **Important symbols/configuration:** `minidump_write()`, `test_minidump_contents()`, `test_current_process()`, `test_callback()`, `test_exception()`; stream masks (`BASIC_STREAM_MASK`, TODO/broken masks), optional thread-name coverage via `SetThreadDescription`.
- **Dependencies:** `dbghelp` minidump APIs (`MiniDumpWriteDump`, `MiniDumpReadDumpStream`), debug/event APIs for child-process exception capture, PE runtime helpers (`RtlImageNtHeader`, `RtlImageDirectoryEntryToData`) for memory classification, intrinsics (`__popcnt`).
- **Integration role:** Confirms Wine/minidump implementation produces expected stream directories and metadata, and preserves callback/exception semantics close to Windows.
- **Key behavioral assertions:** Thread/module/memory streams are present as expected per `MINIDUMP_TYPE`; callback types and write flags match mode; exception record fields, thread context, and parameter propagation are preserved.
- **Risks:** Version-dependent stream availability (older `dbghelp`), architecture-conditional checks (notably unwind info), and event timing for debugged child exceptions can affect reproducibility.
- **Study notes:** The memory walker and `memory_description` logic are useful for understanding why a memory range appears in dump output (stack vs section vs PE directory vs unwind record).

## `sources/gaming/wine/dlls/dbghelp/tests/path.c`
- **Purpose:** Synthetic-file testbed for symbol indexing/path resolution: `SymSrvGetFileIndexInfoW`, `SymFindFileInPathW`, and `SymLoadModuleExW` symbol-file selection behavior.
- **Important symbols/configuration:** PE/PDB/DBG generators (`create_test_dll`, `create_test_pdb_ds`, `create_test_dbg`), blob builders for CodeView/MISC debug records (`make_pdb_jg_blob`, `make_pdb_ds_blob`, `make_dbg_blob`), and matrix tests `test_srvgetindexes_*`, `test_find_in_path_*`, `test_load_modules_path()`, `test_load_modules_details()`.
- **Dependencies:** Internal Wine/MS PDB structures (`wine/mscvpdb.h`) plus Windows image/debug structures; extensive temp-file and directory orchestration.
- **Integration role:** Exercises `dbghelp` symbol server/path heuristics without external symbol servers by generating controlled binaries and metadata permutations.
- **Key behavioral assertions:** How guid/age/sig/timestamp/stripped flags are extracted; directory search order and callback invocation count in `SymFindFileInPathW`; `SYMOPT_LOAD_ANYTHING`, `SYMOPT_DEFERRED_LOADS`, `SLMFLAG_NO_SYMBOLS` effects on module symbol type and mismatch flags.
- **Risks:** Synthetic format builders rely on precise low-level layout assumptions; small struct/layout changes or parser strictness differences can break many cases. Temp-dir reuse (`dh.tmp`) can interfere if cleanup fails.
- **Study notes:** This file is a strong reference for expected precedence and mismatch semantics between module debug records and discovered PDB/DBG artifacts, including full/partial/unmatched matching outcomes.

