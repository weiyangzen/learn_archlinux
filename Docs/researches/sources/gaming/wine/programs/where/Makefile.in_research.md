# Research: sources/gaming/wine/programs/where/Makefile.in

Source group: `group-020440-c27a9fe42af3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/where/Makefile.in`
- **Purpose:** Build definition for Wine’s `where` utility (`where.exe`), a console command program.
- **Important configuration/symbols:**
  - `MODULE = where.exe`
  - `IMPORTS = shlwapi` (links Shell Lightweight Utility APIs used by code)
  - `EXTRADLLFLAGS = -mconsole -municode` (console subsystem + Unicode entrypoint)
  - `SOURCES = main.c`
- **Dependencies:** Wine build system conventions (`Makefile.in`), `shlwapi` import.
- **Integration role:** Registers this program as a standalone Wine command under `programs/where`.
- **Risks / notes:** Minimal build surface; behavior risks are in `main.c`, not here.
- **Study notes:** Confirms intent to mirror Windows CLI behavior with Unicode-first implementation.

## `sources/gaming/wine/programs/where/main.c`
- **Purpose:** Implements `where` command behavior: search executables/files across current directory and/or PATH-like lists, print matches, return success/failure code.
- **Important symbols/configuration:**
  - `WINE_DEFAULT_DEBUG_CHANNEL(where)` for Wine debug logging.
  - Globals: `found` (tracks any match), `quiet_mode` (`/Q` suppresses output).
  - `search(...)`:
    - Tries extensions `""`, `.bat`, `.cmd`, `.com`, `.exe`.
    - Uses `FindFirstFileExW`/`FindNextFileW` to enumerate glob matches.
    - Uses `PathCombineW` to print full path.
  - `wmain(...)`:
    - Parses only `/Q`; other `/...` options are rejected (`FIXME`, exit `1`).
    - Supports `searchpaths:pattern` syntax via last `:` split.
    - Falls back to `_wgetenv(L"PATH")` when no explicit prefix.
    - Rejects patterns containing `\ / CR LF` silently.
    - Searches current directory first when paths not explicitly provided.
- **Dependencies:**
  - Win32 APIs: `GetCurrentDirectoryW`, file enumeration APIs.
  - `shlwapi` (`PathCombineW`).
  - Wine debug macros (`ERR`, `FIXME`, `wine_dbgstr_w`).
  - CRT wide-string/token APIs (`wcsdup`, `wcstok`, etc.).
- **Integration role:** User-facing CLI utility in Wine’s program set; emulates core Windows `where` behavior for scripts/tools expecting it.
- **Risks:**
  - `MAX_PATH`-bounded buffers; long paths are rejected (`ERR("Path too long")`), no long-path (`\\?\`) handling.
  - `wcsdup(search_paths)` result is not freed (per-pattern leak in process lifetime).
  - `_wgetenv(L"PATH")` may be `NULL`; current code does not guard before `wcsdup`.
  - Limited option compatibility (`/Q` only).
  - Silent skip for “invalid” patterns may hide user errors.
- **Study notes:**
  - Extension probing treats extension as pattern suffix, so wildcard patterns may expand across each extension pass.
  - Exit codes are conventional: `0` on any hit, `1` on no hit or unsupported options.

