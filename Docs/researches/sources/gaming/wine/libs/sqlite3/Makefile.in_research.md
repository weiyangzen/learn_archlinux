# Research: sources/gaming/wine/libs/sqlite3/Makefile.in

Source group: `group-020187-a557eef4294c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/sqlite3/Makefile.in`

### Purpose
Build recipe fragment for Wine’s bundled `sqlite3` static library. It defines how `sqlite3.c` is compiled and which SQLite/WIN32 feature and calling-convention macros are enabled.

### Important Symbols / Configuration
- `STATICLIB = libsqlite3.a`
  - Produces a static archive, not a shared object.
- `EXTRAINCL = $(SQLITE3_PE_CFLAGS)`
  - Pulls additional include/compiler flags from a higher-level Wine/PE build variable.
- `EXTRADEFS` enables/disables SQLite compile-time options:
  - Feature enables: `SQLITE_ENABLE_RTREE`, `SQLITE_ENABLE_FTS4`, `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_MATH_FUNCTIONS`, `SQLITE_ENABLE_PERCENTILE`.
  - Debug/allocator/time behavior: `SQLITE_DEBUG`, `SQLITE_SYSTEM_MALLOC`, `SQLITE_OMIT_LOCALTIME`.
  - ABI/calling conventions for Windows API interop:
    - `SQLITE_CDECL=__cdecl`
    - `SQLITE_APICALL=__stdcall`
    - `SQLITE_CALLBACK=__stdcall`
    - `SQLITE_SYSAPI=WINAPI`
- `SOURCES = sqlite3.c`
  - Single-file amalgamation build.

### Dependencies
- Direct source dependency: `sqlite3.c` amalgamation.
- Build-variable dependency: `$(SQLITE3_PE_CFLAGS)` from outer build system.
- Implicit dependency on Windows-compatible headers/toolchain semantics for `WINAPI`, `__stdcall`, `__cdecl`.

### Integration Role
- Acts as the Wine-local configuration point for SQLite behavior and ABI compatibility.
- Ensures the embedded SQLite is compiled with Wine’s expected feature set and calling conventions for PE/Win32-facing code.

### Risks / Caveats
- `SQLITE_DEBUG=1` in this config can impact performance and binary behavior versus release-oriented upstream defaults.
- `SQLITE_OMIT_LOCALTIME=1` may change date/time SQL function behavior (no localtime conversion path).
- ABI macro mismatches (`__stdcall`/`__cdecl`) are high-risk if consumers expect different conventions.
- Feature set is fixed at compile time; downstream code may accidentally rely on options not enabled here (or vice versa).

### Study Notes
- Compare this `EXTRADEFS` set with upstream SQLite recommended production flags to understand intentional Wine deviations.
- Trace where `SQLITE3_PE_CFLAGS` is defined to see architecture/toolchain-specific implications.
- Inspect callers in Wine that depend on FTS4/RTREE/metadata to validate why these options are mandatory.

