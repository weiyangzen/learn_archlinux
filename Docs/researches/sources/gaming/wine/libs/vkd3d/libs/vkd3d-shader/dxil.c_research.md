# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/dxil.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/dxil.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/dxil.c/chunk-dcf0d917f303-00001-of-00002_research.md` |
| 2 | 262144-418797 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/dxil.c/chunk-dcf0d917f303-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dcf0d917f303-00001-of-00002`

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

### Chunk 2: `chunk-dcf0d917f303-00002-of-00002`

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/dxil.c` (chunk `dcf0d917f303-00002-of-00002`)

### Purpose
This chunk covers the core of DXIL instruction lowering and module finalization in the SM6 parser. It translates decoded DXIL records into VSIR instructions, parses metadata/resources/signatures/properties, and orchestrates end-to-end parser init/cleanup (`dxil_parse` -> `sm6_parser_init` -> emit entry function instructions).

### Important symbols and configuration
- `sm6_parser_emit_*` family:
  - Lowers per-instruction DXIL opcodes (`CALL`, `CAST`, `CMP2`, `CMPXCHG`, `EXTRACTVAL`, `GEP`, `LOAD`, `STORE`, `PHI`, `RET`, `SWITCH`, `VSELECT`).
  - Many ops stage data via fixups (`FIXUP_LOAD`, `FIXUP_STORE`, `FIXUP_CMPXCHG`) then materialize backend-specific VSIR later.
- DX intrinsic path:
  - `sm6_parser_validate_dx_op()`, `sm6_parser_decode_dx_op()`, `sm6_dx_op_table[...]` dispatch.
  - Operand type code validation uses compact signature chars (`i`, `f`, `H`, `R`, etc.).
- Cast lowering:
  - `dxil_map_cast_op()` maps LLVM-style cast codes (`CAST_TRUNC`, `CAST_FPTOSI`, etc.) to VSIR ops.
  - Explicitly treats 16-bit as 32-bit for SM6.0-era behavior.
- Metadata attachment handling:
  - `metadata_attachment_record_apply()` implements `dx.precise` and `dx.nonuniform` semantics on emitted VSIR.
  - Ignores many LLVM metadata kinds (`alias.scope`, `tbaa`, `llvm.loop`, etc.) with warnings.
- Metadata model:
  - Typed helpers `sm6_metadata_get_uint_value()`, `_uint64_value()`, `_float_value()`.
  - Table + named node parsing (`sm6_parser_metadata_init`, `sm6_parser_find_named_metadata`).
- Resource/signature/property parsing:
  - Resources: `sm6_parser_resources_init()` parses `dx.resources` and emits `DCL_*` instructions.
  - Signatures: `sm6_parser_signatures_init()`/`sm6_parser_read_signature()` parse IO/patch signatures.
  - Entry/properties: `sm6_parser_entry_point_init()` handles `dx.entryPoints` tags (global flags, GS/DS/HS/CS properties).
- Lifecycle:
  - `sm6_parser_init()` is the main pipeline.
  - `sm6_parser_cleanup()` and related cleanup helpers free all parser-owned allocations.

### Dependencies
- Internal parser/value/type infra:
  - `sm6_parser_get_value_by_ref`, `sm6_parser_get_type`, `sm6_value_validate_*`, `sm6_type_*`, function/block validators.
- VSIR emission APIs:
  - `sm6_parser_add_instruction`, `sm6_parser_add_function_instruction`, `vsir_instruction_init`, operand alloc/init helpers.
- DXIL bitcode/block utilities:
  - `dxil_block_init/destroy`, `dxil_record_validate_*`, bitcode alignment parsing.
- Diagnostic/reporting:
  - `vkd3d_shader_parser_error/warning`, `WARN/TRACE/FIXME`.
- Container ingest:
  - `shader_extract_from_dxbc()`, `free_dxbc_shader_desc()`.

### Integration role
- This chunk is the “lowering + assembly” stage after prior table/declaration parsing.
- It converts function bodies into per-function VSIR instruction arrays, then appends only entry-point-relevant function(s) into final `vsir_program`.
- It binds metadata to semantics that affect codegen correctness:
  - precision (`dx.precise`), non-uniform resource access hints, descriptor declarations, shader I/O signatures, shader-stage properties (tessellation, GS topology, CS thread group size).
- It also enforces module-level validity and emits errors/warnings that gate acceptance of DXIL input.

### Risks and limitations visible in this chunk
- Unsupported/partial features:
  - Non-void `ret`, local function calls, multidimensional GEP, many metadata kinds/tags, some resource tags, certain atomic ordering/scope semantics.
- Behavior that may reduce fidelity:
  - 16-bit types widened to 32-bit in several paths.
  - Many flags/modifiers are ignored with warnings (`volatile`, FP flags beyond supported subset).
- Strict assumptions:
  - Entry point metadata shape/order is tightly validated.
  - Several descriptor/signature fields must be sequential or exact.
- Potential backend mismatch risk:
  - Multiple places convert invalid/unsupported cases to warnings and continue, which can preserve compilation but alter shader behavior.
- Hull shader special handling:
  - Requires matching denorm mode between control-point and patch-constant functions; mismatch is an error.

### Study notes
- Follow control flow from `dxil_parse()` to `sm6_parser_init()` first; it is the top-level map.
- For instruction semantics, read `sm6_parser_emit_call/cast/cmp2/load/store/phi/switch` together with corresponding `fixup` functions.
- For pipeline state correctness, focus on:
  - `sm6_parser_entry_point_init()`
  - `sm6_parser_resources_init()`
  - `sm6_parser_signatures_init()`
- If investigating feature gaps, search `FIXME` and warnings under `VKD3D_SHADER_WARNING_DXIL_IGNORING_*`; these indicate current compatibility boundaries.
