# Research: sources/gaming/wine/dlls/dbghelp/dbghelp_private.h

Source group: `group-018711-84dc2ca2adf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dbghelp/Makefile.in`
- Purpose: Build definition for Wine’s `dbghelp.dll` (image/symbol/debug helper implementation).
- Important symbols/configuration: `MODULE=dbghelp.dll`, `IMPORTLIB=dbghelp`, `EXTRADEFS=-D_IMAGEHLP_SOURCE_`, version metadata (`6,1,7601,17514`), and source list spanning symbol formats (COFF/PDB/DWARF/STABS), module formats (PE/ELF/Mach-O), stack/minidump/type handling.
- Dependencies: `kernelbase`, zlib via `$(ZLIB_PE_LIBS)` and `$(ZLIB_PE_CFLAGS)`.
- Integration role: Declares the compilation unit boundary and links all backend/front-end symbol pipelines into one DLL.
- Risks: Build/runtime feature drift if source list and exported ABI evolve out of sync; zlib flags/libs are required for some debug data paths.
- Study notes: Use this file as the entry index for tracing feature ownership by source filename.

## `sources/gaming/wine/dlls/dbghelp/coff.c`
- Purpose: Parse COFF debug symbol/line info and convert it into Wine internal symbol model (`symt_*`).
- Important symbols/configuration: `coff_process_info()`, `struct CoffFile`, `struct CoffFileSet`, helper allocators `coff_add_file()` / `coff_add_symbol()`, name resolver `coff_get_name()`.
- Dependencies: `msc_debug_info`, PE/COFF structs (`IMAGE_SYMBOL`, `IMAGE_LINENUMBER`), symbol constructors (`symt_new_function`, `symt_new_global_variable`, `symt_add_func_line`), options via `SymGetOptions() & SYMOPT_LOAD_LINES`.
- Integration role: One ingest backend in dbghelp’s multi-format pipeline; sets module flags (`SymType=SymCoff`, line/global/public availability booleans).
- Risks: Multiple `FIXME` fields (function size/type), simplistic file-section mapping heuristics, manual heap growth without explicit OOM handling branches, special-case assumptions (`SectionNumber == 1`), and potential line/function association fragility.
- Study notes: Follow control flow by storage class branches (`FILE`, `STATIC`, `EXTERNAL`) to understand how COFF entities map to compilands/functions/data.

## `sources/gaming/wine/dlls/dbghelp/cpu_arm.c`
- Purpose: ARM (32-bit) CPU backend for address extraction, stack walking, register mapping, and minidump thread memory window support.
- Important symbols/configuration: `cpu_arm` vtable instance; `arm_get_addr`, `arm_stack_walk`, `arm_map_dwarf_register`, `arm_fetch_context_reg`, `arm_fetch_regname`.
- Dependencies: generic stack-walk callbacks (`dwarf2_virtual_unwind`), dbghelp core CPU interface (`struct cpu`), ARM `CONTEXT` layout.
- Integration role: Plugged via `dbghelp_current_cpu`/`cpu_find()` and used by stack walking, symbol location evaluation, and dump collection.
- Risks: Non-ARM builds return limited behavior (`#ifdef __arm__`), fallback unwind is LR-based and can be inaccurate, unknown register mappings log `FIXME`, module minidump extension is stubbed (`FALSE`).
- Study notes: `frame->Reserved[]` encodes walker mode/counter; this pattern repeats across other CPU backends.

## `sources/gaming/wine/dlls/dbghelp/cpu_arm64.c`
- Purpose: ARM64 CPU backend parallel to ARM32 with 64-bit register set and unwind flow.
- Important symbols/configuration: `cpu_arm64`; `arm64_stack_walk`, `arm64_map_dwarf_register`, `arm64_fetch_context_reg`, SIMD mapping (`Q0..Q31`).
- Dependencies: same core stack/dump abstractions; uses `dwarf2_virtual_unwind`.
- Integration role: Architecture-specific implementation for StackWalk/minidump/context access on ARM64 targets.
- Risks: Similar fallback limitations to ARM; many unknown-reg paths are `FIXME`; module minidump path unimplemented.
- Study notes: Compare with `cpu_arm.c` to see intentional structural symmetry; differences are mostly register numbering and frame register (`Fp`).

## `sources/gaming/wine/dlls/dbghelp/cpu_i386.c`
- Purpose: i386 backend with complex 32-bit/16-bit mixed stack walking (including WOW and selector-mode handling).
- Important symbols/configuration: `cpu_i386`; `i386_stack_walk`; `fetch_next_frame32`; mode machine `stm_32bit/stm_16bit`; selector logic `get_selector_type`, `i386_build_addr`.
- Dependencies: DWARF + PDB unwind helpers (`dwarf2_virtual_unwind`, `pdb_virtual_unwind`, `old_pdb_virtual_unwind`), memory access shims (`sw_read_mem`, `sw_xlat_addr`), TEB probing via `NtQueryInformationThread`.
- Integration role: Most compatibility-heavy walker, supporting legacy 16:16 transitions and standard 32-bit EBP-frame fallback.
- Risks: High complexity and many heuristics (stack-switch detection, far-call inference, parameter assumptions), architecture-conditional behavior, silent partial degradation when target isn’t live-attached.
- Study notes: Read in phases: init state, 16/32 switch handling, per-mode unwind, return/params fill, then function-table lookup.

## `sources/gaming/wine/dlls/dbghelp/cpu_x86_64.c`
- Purpose: x86_64 backend with PE unwind metadata interpreter (`RUNTIME_FUNCTION`/`UNWIND_INFO`) plus DWARF/default fallback.
- Important symbols/configuration: `cpu_x86_64`; unwind opcode enums (`UWOP_*`); `interpret_function_table_entry`, `is_inside_epilog`, `interpret_epilog`, `x86_64_find_runtime_function`.
- Dependencies: PE exception directory readers (`pe_map_directory`, `pe_lock_region_from_rva`), stack helpers (`sw_*`), DWARF unwind (`dwarf2_virtual_unwind`), CONTEXT register accessors.
- Integration role: Primary 64-bit Windows-style unwinder, bridging PE exception tables with dbghelp’s generic StackWalk pipeline.
- Risks: Instruction-pattern epilog parsing can miss uncommon compiler codegen; many error paths rely on memory-read success; chained unwind/function table handling is subtle and easy to regress.
- Study notes: Focus first on `fetch_next_frame()` decision tree: PE runtime function -> DWARF -> default stack pop.

## `sources/gaming/wine/dlls/dbghelp/dbghelp.c`
- Purpose: Core process/session management and public API glue for symbol engine lifecycle, options, callbacks, scope, and search paths.
- Important symbols/configuration: globals `dbghelp_options`, extended options booleans, `process_first`; lifecycle APIs `SymInitialize*`, `SymCleanup`; callback registration and adaptation (`sym_register_cb`, `pcs_callback`).
- Dependencies: module subsystem (`module_*`), loader backends (`elf_read_wine_loader_dbg_info`, `macho_read_wine_loader_dbg_info`), CPU registry (`cpu_i386`, `cpu_x86_64`, `cpu_arm`, `cpu_arm64`), Win32 process/PEB APIs.
- Integration role: Central coordinator binding exported APIs to internal process/module/symbol machinery; owns per-process context and loader synchronization strategy.
- Risks: Global mutable state and per-process linked list imply thread-safety sensitivity; live-target heuristics in `check_live_target()` are architecture/WOW nuanced; many TODO/FIXME indicate behavioral gaps vs native.
- Study notes: For onboarding, trace `SymInitializeW()` end-to-end, then `check_live_target()` to understand host/child bitness and environment/module discovery.

## `sources/gaming/wine/dlls/dbghelp/dbghelp.spec`
- Purpose: Export table contract for dbghelp/imagehlp APIs (including aliases, arch-specific entries, and stubs).
- Important symbols/configuration: `@ stdcall` declarations, `-arch=win32/win64` variants, aliases to `*64` names, many `@ stub` unimplemented APIs, Wine extension export `wine_get_module_information`.
- Dependencies: Must match implemented C entry points and calling conventions.
- Integration role: ABI surface definition consumed by Wine loader and clients expecting Windows dbghelp signatures.
- Risks: Spec/implementation mismatches can break runtime linking; large stub surface means partial compatibility and potential caller surprises.
- Study notes: Use this as authoritative “what is exposed” map before diving into implementation files.

## `sources/gaming/wine/dlls/dbghelp/dbghelp_private.h`
- Purpose: Internal architecture header defining core data models, interfaces, and cross-file contracts for dbghelp.
- Important symbols/configuration: symbol/type model (`struct symt*` family), process/module abstractions (`struct process`, `struct module`, `struct module_format_vtable`), CPU abstraction (`struct cpu`), stack-walk/minidump contexts, inline-context encoding macros (`IFC_*`).
- Dependencies: Win32/COM/dbghelp headers, Wine utility containers (`list`, `rbtree`), CV constants.
- Integration role: Backbone contract unifying all parsers/backends (COFF/PDB/DWARF/PE/ELF/Mach-O), symbol queries, and stack walking across source files.
- Risks: Large shared mutable structs increase coupling; pointer-based `symref_t` convention is efficient but fragile if misused; many backend hooks are optional and require careful null-method iteration.
- Study notes: Learn this file first for terminology and object graph; then map each `.c` file to the structs/vtables it implements or consumes.

