# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c/chunk-c1d8771fb428-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c/chunk-c1d8771fb428-00002-of-00003_research.md` |
| 3 | 524288-644640 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c/chunk-c1d8771fb428-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c1d8771fb428-00001-of-00003`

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

### Chunk 2: `chunk-c1d8771fb428-00002-of-00003`

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c` (chunk `262144-524288`)

### Purpose in this chunk
This segment is the core VSIR mid-end for:
- CFG construction and structurization (`block` CFG -> structured loops/selections/jumps).
- Control-flow optimization (selection synthesis, loop removal, trampoline/launcher marking).
- Emission back to VSIR instructions.
- Post-structurization fixes (undominated SSA materialization, temp allocation/compaction, `dcl_temps` rewrite).
- Feature-lowering passes (flat interpolation, alpha test, clip planes, point size, fog, point sprite coord).
- Validation framework for registers, signatures, descriptors, operand legality, and shader-phase rules.

### Important symbols / configuration
- CFG pipeline:
  - `vsir_cfg_init()`, `vsir_cfg_compute_dominators()`, `vsir_cfg_compute_loops()`, `vsir_cfg_sort_nodes()`
  - `vsir_cfg_generate_synthetic_loop_intervals()`
  - `vsir_cfg_build_structured_program()`, `vsir_cfg_optimize()`, `vsir_cfg_emit_structured_program()`
  - Driver entry: `vsir_program_structurize_function()` / `vsir_program_structurize()`
- Multilevel jump emulation:
  - Trampolines: `vsir_cfg_mark_trampolines()`
  - Launchers: `vsir_cfg_mark_launchers()`
  - Emission logic in `vsir_cfg_structure_list_emit_loop()` and `...emit_jump()`
- SSA/temp handling:
  - Undominated SSA fix: `vsir_cfg_materialize_undominated_ssas_to_temps()`
  - Liveness + allocator: `track_liveness()`, `temp_allocator_compute_allocation_map()`, `vsir_allocate_temp_registers()`
  - Temp declaration sync: `vsir_update_dcl_temps()`
- Shader-parameter-driven transforms:
  - Flat interpolation: `VKD3D_SHADER_PARAMETER_NAME_FLAT_INTERPOLATION`
  - Alpha test: `...ALPHA_TEST_FUNC`, `...ALPHA_TEST_REF`
  - Clip planes: `...CLIP_PLANE_MASK`, `...CLIP_PLANE_0 + i`
  - Point size/clamp: `...POINT_SIZE`, `...POINT_SIZE_MIN/MAX`
  - Point sprites: `...POINT_SPRITE`
  - Fog: `...FOG_FRAGMENT_MODE`, `...FOG_SOURCE`, `...FOG_COLOUR`, etc.
- Normalization/validation gates:
  - `program->cf_type`, `program->normalisation_level`, `program->normalisation_flags.*`
  - Shader stage/version checks via `program->shader_version`.

### Dependencies
- VSIR core iterators/instruction builders (`vsir_program_iterator_*`, `vsir_instruction_init_*`).
- Signature helpers (`vsir_signature_find_*`, `add_signature_element`, `vsir_signature_next_location`).
- Descriptor metadata lookup (`vkd3d_shader_find_descriptor`).
- Utility/runtime infra (`vkd3d_array_reserve`, `vkd3d_calloc/free`, bitmaps, string buffer, error reporting).

### Integration role
This chunk is the orchestration layer between parsed VSIR and backend-friendly IR:
- Converts arbitrary block CFG into structured control flow required by SPIR-V-like targets.
- Applies compatibility rewrites for D3D legacy behavior (fog, alpha test, point sprite/size, clip planes).
- Normalizes IO/system values for later backend assumptions.
- Ensures legal IR with comprehensive validation before final codegen stages.

### Risks / edge cases visible here
- Reducibility is required; non-reducible CFG returns invalid shader.
- Loop header with multiple back-edges is explicitly not implemented in one path.
- Some features return `NOT_IMPLEMENTED` or `INVALID_ARGUMENT` on unsupported parameter/data-type combos.
- Temp allocator has known limitations:
  - Assumes contiguous/zero-based component usage in several paths.
  - Double remap path explicitly not handled (`Doubles are not currently handled`).
- Recursive CFG/selection transforms could stress deep shaders.
- Sysval array normalizer uses a fixed small register tracking array (`regs[2]`), with error on overflow.

### Study notes
- Read this chunk as a pipeline: `structurize -> optimize -> emit -> SSA/temp cleanup -> feature rewrites -> validate`.
- For control-flow behavior, focus on `loop_interval` semantics (`begin/end/synthetic/target_count`) and jump action mapping.
- For backend debugging, trampoline/launcher encoding (`jump_target = loop_idx<<1 | continue_bit`) is key.
- Validation tables (`vsir_sm4_io_register_data`, `vsir_sm6_io_register_data`, `sysval_validation_data`) encode many policy rules compactly.
- Chunk ends mid-validation (`vsir_validate_cf_type`), so full validator conclusions are outside this excerpt.

### Chunk 3: `chunk-c1d8771fb428-00003-of-00003`

### Chunk Notes: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/ir.c` (chunk `...00003-of-00003`)

- **Purpose**
  - Implements late-stage VSIR validation and core optimization/transformation orchestration.
  - Validates instruction typing, control-flow structure, shader-stage constraints, declaration correctness, SSA usage, and operand ownership.
  - Runs iterative optimization passes (copy propagation, output copy hoisting, CSE, DCE) and high-level transform pipelines for early/lowering/full program transforms.

- **Important symbols / configuration**
  - `vsir_program_validate()` is the central validator entrypoint; gated by `VKD3D_SHADER_CONFIG_FLAG_FORCE_VALIDATION`.
  - `vsir_validator_instructions[]` maps opcodes to expected dst/src arity and per-op validator callbacks.
  - Type-check helpers: `vsir_validate_elementwise_operation()`, `vsir_validate_comparison_operation()`, `vsir_validate_cast_operation()`, `vsir_validate_shift_operation()`.
  - CF validators: `vsir_validate_if/else/endif/loop/endloop/rep/endrep/switch/endswitch/label/branch`.
  - Ownership safety: `vsir_program_validate_src_operands_owners()` ensures each `vsir_src_operand` node is owned once.
  - Transform wrapper: `vsir_transform_()` runs a pass, then re-validates immediately.
  - Optimization passes:
    - `vsir_program_copy_propagation()`
    - `vsir_program_output_copy_hoisting()`
    - `vsir_program_cse()`
    - `vsir_program_dce()`
  - Fixed-point optimizer: `vsir_optimize()` loops while `ctx->progress`.
  - Pipeline entrypoints:
    - `vsir_program_transform_early()`
    - `vsir_program_lower_d3dbc()`
    - `vsir_program_transform()`
    - `vsir_program_optimize()`

- **Dependencies**
  - IR/program model types (`vsir_program`, `vkd3d_shader_instruction`, operand/register/data-type enums).
  - Program iterator API (`vsir_program_iterator_*`), instruction builders/mutators (`vsir_instruction_init_with_params`, `vkd3d_shader_instruction_make_nop`).
  - Validation/logging/error infra (`validator_error`, `TRACE/WARN`, location tracking).
  - Utility/data-structure helpers (`vkd3d_array_reserve`, `vkd3d_calloc/free`, RB-tree, bitmap helpers, liveness tracker).

- **Integration role**
  - Sits at the boundary between parsed/lowered VSIR and backend-target emission.
  - Enforces IR invariants after each transform pass, making pipeline failures local and diagnosable.
  - Encodes backend-conditional behavior (e.g., different flattening/materialization decisions for `GLSL`/`MSL`, SM6 vs pre-SM6 branches).

- **Risks / maintenance hot spots**
  - Large opcode switch tables (`side effects`, validation dispatch) are drift-prone when new opcodes are added.
  - Control-flow depth tracking in optimization passes is selective; assumptions about which CF opcodes appear at that stage must stay true.
  - Ownership/lifetime assumptions around embedded operand pointers are strict; malformed sharing can trigger subtle validation failures.
  - Re-validation after every transform improves safety but can amplify compile-time cost on large shaders.

- **Study notes**
  - Read this chunk as “contract + optimizer core”: validator defines legal VSIR, transforms rely on those guarantees.
  - Pass ordering matters: copy-prop/hoisting/CSE create opportunities, DCE cleans up; loop-to-fixed-point is key.
  - For debugging regressions, inspect `vsir_transform_()` warnings plus post-pass validation failure to identify the first bad pass quickly.
