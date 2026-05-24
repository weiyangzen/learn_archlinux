# Research: sources/graphics/mesa/src/amd/compiler/aco_insert_exec_mask.cpp

Source group: `group-020713-3f7eb310b618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/amd/compiler/aco_insert_exec_mask.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_insert_exec_mask.cpp)
- Purpose: Inserts and maintains `exec` mask transitions (Exact vs WQM) across CFG, including loop/break/merge handling and discard/demote semantics.
- Important symbols/configuration: `WQMState`, `mask_type`, `loop_info`, `exec_ctx`, `transition_to_WQM()`, `transition_to_Exact()`, `add_coupling_code()`, `process_instructions()`, `add_branch_code()`, `disable_wqm_block()`.
- Dependencies: `aco_builder.h`, `aco_ir.h`, block kind flags (`block_kind_*`), pseudo opcodes (`p_end_wqm`, `p_discard_if`, `p_demote_to_helper`, etc.).
- Integration role: Early control-flow lowering pass (`insert_exec_mask()`), later paired with `disable_wqm()` cleanup after scheduling/lowering.
- Risks: Stack-like `exec` bookkeeping is invariant-heavy; loop/discard/demote paths are easy to regress. Branch predecessor assumptions (`preds` order, sizes) are strict. Incorrect restore decisions can silently miscompile divergent CF.
- Study notes: Trace per-block flow in order: `add_coupling_code()` -> `process_instructions()` -> `add_branch_code()`. Pay special attention to `info.exec` stack depth and `mask_type_loop` interactions.

### [sources/graphics/mesa/src/amd/compiler/aco_insert_fp_mode.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_insert_fp_mode.cpp)
- Purpose: Backward dataflow pass that inserts FP mode programming (`round`, `denorm`, fp16 overflow behavior) only where required.
- Important symbols/configuration: `mode_field`, `fp_mode_state` (`fields`, `required`, `join()`), `set_mode()`, `instr_default_needs()`, `emit_set_mode_block()`, `insert_fp_mode()`.
- Dependencies: ALU metadata (`instr_info.alu_opcode_infos`), `float_mode` in blocks/program config, gfx-level differences (`GFX10+` split round/denorm ops vs legacy `s_setreg_imm32_b32`), VMEM atomic special-casing.
- Integration role: Runs late (`if (program->needs_fp_mode_insertion)`) after HW lowering and before waitcnt insertion.
- Risks: Join logic is subtle at merges/loops; wrong `required` masking can over-set/under-set mode. Entry-block assumptions about command-stream defaults are stage-dependent. Pseudo opcode rewrites (e.g., `p_v_cvt_*`) depend on exact mode staging.
- Study notes: Validate loop-header re-entry behavior (`last_set[]`) and call/return default reset path (`s_call_b64`, etc.). Also review duplicated condition checking `v_fma_mixlo_f16` twice in `instr_default_needs()`.

### [sources/graphics/mesa/src/amd/compiler/aco_insert_waitcnt.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_insert_waitcnt.cpp)
- Purpose: Tracks outstanding memory/export/sendmsg events and emits minimal `s_wait*`/`s_waitcnt_depctr` to satisfy register and memory-order hazards.
- Important symbols/configuration: `wait_event`, `counter_type`, `wait_entry`, `target_info`, `barrier_info`, `wait_ctx`, plus core routines `kill()`, `gen()`, `handle_block()`, `insert_waitcnt()`.
- Dependencies: `aco_ir` sync helpers (`get_sync_info()`, `is_atomic_or_control_instr()`), hardware-level counter model (GFX generation-specific counter/event mapping), clause formation via `should_form_clause()`.
- Integration role: Late backend safety/perf pass before NOP/delay-alu/clause finalization.
- Risks: Under-wait = correctness bugs; over-wait = major performance loss. Complex logical vs linear predecessor joins and loop fixed-point iteration can be brittle. Barrier deferral (`setup_barrier`/`finish_barriers`) is correctness-critical under mixed scopes/storage classes.
- Study notes: Start with `target_info` event-to-counter mapping, then `kill()` (consumption/waits), then `gen()` (production of new pending events). GFX12 split counters (`sample`, `bvh`, `km`) significantly alter behavior.

### [sources/graphics/mesa/src/amd/compiler/aco_interface.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_interface.cpp)
- Purpose: Public-facing compile orchestration for full shaders and shader parts; drives pass pipeline, assembly emission, disassembly capture, and callback output.
- Important symbols/configuration: `aco_postprocess_shader()`, `aco_compile_shader()`, `aco_compile_shader_part()`, `aco_compile_vs_prolog()`, `aco_compile_ps_epilog()`, `aco_compile_trap_handler()`, `aco_get_codegen_flags()`, `aco_is_gpu_supported()`.
- Dependencies: Most compiler passes (CFG/SSA/lowering/RA/scheduling/exec mask/fp mode/waitcnt), memstream utilities for IR/disasm capture, callback ABI.
- Integration role: Central pipeline definition; pass ordering here defines backend semantics and performance.
- Risks: Pass-order coupling is high (e.g., `disable_wqm` before fp/waitcnt, waitcnt after lowering). Different entry points (full shader vs prolog/epilog/trap) intentionally run different subsets; divergence can hide bugs.
- Study notes: Use this file as the canonical pass timeline when reasoning about where a transformation must happen.

### [sources/graphics/mesa/src/amd/compiler/aco_interface.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_interface.h)
- Purpose: C ABI surface for ACO compilation entry points and callback contracts.
- Important symbols/configuration: `aco_callback`, `aco_shader_part_callback`, compile entry declarations (`aco_compile_shader`, prolog/epilog/trap), support helpers (`aco_get_codegen_flags`, `aco_is_gpu_supported`, `aco_print_asm`).
- Dependencies: Shared ABI structs from `aco_shader_info.h`, `ac_shader_debug_info.h`, `amd_family.h`, NIR defs.
- Integration role: Boundary between driver/frontend and ACO backend.
- Risks: Signature drift vs implementation can break consumers; callback ownership/lifetime expectations are implicit and must remain stable.
- Study notes: Treat this as ABI; changes require synchronized consumer updates and compatibility review.

### [sources/graphics/mesa/src/amd/compiler/aco_ir.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_ir.cpp)
- Purpose: Core IR/runtime support: global init/debug flags, target/program initialization, instruction creation/allocation, sync/wait semantics, and opcode capability utilities.
- Important symbols/configuration: `init()/init_program()`, `debug_flags`, sync helpers (`is_atomic_or_control_instr()`, `get_sync_info()`), transform helpers (`can_use_SDWA/DPP`, `convert_to_SDWA/DPP`), wait machinery (`wait_imm`, `parse_depctr_wait()`), allocator (`create_instruction()`), scratch descriptor loader (`load_scratch_resource()`).
- Dependencies: `aco_builder`, `aco_shader_info`, AMD register/descriptor headers, debug option parsing.
- Integration role: Foundational library used by almost every backend pass; defines many architectural rules and helper semantics consumed by waitcnt/exec/fp passes.
- Risks: High hardware-conditional complexity across GFX6-GFX12; small logic errors have broad impact. Non-obvious helper semantics merit verification (example: `is_cmpx()` currently returns `!get_cmp_info(...)`).
- Study notes: For backend behavior questions, first identify whether logic lives here (generic helper) or in pass-specific files; many “policy” decisions are centralized in these utility predicates.

