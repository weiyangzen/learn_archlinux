## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/dxil.c` (Chunk `00001/00002`)

- **Purpose:** This chunk implements the core DXIL (LLVM bitcode-style) parser and a large part of DXIL-to-VSIR lowering for Shader Model 6. It builds an in-memory block/record tree, resolves types/values/symbols/constants, and emits VSIR instructions for many DX intrinsics and core IR ops.

- **Important symbols/configuration:**
  - Bitcode parsing constants/enums: `bitcode_block_id`, `bitcode_*_code`, abbrev encodings, `BITCODE_MAGIC`, alignment flags.
  - DXIL semantic/resource enums: `dx_intrinsic_opcode`, `dxil_resource_kind`, `dxil_component_type`, `dxil_shader_properties_tag`, wave/atomic/binop enums.
  - Central state structs: `sm6_parser`, `dxil_block`, `dxil_record`, `sm6_type`, `sm6_value`, `sm6_function`, `fixup_data`.
  - Type recognition helpers: `dxil_recognise_well_known_struct()` identifies known `dx.types.*` ABI structs (`Handle`, `Dimensions`, `ResRet.*`, `CBufRet.*`, etc.).
  - Opcode dispatch table: `sm6_dx_op_table[]` defines return/operand contracts (mini type DSL) and handler function per `dx.op`.
  - Parser helpers: `sm6_parser_read_bits/vbr`, block abbrev handling, type/symtab/constants/global initialization, forward-reference pre-init logic.

- **Dependencies observed in chunk:**
  - Internal VKD3D APIs from `vkd3d_shader_private.h`: allocator helpers, parser diagnostics, VSIR instruction/operand builders, signature helpers, program iterators.
  - Tight coupling to VSIR opcode/model (`VSIR_OP_*`, `VKD3DSPR_*`, `vsir_program_*`, `vsir_operand_*`).
  - Uses shader signature metadata (`shader_signature`, `signature_element`) and descriptor metadata (`sm6_descriptor_info`).

- **Integration role in pipeline:**
  - Acts as the front-end bridge from DXIL bitcode/module records to VKD3D’s intermediate representation.
  - Validates and normalizes DXIL constructs (types, globals, constants, handles, signatures) before backend codegen.
  - Emits explicit VSIR declarations for resources, built-ins, TGSM, indexable temps, and intrinsic ops used later by downstream translation stages.

- **Risks/limitations visible in this chunk:**
  - Many strict validations hard-fail (`VKD3D_ERROR_INVALID_SHADER`) on malformed/unexpected modules.
  - Numerous partial implementations: many paths warn/`FIXME`/`NOT_IMPLEMENTED` (e.g., some alignments/flags, unsupported global address spaces, non-zero TGSM init, some write-mask patterns, some atomic/bitcode cases).
  - Forward-reference handling is complex (`value_count` arithmetic, pre-init of SSA/pointers); off-by-one or type mismatch bugs would be subtle.
  - Dynamic DXIL features are often constrained to specific patterns (e.g., `alloca` size must be 1, certain constexpr forms only).
  - Global abbreviation and block parsing rely on careful ownership/lifetime management; memory safety depends on consistent cleanup paths.

- **Study notes:**
  - Read in this order for comprehension: bitcode block parsing (`dxil_block_*`) -> type table init -> symbol table -> globals/constants -> function emission helpers -> per-intrinsic handlers.
  - Track `sm6->value_count`, `cur_max_value`, and forward-ref helpers (`sm6_parser_get_value_idx_by_ref`, `sm6_parser_pre_init_or_validate_referenced_value`) to understand SSA resolution.
  - Use `sm6_dx_op_table[]` as the central map of supported `dx.op` semantics and expected operand kinds.
  - This chunk ends mid-function (`sm6_parser_validate_operand_type`), so operand contract validation and remaining control flow are incomplete here and continue in chunk 2.
