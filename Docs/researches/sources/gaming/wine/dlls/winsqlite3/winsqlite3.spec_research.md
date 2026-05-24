# Research: sources/gaming/wine/dlls/winsqlite3/winsqlite3.spec

Source group: `group-019796-fb730103b2ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winsqlite3/Makefile.in`
- **Purpose:** Declares Wine build metadata for `winsqlite3.dll` and its import library.
- **Important symbols/config:** `MODULE = winsqlite3.dll`, `IMPORTLIB = winsqlite3`, `IMPORTS = $(SQLITE3_PE_LIBS)`.
- **Dependencies:** Relies on build-system variable `SQLITE3_PE_LIBS` (resolved elsewhere) for required PE import libs.
- **Integration role:** Minimal glue file that registers this DLL with Wine’s build pipeline; actual ABI/source generation is handled by `make_sqlite.py` and generated files.
- **Risks:** If `SQLITE3_PE_LIBS` changes or is missing, link/import resolution can fail even when source compiles.
- **Study notes:** This file is intentionally thin; most behavior is delegated to generated source/spec artifacts.

## `sources/gaming/wine/dlls/winsqlite3/make_sqlite.py`
- **Purpose:** Regenerates Wine’s SQLite integration from upstream amalgamation: produces `libs/sqlite3/sqlite3.c` (ABI/calling-convention fixups) and `dlls/winsqlite3/winsqlite3.spec` (exports/signatures).
- **Important symbols/config:**  
  - `SQLITE_VERSION = "3510100"` (hard-pinned upstream snapshot).  
  - `REPLACE_STRINGS` applies targeted source patches (Windows header casing, SEH guarding, specific warning-prone casts/callback signatures).  
  - `EXPORTS` is the authoritative ordered export list used for spec generation.  
  - `fixup_function()` and `process_node()` perform AST-guided insertion of `SQLITE_APICALL` and cast normalization.
  - Clang args enable SQLite features: RTREE, FTS4, column metadata, math functions, percentile; plus `SQLITE_DEBUG`, `SQLITE_SYSTEM_MALLOC`, `SQLITE_OMIT_LOCALTIME`.
- **Dependencies:** Python stdlib (`pathlib`, `urllib`, `zipfile`), `clang.cindex` bindings, working `clang -target x86_64-pc-windows-gnu`, Wine include paths (`include/msvcrt`, `include`), network access to `sqlite.org`.
- **Integration role:** Core reproducible generator connecting upstream SQLite C/ABI to Wine’s Windows-facing DLL ABI and spec format.
- **Risks:**  
  - Hardcoded download path (`https://sqlite.org/2025/...`) and version pin can break on upstream layout changes.  
  - String-based fixups are brittle if upstream source text shifts.  
  - Generation aborts on any clang diagnostic or unsupported parameter type (`assert(False)`), so toolchain drift can hard-fail.  
  - Global mutable write-offset logic (`last_pos_written`) is fragile if AST/source offsets diverge.
- **Study notes:** Treat outputs as generated artifacts; edits should usually be made in this script, not directly in generated files.

## `sources/gaming/wine/dlls/winsqlite3/winsqlite3.spec`
- **Purpose:** Generated Wine `.spec` export map for `winsqlite3.dll`, defining exported symbols and calling conventions.
- **Important symbols/config:** Uses `@ stdcall`, `@ varargs`, `@ extern`, and `@ stub` entries; includes broad SQLite API surface plus global variables (`sqlite3_version`, `sqlite3_temp_directory`, etc.).
- **Dependencies:** Consumed by Wine’s DLL build/runtime loader machinery; generated directly from `make_sqlite.py` + parsed SQLite declarations.
- **Integration role:** ABI contract layer for Windows applications using `winsqlite3`; determines what is visible and how calls are marshaled.
- **Risks:**  
  - Calling-convention/signature mismatch can cause runtime corruption/crashes.  
  - `@ stub sqlite3_unsupported_selecttrace` signals intentionally unimplemented export; callers may fail if they require behavior.  
  - Manual edits are likely to be overwritten next generation run.
- **Study notes:** Validate this file by diffing against regenerated output for version bumps; confirm new SQLite APIs appear in both `EXPORTS` and spec with correct arg classes.

