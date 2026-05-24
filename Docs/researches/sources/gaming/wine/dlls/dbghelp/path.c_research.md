# Research: sources/gaming/wine/dlls/dbghelp/path.c

Source group: `group-018714-4a7cd775b255`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dbghelp/msc.c`

- **Purpose**
  - Core Microsoft debug info loader for Wine `dbghelp`: parses CodeView/COFF records and old-style PDB internals (JG/DS/MSF), builds symbol/type/line data, and exposes unwind/location support for locals.
  - Handles both in-image CodeView (`NB09/NB11`) and external PDB (`NB10/RSDS` path via `pdb_load_debug_info`).

- **Important symbols/configuration**
  - Type system bootstrap: `codeview_init_basic_types()` fills `cv_basic_types[]` (builtins + pointer variants for 32/64/native pointer size).
  - Global module type state: `cv_zmodules[CV_MAX_MODULES]`, `cv_current_module`, `CV_MAX_MODULES` (32).
  - Type parsing engine: `struct codeview_type_parse`, `pdb_init_type_parse()`, `codeview_parse_type_table()` (two-pass load + forward-decl resolution via hash buckets/remap).
  - Symbol parsing: `codeview_snarf()` handles many `S_*` records (globals, locals, thunks, functions, blocks, inline sites, constants, typedefs).
  - Line info parsers:
    - legacy: `codeview_snarf_linetab()`
    - newer subsection model: `codeview_snarf_linetab2()`
  - Local variable range model: `codeview_transform_defrange()` + `pdb_location_compute()` (`loc_cv_local_range` custom location kind).
  - PDB format handling:
    - stream readers: `pdb_jg_read()/pdb_ds_read()/pdb_read_stream()`
    - root/TOC init: `pdb_init()`
    - full ingest: `pdb_process_internal()`
  - Runtime switch: `WINE_DBGHELP_OLD_PDB` forces old reader in `pdb_load_debug_info()`.

- **Dependencies**
  - Internal dbghelp symbol/type APIs (`symt_*`, `source_*`, hash tables, module format vtables) from `dbghelp_private.h`.
  - PDB/CodeView layout structs/macros from `wine/mscvpdb.h`.
  - PE section mapping + OMAP translation (`IMAGE_SECTION_HEADER`, `OMAP`) for RVA->address mapping.
  - Windows file mapping APIs (`CreateFileMapping`, `MapViewOfFile`) and Wine exception guards (`__TRY/__EXCEPT_PAGE_FAULT`).

- **Integration role**
  - Entry points:
    - `pe_load_debug_directory()` for in-module debug directories.
    - `pdb_load_debug_info()` for external PDB loading.
    - `msc_get_file_indexinfo()/pdb_get_file_indexinfo()/dbg_get_file_indexinfo()` for symbol server index metadata.
    - `old_pdb_virtual_unwind()` for FPO-extension-based unwind in old PDB mode.
  - Feeds module-wide debugger capabilities: `SymType`, publics, type info, line info, local variable location evaluation.

- **Risks / limitations**
  - Many explicit `FIXME`/unsupported leaves/symbols (complex numerics, some C++ method/basetype constructs, several `S_*` records).
  - Heavy global mutable state (`cv_current_module`, `cv_zmodules`, `cv_basic_types`) suggests non-reentrant/thread-safety risk.
  - `codeview_map_offset()` uses linear OMAP scan (`FIXME: use binary search`) and can be costly on large maps.
  - Parsing relies on raw pointer walking of untrusted debug blobs; there are checks and fault guards, but malformed data risk remains.
  - Multiple “best effort” fallbacks (forward-decl resolution, unmatched symbol loading) can degrade fidelity silently.

- **Study notes**
  - Read in this order: `pdb_load_debug_info()` -> `old_pdb_process_file()/pdb_process_internal()` -> `pdb_process_types()/codeview_parse_type_table()` -> `codeview_snarf()` -> line parsers.
  - For local variable correctness, focus on `S_LOCAL` + `S_DEFRANGE*` transformation and `pdb_location_compute()`.
  - For inline debug behavior, inspect `codeview_create_inline_site()` and binary annotation decode (`BA_OP_*`).

---

## `sources/gaming/wine/dlls/dbghelp/path.c`

- **Purpose**
  - Path/search utilities for dbghelp: locate executables/debug files/symbol files, enumerate directory trees, translate/normalize paths, and extract symbol index metadata from PE/PDB/DBG files.

- **Important symbols/configuration**
  - Architecture-specific directory mapping: `all_machine_dir[]` (`i386/amd64/arm/arm64` with `-windows`/`-unix` subdirs).
  - Filename/path helpers: `file_nameA()`, `file_name()`, `file_pathW()`, separator helpers.
  - Recursive search core: `do_searchW()` used by `SearchTreeForFile*`, `EnumDirTree*`, and `SymFindFileInPath*`.
  - File matching APIs:
    - `SymMatchFileName/W()` compare from tail, case-insensitive, slash-normalized.
    - `SymFindFileInPath/W()` iterates `;`-separated search roots with callback filtering.
  - Symbol-file selection: `path_find_symbol_file()` + `module_find_cb()`:
    - scores candidates by GUID/timestamp/age via `SymSrvGetFileIndexInfoW()`.
    - supports “best partial match” when `SYMOPT_LOAD_ANYTHING` is set.
  - Wine-specific module search:
    - `search_dll_path()` uses `WINEBUILDDIR` and `WINEDLLDIR%u`, with multi-arch subdir preference.
    - `search_unix_path()` parses `:`-separated Unix paths and converts to DOS paths.
  - Index extraction:
    - `SymSrvGetFileIndexInfo/W()` maps file and tries `pe_get_file_indexinfo` -> `pdb_get_file_indexinfo` -> `dbg_get_file_indexinfo`.

- **Dependencies**
  - `dbghelp_private.h` and `image_private.h` (notably `pe_get_file_indexinfo`).
  - Process/environment helpers (`process_find_by_handle`, `process_getenv`, `process->search_path`).
  - Win32 FS APIs (`SearchPath*`, `FindFirstFile*`, `CreateFile*`, mappings).
  - Conversion helpers (`MultiByteToWideChar`, `WideCharToMultiByte`, `wine_get_dos_file_name`).

- **Integration role**
  - Supplies lookup primitives used by debug loaders (including PDB import resolution path in `msc.c`).
  - Acts as bridge between symbol server index matching and local filesystem traversal.
  - Supports both Windows-style and Unix-hosted Wine layouts.

- **Risks / limitations**
  - Several APIs are stubs (`FindDebugInfoFileEx`, `SymSrvGetFileIndexesW`).
  - Fixed `MAX_PATH` buffers and manual copy/concat patterns can truncate or reject long paths.
  - `do_searchW()` depth-first recursion may be expensive on large trees.
  - Callback semantics differ across APIs and are inverted in adapters (`sffip_cb`, `module_find_cb`), easy to misuse.
  - Matching heuristic in `path_find_symbol_file()` can return partial/unmatched hits under permissive options.

- **Study notes**
  - For symbol resolution behavior, trace: `path_find_symbol_file()` -> `do_searchW()` -> `module_find_cb()` -> `SymSrvGetFileIndexInfoW()`.
  - For Wine build/runtime DLL lookup, inspect `search_dll_path()` with `WINEBUILDDIR` vs `WINEDLLDIR%u` branches.
  - If debugging odd path issues, verify separator normalization and encoding conversions (`A/W` wrappers).

