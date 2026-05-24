# Research: sources/graphics/mesa/src/amd/compiler/aco_lower_to_hw_instr.cpp

Source group: `group-020715-51adf63e46d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/amd/compiler/aco_lower_to_hw_instr.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_lower_to_hw_instr.cpp)

- **Purpose**
  - Implements ACO’s “lower pseudo IR to hardware ISA” pass (`lower_to_hw_instr`), converting pseudo ops (`p_*`) into concrete SALU/VALU/DS/MIMG instructions.
  - Finalizes architecture-specific behavior across GFX generations (GFX6–GFX12), then marks `program->progress = after_lower_to_hw`.

- **Important symbols/configuration**
  - `lower_context`: per-block lowering state (`Program*`, `Block*`, output instruction buffer).
  - `gfx9_pops_done_msg_bounds`: computes where `s_sendmsg(MSG_ORDERED_PS_DONE)` must be injected for POPS/interlock correctness on pre-GFX11.
  - Copy engine: `copy_operation`, `handle_operands`, `do_copy`, `do_swap`, `try_coalesce_copies`, `split_copy`.
  - Reduction/scan lowering: `emit_reduction`, `emit_dpp_op`, `emit_int64_op`, `get_reduce_opcode`.
  - Permute emulation paths:
    - `emit_bpermute_shared_vgpr` (GFX10 wave64 workaround),
    - `emit_bpermute_permlane` (GFX11 wave64),
    - `emit_bpermute_readlane` (fallback emulation).
  - Scratch init: `hw_init_scratch`, and pseudo lowering of `p_init_scratch`.
  - Image strict-WQM lowering: `lower_image_sample` repacks MIMG operands / NSA form and preserves exact/wqm masks.
  - Heavy feature gates: `program->gfx_level`, `wave_size`, `workgroup_size`, `has_pops_overlapped_waves_wait`, `has_call`, `config->scratch_bytes_per_wave`, `fp_mode`.

- **Dependencies**
  - Core ACO IR/builder APIs: `aco_builder.h`, `aco_ir.h`.
  - AMD register/opcode constants: `common/amdgfxregs.h`.
  - Relies on prior passes to set pseudo instructions, block kinds, masks, temporary assignments, and program config.

- **Integration role**
  - Central late-lowering stage between high-level ACO pseudo IR and schedulable hardware instructions.
  - Rewrites control-flow-sensitive constructs (early exit blocks, `p_end_with_regs` exit fixup), data movement, reductions, barrier ops, calls, interpolation, exports, and scratch setup.
  - Ensures side conditions needed by later passes like waitcnt insertion, RA assumptions, and execution mask semantics.

- **Risks / subtle points**
  - POPS done-msg placement is conservative and top-level-block based; correctness depends on dominance/post-dominance assumptions and early-exit handling.
  - Extensive EXEC/VCC/SCC manipulation; preservation bugs can silently corrupt control flow or predicates.
  - Many generation-specific fast paths and emulations (DPP/SDWA/permlane/shared VGPR) are fragile to ISA changes.
  - Copy/swap cycle resolution is complex and byte-granular; overlap/self-intersection paths are high regression risk.
  - Sub-dword and literal-constant handling has many edge cases (NaN/denorm behavior, inline-constant constraints, byte offsets).

- **Study notes**
  - Read in this order: `lower_to_hw_instr` dispatcher -> copy subsystem -> reduction subsystem -> bpermute/permlane emulation -> image/sample lowering -> scratch/call lowering.
  - Track invariants explicitly while reading: exec save/restore, temp aliasing constraints, register-class assumptions (`sgpr/vgpr/linear vgpr`).
  - Cross-check architecture branches (`>= GFX10`, `>= GFX11`, `>= GFX12`) against opcode availability and comments for intent.

## [sources/graphics/mesa/src/amd/compiler/aco_nir_call_attribs.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_nir_call_attribs.h)

- **Purpose**
  - Defines shared enum contracts for NIR-to-ACO callable shader metadata: call ABI kinds, function/parameter attributes, system args, and fixed argument index layouts for RT/traversal/hit/miss/CPS functions.

- **Important symbols/configuration**
  - `enum aco_nir_call_abi`: ABI class (`RT_RECURSIVE`, `TRAVERSAL`, `AHIT_ISEC`).
  - `enum aco_nir_function_attribs`: bit flags for ABI mask, divergent calls, and `NORETURN`.
  - `enum aco_nir_parameter_attribs`: currently `DISCARDABLE` parameter semantics.
  - Argument index enums:
    - Base RT args (`aco_nir_rt_function_arg`),
    - Stage-specific extensions (`raygen`, `traversal`, `ahit_isec`, `chit_miss`, `cps`).
  - Several enums intentionally extend prior ones via starting values (`= RT_ARG_COUNT`, `= RAYGEN_ARG_COUNT`).

- **Dependencies**
  - Header-only ABI definition; consumed by call lowering/ABI setup code in NIR/ACO pipeline.
  - No direct includes here; relies on consistent inclusion order and enum consumers elsewhere.

- **Integration role**
  - Serves as a stable positional ABI map so callers/callees agree on argument slots and function behavior flags across ray tracing callable paths.

- **Risks / subtle points**
  - Reordering or inserting enum members in the middle is ABI-breaking.
  - Bit packing in `aco_nir_function_attribs` depends on mask/flag layout (`ABI_MASK` low bits, attributes in higher bits).
  - Aliased entries (for heap resource/sampler) require consumers to respect semantic aliases, not just names.

- **Study notes**
  - Treat this file as ABI spec, not implementation detail.
  - When extending, prefer append-only changes and audit all switch/array-index consumers.
  - Verify any new attribute bit does not overlap existing mask/flags.

