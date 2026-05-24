# Research: sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_instruction_selection.h

Source group: `group-020722-d346b12fa069`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_instruction_selection.h`
- **Purpose**: Central instruction-selection interface/state header for AMD ACO NIR→ACO lowering.
- **Important symbols/config**
  - Core state: `isel_context` (program, shader, CFG stacks, NIR analysis tables, ABI/call metadata, IO state, WQM tracking).
  - Control-flow tracking: `cf_context`, `if_context`, `loop_context`, `exec_info`, `cf_traversal_state`.
  - Call/ABI data model: `parameter_info`, `callee_info`, `call_info`, `param_assignment_hints`.
  - Helpers: `get_ssa_temp`, `get_arg`, `get_arg_reg`, `set_wqm`, `init_disable_wqm`, `should_declare_array`.
  - Cross-file API surface: setup (`init_context`, `setup_isel_context`), CFG emission (`begin_*`/`end_*`), helpers (`emit_*`, vector/int/pointer conversion), NIR visitors (`visit_alu_instr`, `visit_intrinsic`).
- **Dependencies**: ACO IR/builder (`aco_ir.h`, `aco_builder.h`), NIR (`nir.h`, range/fp analysis), Mesa util types (`BITSET`, varying slots).
- **Integration role**: Contract glue among `aco_isel_setup.cpp`, `aco_isel_cfg.cpp`, `aco_isel_helpers.cpp`, `aco_select_nir*.cpp`.
- **Risks**
  - Large mutable context and many flags/stacks can desynchronize if enter/leave paths diverge.
  - `parameter_info` union requires strict `is_reg` discipline.
  - WQM/exact transitions are tracked via indices; incorrect updates can misplace `p_end_wqm`.
- **Study notes**: Read this first to map ownership/state lifetime before diving into per-pass code.

---

### `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_isel_cfg.cpp`
- **Purpose**: Builds ACO control-flow structure (logical + linear CFG) for loops, uniform/divergent ifs, and empty-exec skipping.
- **Important symbols/config**
  - Edge builders: `add_logical_edge`, `add_linear_edge`, `add_edge`.
  - Loop flow: `begin_loop`, `emit_loop_break`, `end_loop`.
  - If flow: uniform (`begin_uniform_if_then/else`, `end_uniform_if`) and divergent (`begin_divergent_if_then/else`, `end_divergent_if`).
  - Empty exec handling: `begin_empty_exec_skip` / `end_empty_exec_skip`.
  - Exec-mask propagation: `update_exec_info`.
- **Dependencies**: `append_logical_start/end` helper, block kind flags, NIR block/instr metadata used to decide skip insertion.
- **Integration role**: Called by traversal in `aco_select_nir.cpp`; creates block topology expected by later SSA repair/scheduling.
- **Risks**
  - Divergent/uniform branch flags (`has_branch`, `has_divergent_branch`) must stay consistent across swaps/restores.
  - Empty-exec skipping can create subtle reachability issues if nested or paired incorrectly.
  - Critical-edge removal logic for divergent `break` is correctness-sensitive.
- **Study notes**: Follow one full divergent-if and loop-break path with both logical and linear preds/succs.

---

### `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_isel_helpers.cpp`
- **Purpose**: Shared lowering utilities for vector ops, interpolation, image instruction construction, ABI param assignment, and finalization helpers.
- **Important symbols/config**
  - Diagnostics/logical markers: `_isel_err`, `append_logical_start/end`.
  - Data shaping: `emit_extract_vector`, `emit_split_vector`, `expand_vector`, `emit_pack_v1`, `create_vec_from_array`, `convert_int`, `convert_pointer_to_64_bit`.
  - FS/interp/image paths: `emit_interp_instr*`, `emit_mimg`, `emit_tfe_init`, `create_fs_dual_src_export_gfx11`, `set_wqm` interaction.
  - Program lifecycle: `add_startpgm`, `finish_program`, `build_end_with_regs`.
  - Call ABI: `nir_abi_to_aco`, `get_ahit_isec_param_hints`, `get_callee_info`, `find_param_regs`, `emit_reload_preserved`.
- **Dependencies**: ACO opcode set and builder APIs, hardware generation checks (`GFX9+`, `GFX11+`, `GFX12`), ABI/preserved-register logic.
- **Integration role**: Backbone utilities used by selection/setup/CFG code; especially call lowering and WQM end insertion.
- **Risks**
  - Register assignment (`find_param_regs`) has complex alignment/affinity/avoid logic; easy to regress calling convention correctness.
  - Vector cache `allocated_vec` recursion/extraction assumptions can break on malformed split state.
  - Late `p_end_wqm` insertion scans instructions heuristically; opcode list drift can misplace transition.
- **Study notes**: Treat `get_callee_info` + `find_param_regs` as a mini allocator; test mentally with mixed SGPR/VGPR and forced system params.

---

### `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_isel_setup.cpp`
- **Purpose**: Prepares NIR and ACO context before instruction selection (CF sanitization, divergence/range analysis, regclass inference, program init).
- **Important symbols/config**
  - CF normalization: `sanitize_if`, `sanitize_cf_list` (ensures branch layout/reachability assumptions).
  - Analysis tweaks: `apply_nuw_to_offsets`, `intrinsic_try_skip_helpers`, divergence analysis options.
  - Regclass inference loop: `setup_nir` + iterative per-instr type assignment in `init_context` (ALU/intrinsic/tex/phi/call).
  - Context/program setup: `setup_isel_context`, `setup_tcs_info`, constant-data append, block reservation.
- **Dependencies**: NIR passes (`nir_convert_to_lcssa`, phi scalarization, metadata/divergence analysis, skip_helpers opt), ACO program init/config.
- **Integration role**: Produces `isel_context` invariants consumed by traversal/lowering code (temp IDs, `temp_rc`, call capacity, shader info).
- **Risks**
  - Regclass convergence loop and merge-phi uniformization heuristics are subtle; wrong divergence assumptions can miscompile memory/subgroup paths.
  - CF sanitization modifies NIR structure; must remain aligned with downstream traversal expectations.
- **Study notes**: The most important invariant is correctness of `program->temp_rc` for every SSA def before lowering starts.

---

### `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_nir.cpp`
- **Purpose**: Main NIR instruction-selection driver: traverses NIR CF, lowers instructions/calls/texture ops, handles shader-stage-specific prolog/epilog/end logic.
- **Important symbols/config**
  - Instruction visitors: `visit_load_const`, `visit_tex`, `visit_phi`, `visit_undef`, `visit_jump`, `visit_call`.
  - CF traversal engine: `push_cf_list`/`pop_cf_list`/`advance_cf_list`, `visit_block`, `visit_if`, `visit_loop`, `visit_function_impl`.
  - Stage endings/epilog bridges: `create_fs_jump_to_epilog`, `create_fs_end_for_epilog`, merged-shader jump/end helpers.
  - Program-level orchestration: `select_shader`, `select_program_merged`, `select_program_rt`, `select_program`.
- **Dependencies**: CFG helpers (`begin_/end_...`), helper utilities (`emit_mimg`, vector conversion, ABI call setup), shader args and stage flags.
- **Integration role**: Core execution path combining setup, CFG shaping, per-instr lowering, and final program completion.
- **Risks**
  - Texture lowering has many opcode permutations (`bias/lod/compare/offset/derivs/a16/g16/sparse`); high regression surface.
  - Call lowering mixes register + scratch params and return capture; ABI mismatch risk if hints/assignments drift.
  - Merged-stage and RT paths have separate control logic; easy to miss parity across OpenGL/Vulkan and GFX generations.
- **Study notes**: Start with `select_program()` dispatch, then trace one non-RT single-shader path and one RT callee path end-to-end.

