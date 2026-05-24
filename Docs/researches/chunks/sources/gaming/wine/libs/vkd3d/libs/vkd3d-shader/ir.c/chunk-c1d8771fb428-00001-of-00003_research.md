## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c` (chunk `00001/00003`)

### Purpose
This chunk is the core VSIR transformation engine: it builds/manages IR instruction storage, initializes program metadata, and performs many normalization/lowering passes that convert legacy/structured shader semantics into a backend-friendly canonical form (SM4+/SM6-style I/O + block-based control flow + explicit ops).

### Important symbols and configuration
- `vsir_transformation_context`: shared pass context (`result`, `program`, `compile_info`, `message_context`, `config_flags`, `progress`).
- Name maps:
  - `vsir_data_type_get_name()`
  - `vsir_denorm_mode_get_name()`
  - `vsir_register_type_get_name()`
  - `vsir_opcode_get_name()`
- Allocation/utilities:
  - `shader_param_allocator_*` for source/destination operand slab-like allocation.
  - `shader_instruction_array_*` for growable instruction arrays.
- Program lifecycle:
  - `vsir_program_init()` / `vsir_program_cleanup()`
  - `convert_parameter_info()` (legacy SPIR-V parameter metadata conversion).
- Operand/instruction constructors:
  - `vsir_src_operand_init_*`, `vsir_dst_operand_init_*`, `vsir_instruction_init_*`.
- Major lowering/normalization passes:
  - Legacy op lowering: `vsir_program_lower_*` (`dp2add`, `ifc`, `lrp`, `mnxn`, `nrm`, `pow`, `tex*`, `sincos`, `swapc`, `udiv`, etc.).
  - Modifier lowering: `vsir_program_lower_modifiers()`.
  - D3DBC loop/address normalization: `vsir_program_lower_d3dbc_loops()`, `vsir_program_normalize_addr()`.
  - I/O/signature normalization: `vsir_program_normalise_io_registers()`, signature merge/range helpers, patch-constant handling.
  - Control-flow lowering:
    - structured CF to labeled blocks: `vsir_program_flatten_control_flow_constructs()`
    - switch monolithic lowering: `vsir_program_lower_switch_to_selection_ladder()`
  - SSA materialization around phi: `vsir_program_materialise_phi_ssas_to_temps*()`.
- Hull shader special handling:
  - Phase flattening: `vsir_program_flatten_hull_shader_phases()`
  - Control point I/O normalization.

### Dependencies
- Internal headers/types: `vkd3d_shader_private.h`, `vkd3d_types.h`.
- Shared helpers/macros: `vkd3d_array_reserve`, `vkd3d_malloc/calloc/free/realloc`, `VKD3D_ASSERT`, swizzle/writemask helpers, bitmap helpers, iterator APIs (`vsir_program_iterator_*`), signature/descriptor APIs, error reporting (`vkd3d_shader_error`).
- Compile-info extension structs looked up via `vkd3d_find_struct()`:
  - `SPIRV_TARGET_INFO`
  - `PARAMETER_INFO`
  - `VARYING_MAP_INFO`

### Integration role
This file is a central mid-end pass hub between parsing and backend emission. It translates version-specific, opcode-specific, and stage-specific semantics into a normalized IR representation expected by later passes/codegen.

### Risks and edge cases
- Heavy in-place rewriting with iterator mutation; correctness depends on careful insert/next/prev sequencing.
- Frequent ownership pitfalls with `rel_addr` cloning (`vsir_operand_clone_indirect_indices()`); several comments explicitly avoid multi-owner aliasing.
- Some transformations intentionally incomplete (`NOT_IMPLEMENTED` paths for specific ops/flags).
- Immediate constant buffer clone caveat: cloned instructions may still reference source ICB memory.
- Signature/range merging is strict; conflicting index ranges or mask mismatches can invalidate shader.
- Behavior differences across shader models are encoded in pass ordering and special cases (SM1/2/3/4/5 assumptions).

### Study notes
- Read in pass-order mindset:
  1. program/allocator setup
  2. opcode lowering
  3. modifier + I/O normalization
  4. CF flattening
  5. SSA/phi materialization
- Track invariants while reading:
  - `program->normalisation_level`
  - `program->cf_type`
  - `program->ssa_count` / `temp_count`
- This chunk ends mid-CFG subsystem setup (`vsir_cfg*` structs/functions), so full structurizer/emitter logic continues in later chunks.
