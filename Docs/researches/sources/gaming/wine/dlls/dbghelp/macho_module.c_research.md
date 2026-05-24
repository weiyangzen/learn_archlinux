# Research: sources/gaming/wine/dlls/dbghelp/macho_module.c

Source group: `group-018713-440619593a47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/dbghelp/macho_module.c`

- **Purpose:** Mach-O backend for `dbghelp`: maps Mach-O images, enumerates load commands/sections, locates dSYM companions, parses DWARF/STABS symbols, and synchronizes live Mach-O module state with Wine’s module list.
- **Important symbols/configuration:**
  - Mach-O constants (`MACHO_MH_MAGIC_*`, `MACHO_LC_*`, CPU/filetype constants, shared-cache flag `MACHO_DYLD_IN_SHARED_CACHE`).
  - Core structs: `macho_module_info`, `macho_info`, `macho_debug_info`, 32/64-bit dyld info structs/unions.
  - File-map ops vtable: `macho_file_map_ops` (`map_section`, `find_section`, RVA/size helpers, unmap).
  - Loader ops export: `macho_loader_ops` (`synchronize_module_list`, `load_module`, `load_debug_info`, `enum_modules`, `fetch_file_info`).
- **Key flow:**
  - `macho_map_file()` validates fat/non-fat Mach-O, selects target arch, parses commands, builds section table, captures UUID.
  - `macho_load_debug_info()` loads DWARF first (optionally from matched dSYM), then STABS via `LC_SYMTAB`, reconciles symbols in `macho_finish_stabs()`.
  - Live process enumeration uses dyld image arrays from target memory (`macho_enum_modules_internal()`), then sync/load paths (`macho_synchronize_module_list()`, `macho_load_module()`).
- **Dependencies:**
  - Internal dbghelp/image layers (`dbghelp_private.h`, `image_private.h`, symbol/table/pool APIs, `dwarf2_parse`, `stabs_parse`).
  - Win32/NT APIs (`CreateFileMappingW`, `MapViewOfFile`, `ReadFile`, `DeviceIoControl`, mountmgr ioctl).
  - Process-memory helpers (`read_process_memory`, env/path helpers, loader/module helpers from `module.c`).
- **Integration role:** Provides the Mach-O implementation behind generic loader abstractions used by module management and minidump host-module capture.
- **Risks/edge cases:**
  - `macho_unmap_file()` loop uses `ifm` members inside a `cursor` traversal; this can skip proper cleanup for chained `dsym` maps.
  - `try_dsym()` logs `dsym_ifm.u.macho.uuid->uuid` on mismatch path without guarding null UUID.
  - Shared-cache split segments intentionally drop non-`__TEXT` segments, reducing section coverage.
  - Path construction for dSYM uses `dsym_subpath` literal with a leading `'`, worth verification for portability/path correctness.
- **Study notes:**
  - Start with `macho_read_wine_loader_dbg_info()` and `macho_loader_ops` to understand entry points.
  - Then trace `macho_search_and_load_file()` and `macho_load_debug_info()` for symbol acquisition order and fallback behavior.

---

### FILE: `sources/gaming/wine/dlls/dbghelp/minidump.c`

- **Purpose:** Implements minidump writing/reading (`MiniDumpWriteDump`, `MiniDumpReadDumpStream`) for Wine dbghelp, including threads, modules, memory, system info, exception stream, and optional full-memory stream.
- **Important symbols/configuration:**
  - Central state: `struct dump_context` (process, modules, threads, memory lists, RVA cursor, callbacks, dump type flags).
  - Stream writers: `dump_system_info`, `dump_threads`, `dump_modules`, `dump_memory_info`, `dump_memory64_info`, `dump_exception_info`, `dump_misc_info`.
  - Dump-type flag gates: `MiniDumpWithFullMemory`, `MiniDumpWithDataSegs`, `MiniDumpWithThreadInfo`, etc.
- **Key flow:**
  - `MiniDumpWriteDump()` prepares context and runs `write_minidump()` (separate thread for self-dump case).
  - `write_minidump()` builds header + directory, emits streams in order, pads unused directory entries.
  - Module discovery combines PE (`EnumerateLoadedModulesW64`) and host loader modules (`process->loader->enum_modules`).
  - Thread capture suspends each thread, grabs context/TEB stack range, and serializes context/stack memory selectively.
- **Dependencies:**
  - NT/system APIs (`NtQuerySystemInformation`, `NtQueryInformationThread`, `VirtualQueryEx`, toolhelp/thread APIs).
  - dbghelp CPU plugin hooks (`dbghelp_current_cpu->fetch_minidump_module/thread`, stack address extraction).
  - Loader abstraction from module layer for host (ELF/Mach-O) module metadata.
- **Integration role:** Produces portable crash artifacts combining Windows-visible and host-native module/memory context for postmortem debugging.
- **Risks/edge cases:**
  - Many `WriteFile`/seek operations do not propagate failure; partial/corrupt dump risk if I/O fails.
  - Uses `THREAD_ALL_ACCESS` and suspend/resume; permissions/races can yield incomplete thread data.
  - Full-memory (`Memory64`) can be very large; no throttling/compression here.
  - Thread-name stream reserves space for all threads, may waste space when few names exist.
- **Study notes:**
  - Read `write_minidump()` first for stream ordering and RVA accounting.
  - Then inspect `dump_threads()` + `minidump_add_memory_block()` interaction to understand deferred stack-memory placement.

---

### FILE: `sources/gaming/wine/dlls/dbghelp/module.c`

- **Purpose:** Core module lifecycle and lookup layer for dbghelp: create/remove modules, load symbols (PE/native loader backends), enumerate modules, resolve debug containers/alternate debug files, expose Sym* APIs.
- **Important symbols/configuration:**
  - Module naming/normalization helpers (`module_fill_module`, `module_set_module`, `module_is_wine_host`, `S_WineLoaderW`).
  - Loader abstraction defaults: `no_loader_ops`, `empty_loader_ops`.
  - Public APIs: `SymLoadModuleExW`, `SymUnloadModule64`, `SymEnumerateModulesW64`, `SymGetModuleInfoW64`, `SymRefreshModuleList`, `SymFunctionTableAccess64`.
  - Alternate debug discovery: `.note.gnu.build-id`, `.gnu_debuglink`, `.gnu_debugaltlink` via `image_check_alternate()` and related helpers.
- **Key flow:**
  - `module_new()` allocates/inits symbol/type tables, process linkage, module metadata.
  - `SymLoadModuleExW()` attempts PE load, syncs container modules, falls back to loader-specific ELF/Mach-O load.
  - `module_get_debug()` resolves container relationship and forces deferred symbol loading.
  - `module_refresh_list()` merges loader-based sync + toolhelp PE enumeration.
- **Dependencies:**
  - Process/module infrastructure (`process_find_by_handle`, loader ops, symbol/type hash/pool/vector APIs).
  - PE/ELF/Mach-O mapping backends (`pe_*`, `elf_*`, loader callbacks).
  - Windows APIs for snapshot enumeration and path/string conversions.
- **Integration role:** Acts as the control plane connecting dbghelp public API calls to format-specific loaders/symbol parsers (PE, ELF, Mach-O), including cross-format container logic for Wine builtins.
- **Risks/edge cases:**
  - `module_reset_debug_info()` destroys `ht_symbols` twice (likely copy/paste defect), and leaves structures in partially reset state patterns.
  - Module overlap resolution in `SymLoadModuleExW()` may remove existing modules; correctness depends on address quality from caller/loader.
  - Container detection for builtins is heuristic (`*.dll.so`-style naming), explicitly marked incomplete for unixlib.
- **Study notes:**
  - For call-graph orientation: start `SymLoadModuleExW()` → loader ops (`load_module`/`synchronize_module_list`) → format-specific files.
  - For symbol behavior: trace `module_load_debug()` and deferred-load option handling (`SYMOPT_DEFERRED_LOADS`).

