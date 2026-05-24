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
