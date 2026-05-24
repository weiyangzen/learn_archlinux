# Research: sources/gaming/wine/tools/widl/write_sltg.c

Source group: `group-020496-d64aa1ae5759`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/tools/widl/write_sltg.c`

### Purpose
Implements SLTG-format type library emission in WIDL (Wine IDL compiler), converting parsed `typelib_t` AST/types/statements into binary typelib blocks and writing final output (`.tlb` or `.res` resource payload). It is specifically for legacy SLTG layout, not generic typelib output.

### Important Symbols / Configuration
- Core containers:
  - `struct sltg_typelib`: aggregation state (index, name table, library metadata, blocks, typeinfo array).
  - `struct sltg_data`: growable byte buffer helper.
  - `struct sltg_block`: output block descriptor for SLTG directory/header chain.
- Binary layout structs (`#pragma pack(push,1)`):  
  `sltg_typeinfo_header`, `sltg_member_header`, `sltg_variable`, `sltg_tail`, `sltg_hrefinfo`, `sltg_function`, `sltg_impl_info`.
- Key pipeline functions:
  - `create_sltg_typelib()` orchestrates generation.
  - `init_library()` maps IDL attrs (`version`, `uuid`, `help*`, flags) into SLTG library metadata.
  - `add_statement()` dispatches AST statements into typeinfo builders.
  - `add_structure_typeinfo()` and `add_interface_typeinfo()` are the implemented type emitters.
  - `save_all_changes()` serializes final binary sections in strict order.
- Format/control constants:
  - `sltg_library_guid` and numerous fixed magic/reserved values (e.g., `0x47544c53`, `0x51cc`, `0xdf`).
  - Hard gate: `pointer_size` must be 4 (`Only 32-bit platform is supported`).

### Dependencies
- Internal WIDL/Wine headers and type system:
  - `typelib.h`, `typelib_struct.h`, `typetree.h`, `widl.h`, `utils.h`.
- Utility/memory/output APIs assumed from surrounding codebase:
  - `xmalloc/xrealloc`, `put_data`, `flush_output_buffer`, `add_output_to_resources`, `output_typelib_regscript`.
- Relies on AST/query helpers:
  - `get_attrp`, `is_attr`, `get_type_vt`, `type_*` introspection functions, list macros (`LIST_FOR_EACH_ENTRY`, etc.).

### Integration Role
Acts as one backend emitter inside WIDL’s typelib generation path:
1. Initializes SLTG state and library block.
2. Walks parsed statements to collect/export typeinfo blocks.
3. Builds index/name tables and block directory.
4. Writes binary stream and optionally embeds as Windows resource.

### Risks / Gaps
- Large functional gaps are explicit:
  - `add_module_typeinfo`, `add_enum_typeinfo`, `add_union_typeinfo`, `add_coclass_typeinfo` are unimplemented.
  - Imported interface handling is not implemented (`support for imported interfaces is not implemented`).
  - `dispinterface` unsupported.
- 32-bit-only assumption may break modern 64-bit build/use cases.
- Heavy dependence on hardcoded “magic/reserved” bytes with many `FIXME` comments; fragile for interoperability if any field expectations differ.
- Potential memory lifecycle concerns (many allocations, no visible cleanup in this file), likely relying on process-lifetime or external teardown.
- Name/index generation (`new_index_name`) has finite namespace and hard failure path (`too many index names`).

### Study Notes
- Read this as a binary writer with a two-pass pattern for interfaces:
  - pass 1 computes serialized size (`base_offset = -1`), pass 2 writes concrete offsets.
- `write_var_desc()` is central for type encoding:
  - handles pointers recursively, C arrays (`VT_CARRAY`), and late user-defined type linking via `typelib_idx`.
- `local_href()` and `write_hrefmap()` form local reference tables mapping type references to SLTG href slots.
- `sltg_write_header()` computes final library block length including appended sections; understanding this formula is key for format debugging.
- Good next files to correlate (outside this snippet): other typelib backends (`write_msft.c` etc.) for missing type support and shared attribute semantics.

