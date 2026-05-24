# Research: sources/gaming/wine/tools/widl/typelib_struct.h

Source group: `group-020494-32644a60bdec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/widl/typegen.c`

- **Purpose:** Core WIDL codegen engine for RPC/NDR stubs. It computes type/procedure format strings (`__MIDL_TypeFormatString`, `__MIDL_ProcFormatString`), marshaling/unmarshaling code paths, stack/layout sizing, and helper runtime tables.
- **Important symbols/configuration:**
  - Global generation context: `current_structure`, `current_func`, `current_arg`, `current_iface`.
  - Type classification pipeline: `typegen_detect_type()`, `get_struct_fc()`, `get_array_fc()`, `get_pointer_fc[_context]()`.
  - ABI/layout helpers: `type_memsize_and_alignment()`, `get_stack_size()`, `type_buffer_alignment()`, `ROUND_SIZE`, `ROUNDING`, `packing`, `pointer_size`, `target.cpu`.
  - Format-string writers: `write_type_tfs()`, `write_proc_func_interp()`, `write_struct_tfs()`, `write_array_tfs()`, `write_union_tfs()`, `write_string_tfs()`.
  - Correlation/callback machinery: `write_conf_or_var_desc()`, `expr_eval_routines` list, `write_expr_eval_routines()`.
- **Dependencies:**
  - Heavy reliance on AST/type APIs from `typetree.h`/`parser.h` (`type_*`, `is_attr`, expression tree APIs).
  - Uses RPC/NDR FC constants and flags from WIDL/Wine headers (`widl.h`, `header.h`, `expr.h`).
  - Shared state like `user_type_list`, `interpreted_mode`, `target`, `pointer_size`, `packing`.
- **Integration role:**
  - Central bridge from parsed IDL model to generated client/server C stub code and NDR metadata.
  - Feeds both declaration-level generation (`write_formatstringsdecl`) and per-call marshaling phases (`write_remoting_arguments`, `write_client_call_routine`).
  - Supports multiple CPU ABIs (`i386`, `x86_64`, `ARM`, `ARM64`, `ARM64EC`) and interpreted vs old format paths.
- **Risks/fragility:**
  - Large mutable global context makes codegen non-reentrant and difficult to parallelize safely.
  - Many `assert(0)`/hard errors on unexpected type states; malformed or new IDL constructs can terminate generation.
  - Complex architecture-conditional stack/param encoding logic is regression-prone.
  - Recursive type handling depends on `guard_rec` and visited arrays; subtle cycles can still be tricky.
  - Pointer/array/string corner cases are split across many paths; maintenance cost is high.
- **Study notes:**
  - Read in this order: type detection (`typegen_detect_type`) → FC selection (`get_*_fc`) → size/alignment helpers → `write_type_tfs` dispatcher → proc format writers.
  - Correlation descriptors are critical for conformant/varying arrays and `iid_is`; track `current_*` globals when debugging.
  - `file == NULL` dual-mode functions are used for sizing passes; keep this in mind when tracing offsets.

## `sources/gaming/wine/tools/widl/typegen.h`

- **Purpose:** Public interface for the type/proc format generation and stub marshaling helpers implemented in `typegen.c`.
- **Important symbols/configuration:**
  - Enums defining generation flow: `pass`, `remoting_phase`, `typegen_detect_flags`, `typegen_type`.
  - Main entry points: `write_procformatstring()`, `write_typeformatstring()`, `write_remoting_arguments()`, size calculators, pointer/full-pointer helpers.
- **Dependencies:**
  - Depends on `type_t`, `var_t`, `statement_list_t`, `attr_list_t`, `expr_t` definitions from wider WIDL headers.
- **Integration role:**
  - Contract used by other WIDL modules to invoke codegen and size estimation without exposing `typegen.c` internals.
- **Risks/fragility:**
  - API surface is broad; behavior depends on external globals (`target`, `pointer_size`, `interpreted_mode`) not visible in header.
- **Study notes:**
  - Use this header as a map of stable entry points; internal helpers in `typegen.c` are intentionally private.

## `sources/gaming/wine/tools/widl/typelib.c`

- **Purpose:** Typelib support layer: maps WIDL AST types to COM `VARENUM` values and imports external typelibs (`MSFT` or PE-embedded typelib resources) into internal `importlib_t`.
- **Important symbols/configuration:**
  - OLE Automation keyword table `oatypes[]` and `builtin_vt()` lookup.
  - Type mapping entry: `get_type_vt(type_t *t)`.
  - Import readers: `read_importlib()` dispatcher, `read_msft_importlib()`, `read_pe_importlib()`, RVA translation via `rva_to_va()`.
  - Public import hook: `add_importlib()`.
- **Dependencies:**
  - Uses Wine PE/resource structs (`windef.h`, `winbase.h`) and internal typelib layout structs from `typelib_struct.h`.
  - Requires parser/type info APIs (`typetree.h`, `parser.h`) and file helpers like `open_typelib`.
- **Integration role:**
  - Supplies typelib emission pipeline with resolved `VT_*` types and referenced external typeinfo metadata.
  - Enables IDL `importlib` semantics by reading `.tlb` or PE resources.
- **Risks/fragility:**
  - Binary parsing uses raw offsets/casts; malformed files can trigger hard errors.
  - Assumes specific typelib signatures and structure validity; limited tolerance/recovery.
  - `get_type_vt` behavior depends on names/sign/`pointer_size`, so platform and aliasing can change outputs.
- **Study notes:**
  - Separate concerns: `get_type_vt` is semantic type mapping; `read_*_importlib` is binary decoding.
  - For import issues, verify file format branch (`MSFT` vs `MZ`) and resource traversal in `read_pe_importlib`.

## `sources/gaming/wine/tools/widl/typelib.h`

- **Purpose:** Public typelib-facing declarations for WIDL.
- **Important symbols/configuration:**
  - Declares `add_importlib`, `get_type_vt`, and typelib creation functions (`create_msft_typelib`, `create_sltg_typelib`).
  - Inlines a local `enum VARENUM` copy to avoid circular include with generated `wtypes.h`.
- **Dependencies:**
  - Depends on `typelib_t` and `type_t` being visible from other included WIDL headers.
- **Integration role:**
  - Shared API boundary between parser/codegen and typelib emitters/readers.
- **Risks/fragility:**
  - Duplicated `VARENUM` definitions must stay aligned with Windows semantics; drift would misencode typelib metadata.
- **Study notes:**
  - This header is intentionally small and declarative; implementation details live in `typelib.c` and typelib writer modules.

## `sources/gaming/wine/tools/widl/typelib_struct.h`

- **Purpose:** Internal binary layout definitions for decoding/encoding typelib formats (`MSFT` and `SLTG`).
- **Important symbols/configuration:**
  - MSFT structures: `MSFT_Header`, `MSFT_SegDir`, `MSFT_TypeInfoBase`, import/name/guid records.
  - SLTG structures: `SLTG_Header`, block/index/magic structs, type/member/function/reference records.
  - Helper macros: `MSFT_HREFTYPE_INTHISFILE`, `MSFT_HREFTYPE_INDEX`, constants like `MSFT_MAGIC`, `SLTG_*_MAGIC`.
  - Uses `#pragma pack(push,1)` for SLTG on-disk layouts.
- **Dependencies:**
  - Consumed by typelib parser/writer code (`typelib.c` and related modules), plus `uuid` definitions.
- **Integration role:**
  - Canonical low-level schema allowing WIDL to parse/import legacy and modern typelib binary formats.
- **Risks/fragility:**
  - Highly format-sensitive; any struct packing or field mismatch breaks parsing correctness.
  - Many fields marked unknown/reserved indicate reverse-engineered behavior and potential edge incompatibilities.
- **Study notes:**
  - Treat as protocol spec, not business logic.
  - When debugging typelib import corruption, verify packing, offsets, and section boundary assumptions first.

