# Research: sources/gaming/wine/dlls/dbghelp/image_private.h

Source group: `group-018712-0cc91b7dca85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dbghelp/dwarf.c`

- **Purpose**: Main DWARF2/3/4 parser in Wine `dbghelp` for ELF-backed modules; builds DbgHelp symbol/type/line/function/unwind data from `.debug_*` and `.eh_frame`.
- **Important symbols/configuration**:
  - Core parse state: `dwarf2_parse_module_context_t`, `dwarf2_parse_context_t`, `dwarf2_debug_info_t`, `dwarf2_cuhead_t`.
  - Section model: `enum dwarf2_sections` (`debug`, `string`, `abbrev`, `line`, `ranges`) plus cached `debug_loc`, `debug_frame`, `eh_frame`.
  - CU lifecycle: `UNIT_NOTLOADED/BEINGLOADED/LOADED/LOADED_FAIL`.
  - Runtime knob: env `DBGHELP_DWARF_VERSION` caps accepted DWARF version (default max 4).
  - Location kinds extended with `loc_dwarf2_location_list`, `loc_dwarf2_block`, `loc_dwarf2_frame_cfa`.
- **Key implementation areas**:
  - Binary decoding helpers (`dwarf2_parse_u*`, LEB128 readers, `dwarf2_parse_3264`).
  - Abbrev + DIE loading (`dwarf2_parse_abbrev_set`, `dwarf2_read_one_debug_info`), attribute resolution with spec/origin chasing (`dwarf2_find_attribute`).
  - Type/symbol construction (`dwarf2_parse_*` for base/pointer/typedef/UDT/enum/subprogram/variables).
  - Line table interpreter (`dwarf2_parse_line_numbers`) and source mapping.
  - DWARF expression evaluator for variable locations (`compute_location`) and on-demand location compute callback (`dwarf2_location_compute`).
  - CFA/unwind parsing from CIE/FDE (`dwarf2_get_cie`, `execute_cfa_instructions`, `dwarf2_virtual_unwind`).
  - Compressed debug section support (`.zdebug_*` via zlib).
- **Dependencies**:
  - Internal dbghelp infra: symbol constructors (`symt_*`), vectors/sparse arrays/pools, process memory reads, module/cpu register mapping.
  - `image_private.h` mapping abstraction for ELF/PE sections.
  - `dwarf.h` constants for tags/forms/ops/CFA.
  - `zlib` for compressed DWARF sections.
- **Integration role**:
  - Entry point `dwarf2_parse()` called from ELF loader path (`elf_module.c`), populates `module->format_info[DFI_DWARF]`.
  - Exposes location callback via `module_format_vtable` and unwind API used by stack walking.
  - Cooperates with ELF thunk filtering (`elf_is_in_thunk_area`) to avoid duplicate/thunk function entries.
- **Risks / limitations visible in code**:
  - Many `FIXME` paths: incomplete forms/tags/opcodes/C++ features, limited nested UDT handling, partial DWARF5 support.
  - Multiple “too complex” exits for expressions/CFA, can degrade variable/unwind fidelity.
  - Potential truncation/cropping warnings (32/64 conversions, LEB128 width).
  - Some assumptions are architecture/endian sensitive (bit-field offset adjustment comment, word-size assumptions).
  - Circular CU references are mitigated but fragile (`UNIT_BEINGLOADED` fast-path lookup).
- **Study notes**:
  - Read flow in order: `dwarf2_parse` → `dwarf2_load_CU_module` → `dwarf2_parse_compilation_unit` → `dwarf2_load_one_entry`.
  - For runtime value lookup issues, focus on `dwarf2_compute_location_attr`, `dwarf2_lookup_loclist`, `compute_location`.
  - For unwind/debugger stepping issues, trace `dwarf2_fetch_frame_info` and CFA rule application.

## `sources/gaming/wine/dlls/dbghelp/dwarf.h`

- **Purpose**: DWARF constant catalog used by parser/interpreter code.
- **Important symbols/configuration**:
  - Enumerations: `dwarf_tag_t`, `dwarf_attribute_t`, `dwarf_form_t`, `dwarf_type_t`, `dwarf_operation_t`.
  - Line program constants: `DW_LNS_*`, `DW_LNE_*`.
  - Call-frame constants: `enum dwarf_call_frame_info`, `DW_CIE_ID`, `DW64_CIE_ID`.
  - EH pointer encoding constants: `DW_EH_PE_*`.
  - Inline flags: `DW_INL_*`.
  - Language IDs: `DW_LANG_*` (used for C/C++ type behavior in parser).
- **Dependencies**:
  - Included by `dwarf.c`; relies on Wine basic integer typedefs (`ULONG64`, etc.) from broader headers.
- **Integration role**:
  - Single source of numeric opcode/tag/form mappings that drives parse switch statements and behavior selection.
- **Risks**:
  - Header is broad but parser support is partial; presence of constants does not imply implementation coverage.
  - Mixed DWARF/GNU extension constants increase branch surface; unsupported cases fall into `FIXME`.
- **Study notes**:
  - Keep this open when reading `dwarf.c` switch blocks; it is the decoding map for nearly all parser control flow.

## `sources/gaming/wine/dlls/dbghelp/elf_module.c`

- **Purpose**: ELF module discovery, mapping, symbol-table ingestion, and debug-format loading orchestration (stabs + DWARF).
- **Important symbols/configuration**:
  - Core state: `elf_module_info`, `elf_info`, `elf_thunk_area`, internal `elf_sym(32/64)`.
  - Loader hooks: `elf_loader_ops` (`synchronize`, `load_module`, `load_debug_info`, `enum_modules`, `fetch_file_info`).
  - Section/ELF constants (`ELF_SHT_*`, `ELF_STT_*`, `ELF_DT_DEBUG`, `ELF_AT_SYSINFO_EHDR`).
  - Public-symbol behavior controlled by `dbghelp_options` / `SYMOPT_*` flags.
- **Key implementation areas**:
  - Unified image-file mapping layer for ELF files from disk, handle, or remote process memory.
  - Section lookup/map/unmap and alternate-file traversal.
  - Symtab hashing and lookup (`elf_hash_symtab`, `elf_lookup_symtab`), thunk-area tagging.
  - Debug info load pipeline: stabs parsing, `dwarf2_parse`, fallback/additional public symbols.
  - Runtime module enumeration via `r_debug`/`link_map` and auxv fallback for `[vdso]`.
- **Dependencies**:
  - `image_private.h` mapping API and structs.
  - `dwarf2_parse()` from `dwarf.c`, `stabs_parse()`, symbol constructors (`symt_*`), module/process management.
  - Windows APIs for file mapping and remote memory reads.
- **Integration role**:
  - Front door for ELF debug data in Wine dbghelp; creates `DFI_ELF` format record and triggers `DFI_DWARF` population.
  - Keeps process module list synchronized with target loader state.
- **Risks / limitations**:
  - Path/name matching heuristics can be ambiguous (basename fallback, versioned SONAME cases).
  - Some symbols are intentionally filtered/skipped; may hide data in edge cases.
  - Remote-process reads are failure-prone; many operations depend on consistent target memory layout.
  - Thunk/public symbol synthesis can produce approximate results when richer debug info is absent.
- **Study notes**:
  - Primary call chain: `elf_load_module`/`elf_synchronize_module_list` → `elf_load_debug_info` → `elf_load_debug_info_from_map` → `dwarf2_parse`.
  - For wrong addresses/sizes, inspect `reloc_delta`, `elf_finish_stabs_info`, and symtab lookup matching.

## `sources/gaming/wine/dlls/dbghelp/image.c`

- **Purpose**: Small image-level dbghelp API glue.
- **Important symbols/configuration**:
  - `GetTimestampForLoadedLibrary()` returns PE timestamp via `RtlImageNtHeader`.
  - On non-64-bit builds, `MapDebugInformation` and `UnmapDebugInformation` are explicit stubs returning `ERROR_CALL_NOT_IMPLEMENTED`.
- **Dependencies**:
  - `dbghelp_private.h`, `winternl.h`, PE header helpers.
- **Integration role**:
  - Exposes public dbghelp API surface; minimal interaction with ELF/DWARF logic.
- **Risks**:
  - Stubbed APIs may surprise callers expecting legacy behavior on `_WIN64`-guarded paths.
- **Study notes**:
  - Not a parsing hotspot; mainly useful to understand exported API completeness.

## `sources/gaming/wine/dlls/dbghelp/image_private.h`

- **Purpose**: Shared internal image abstraction for ELF/Mach-O/PE file/section mapping used by debug loaders.
- **Important symbols/configuration**:
  - `IMAGE_NO_MAP` sentinel.
  - File/section descriptors: `image_file_map`, `image_section_map`.
  - Format-specific headers (`elf_header`, `elf_section_header`, Mach-O structs, PE map internals).
  - Ops vtable `image_file_map_ops` and inline wrappers (`image_find_section`, `image_map_section`, `image_unmap_file`, etc.).
- **Dependencies**:
  - Consumed by `elf_module.c`, `dwarf.c`, and other format handlers.
- **Integration role**:
  - Decouples parser/loader code from concrete file format mapping mechanics; supports alternate debug files via `fmap->alternate`.
- **Risks**:
  - Lifetime ownership is subtle: mapped pointers remain valid only while owning `image_file_map` stays mapped.
  - Sentinel-based error handling (`IMAGE_NO_MAP`) requires strict checks to avoid invalid pointer use.
- **Study notes**:
  - Understanding these wrappers is prerequisite for tracing DWARF section acquisition and cleanup paths.

