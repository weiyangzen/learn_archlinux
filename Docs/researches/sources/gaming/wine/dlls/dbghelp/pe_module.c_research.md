# Research: sources/gaming/wine/dlls/dbghelp/pe_module.c

Source group: `group-018716-f4e0f3fcbbb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dbghelp/pe_module.c`
- **Purpose:** PE-image backend for `dbghelp`: maps/unmaps PE files/sections, loads module metadata, and drives PE debug info discovery (PDB/DBG/DWARF/STABS/COFF/exports).
- **Important symbols/config:** `pe_map_full`/`pe_unmap_full` refcounted full-file mapping, `PE_FROM_OPTHDR` (32/64 optional-header access), `pe_map_file`, `pe_load_debug_info`, `pe_load_native_module`, `ImageDirectoryEntryToDataEx`, `pe_has_buildid_debug`.
- **Dependencies:** Win32 image/memory APIs (`CreateFileMappingW`, `MapViewOfFile`, `RtlImageNtHeader`, `RtlImageRvaToVa`), symbol-server APIs (`SymSrvGetFileIndexInfoW`), backends (`pdb_load_debug_info`, `dwarf2_parse`, `stabs_parse`, `pe_load_debug_directory`), module/image helpers (`module_new`, `image_unmap_file`, `path_find_symbol_file`).
- **Integration role:** Implements the PE `image_file_map_ops` and module-format lifecycle used by higher-level symbol lookup and line mapping code.
- **Risks/limitations:** Several `FIXME` paths (virtual section size > raw size unsupported; aggressive full-file mapping; “ugly” string-table copy). Refcount/map lifetime must stay balanced across many call paths. Fallback logic sets `SymType` in non-obvious ways (export path then `SymNone`), which is easy to misread.
- **Study notes:** Start from `pe_load_debug_info` (format-selection order), then trace `pe_map_file` structure initialization and `pe_load_native_module` creation/linking into `module->format_info[DFI_PE]`.

## `sources/gaming/wine/dlls/dbghelp/source.c`
- **Purpose:** Stores/deduplicates source file paths per module and exposes source enumeration APIs.
- **Important symbols/config:** `source_new`, `source_get`, `source_build_path`, RB-tree lookup via `source_rb_compare`/`source_find`, `SymEnumSourceFilesW/A`.
- **Dependencies:** Module/process lookup (`process_find_by_handle`, `module_find_by_addr/name`, `module_get_debug`), module-format callbacks (`enumerate_sources`), charset conversion (`MultiByteToWideChar`, `WideCharToMultiByte`).
- **Integration role:** Common source-path storage consumed by line info features and fallback source-file enumeration when backend-specific enumerate hook is absent.
- **Risks/limitations:** Uses global `rb_module` for RB compare callback (not reentrant/thread-safe). `source_new` appears to leak path memory from `source_build_path` (`tmp` is freed but never assigned). Several APIs remain stubs (`SymEnumSourceLines*`, `SymGetSourceFileToken*`).
- **Study notes:** Verify dedupe behavior through `module->sources_offsets_tree`, then inspect how `SymEnumSourceFilesW` resolves module-qualified masks (`module!mask`).

## `sources/gaming/wine/dlls/dbghelp/stabs.c`
- **Purpose:** Full STABS debug parser that builds types, symbols, functions, blocks, and line tables from STABS records.
- **Important symbols/config:** STABS constants (`N_*`), parser core (`stabs_parse`), typedef/type parser (`stabs_parse_typedef`, `stabs_pts_read_type_def` and helpers), deferred object queues (`pending_list`), include tracking (`include_defs`, include stack), `stabs_finalize_function`.
- **Dependencies:** Symbol-construction layer (`symt_new_*`, `symt_add_func_local`, `symt_add_func_line`, `symt_add_udt_element`), source registry (`source_new`, `source_get`), options (`SYMOPT_LOAD_LINES`), CPU/frame conventions (`module->cpu->frame_regno`).
- **Integration role:** One debug-format backend feeding Wine’s unified symbol model; sets module flags (`SymDia`, line/global/type/source/public availability) when successful.
- **Risks/limitations:** Heavy global/static mutable state (`include_defs`, `cu_vector`, `stabs_basic`) makes parser non-reentrant. Large grammar surface with many `FIXME`/error exits; malformed STABS can partially populate state before failure. Some architecture-specific register mapping is hardcoded.
- **Study notes:** Read `stabs_parse` event loop first (`N_SO`, `N_FUN`, `N_SLINE`, locals), then deep-dive `stabs_pts_read_type_def` for type-grammar handling and forward-reference mechanics.

## `sources/gaming/wine/dlls/dbghelp/stack.c`
- **Purpose:** Public stack-walk entrypoints (`StackWalk`, `StackWalk64`, `StackWalkEx`) plus shared adapters for memory reads/address translation/module/function-table callbacks.
- **Important symbols/config:** `cpu_stack_walk` wiring (`sw_read_mem`, `sw_xlat_addr`, `sw_table_access`, `sw_module_base`), `addr_to_linear`, `StackWalkEx` inline-frame behavior (`InlineFrameContext`, `SymAddrIncludeInlineTrace`), strict `StackFrameSize`/flags checks.
- **Dependencies:** CPU backend abstraction (`cpu_find`, `cpu->stack_walk`), process memory APIs (`ReadProcessMemory`, `GetThreadSelectorEntry`), symbol APIs (`SymFunctionTableAccess64`, `SymGetModuleBase64`, inline helpers).
- **Integration role:** Thin orchestration layer that normalizes callback contracts and delegates unwind logic to per-CPU backend.
- **Risks/limitations:** 16-bit/segmented modes are partial and `FIXME`-heavy. `StackWalkEx` currently rejects nonzero flags. Function-entry callback registration APIs are stubs.
- **Study notes:** Compare `StackWalk64` vs `StackWalkEx` to understand inline-frame stepping semantics separate from physical frame unwinding.

## `sources/gaming/wine/dlls/dbghelp/storage.c`
- **Purpose:** Core internal containers: pool allocator, growable vector, sparse array, and hash table used across dbghelp symbol data structures.
- **Important symbols/config:** `pool_*`, `vector_init/add/at`, `sparse_array_*` (`key2index` + `elements` dual-vector design), `hash_table_add`/`hash_table_iter_*`, `hash_table_hash`.
- **Dependencies:** Win32 heap APIs and module pool ownership model.
- **Integration role:** Foundation utilities for symbol tables, child lists, and type/symbol indexing across the whole dbghelp implementation.
- **Risks/limitations:** `vector_add` has mode transition complexity (contiguous -> bucketed at 1024 when `shift==0`), easy to break with refactors. `sparse_array_add` insertion is O(n) due to element shifting. Hash table has fixed bucket count (no runtime rehash).
- **Study notes:** Understand vector’s `shift` semantics first; many higher-level structures depend on stable element addresses returned by these containers.

## `sources/gaming/wine/dlls/dbghelp/symbol.c`
- **Purpose:** Central symbol model and public symbol APIs: create/index/sort/lookup/enumerate symbols; line lookup; wildcard matching; inline-context queries.
- **Important symbols/config:** Symbol creation (`symt_new_*` family), index mapping (`symt_symref_to_index`, `symt_index_to_symref`, `BASE_CUSTOM_SYMT`), address sort/lookup (`resort_symbols`, `symt_find_nearest_internal`), API frontends (`SymFromAddr`, `SymFromName`, `SymEnumSymbols*`, `SymSearch*`, line APIs), inline helpers (`symt_find_inlined_site`, `SymAddrIncludeInlineTrace`).
- **Dependencies:** Module/process resolution, backend vtable hooks (`lookup_by_name/address`, `enumerate_symbols`, `get_line_from_address`, etc.), storage primitives, undecorator (`__unDName`), conversion APIs.
- **Integration role:** Glue between backend-produced debug data and Win32 dbghelp API surface; fallbacks from backend hooks to generic in-memory structures.
- **Risks/limitations:** Multiple stubs/semi-stubs (`SymGetSymNext/Prev*`, `SymGetLineFromName*`, home-directory APIs; partial `SymQueryInlineTrace`). Uses static mutable state in critical paths (`recursive` in `symt_find_nearest`, static temp buffers in `resort_symbols`) which is not thread-safe. Several call sites assume successful symbol lookup and may be fragile if nulls propagate.
- **Study notes:** Start with `sym_enum` (module/local/global search behavior), then `symt_fill_sym_info*` (how internal symbol kinds map to `SYMBOL_INFO` flags/fields), then line-resolution functions (`get_line_from_addr`, prev/next traversal).

