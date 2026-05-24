# Research: sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_vs_prolog.cpp

Source group: `group-020725-b14862b667a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_vs_prolog.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_vs_prolog.cpp)

- **Purpose**
  - Implements AMD ACO vertex-shader prolog instruction selection (`select_vs_prolog`): loads vertex attributes from bound vertex buffers, computes per-attribute fetch indices (vertex/instance/divisor-based), handles format quirks, then jumps to the main shader entry PC.

- **Important symbols / configuration**
  - `select_vs_prolog(...)`: main builder for the prolog program, including SGPR/VGPR planning, descriptor loads, attribute fetches, format fixups, waits, and `s_setpc_b64` tail jump.
  - `load_vb_descs(...)`: SGPR-limited descriptor batch loader using `s_load_dwordx{4,8,16}`.
  - `wait_for_smem_loads(...)`, `wait_for_vmem_loads(...)`: gfx-level-specific wait lowering (`s_waitcnt` vs `s_wait_kmcnt`/`s_wait_loadcnt` on GFX12+).
  - `calc_nontrivial_instance_id(...)`: computes instance-rate fetch index for nontrivial divisors using loaded divisor params and gfx-specific instruction sequences (SDWA path on GFX8-10).
  - Unaligned path:
    - `load_unaligned_vs_attrib(...)`
    - `convert_unaligned_vs_attrib(...)`
    - `convert_current_unaligned_vs_attribs(...)`
    - `UnalignedVsAttribLoad{,State}`
  - `is_last_attribute_large(...)`: detects 64-bit multi-component slot accounting edge case.
  - Key masks/flags from `aco_vs_prolog_info`: `misaligned_mask`, `unaligned_mask`, `instance_rate_inputs`, `zero_divisors`, `nontrivial_divisors`, `post_shuffle`, `alpha_adjust_lo/hi`.

- **Dependencies**
  - ACO IR/build infrastructure: `aco_builder.h`, `aco_instruction_selection.h`, `aco_ir.h`.
  - AMD register/format definitions: `amdgfxregs.h`, `ac_vtx_format_info`, `ac_get_vtx_format_info_table(...)`, `ac_shader_args`.
  - Heavily depends on `program->gfx_level`, wave size, SGPR/VGPR limits, and HW-stage-specific quirks (`has_ls_vgpr_init_bug`).

- **Integration role**
  - Sits in compiler backend prolog generation for VS/related merged stages.
  - Consumes ABI-style shader args and `pinfo` metadata prepared earlier in the pipeline.
  - Produces finalized prolog machine-IR with resource counts (`num_vgprs`, `num_sgprs`) and sets compilation progress to `after_lower_to_hw`.

- **Risks / tricky points**
  - Register pressure/placement complexity (`get_next_vgpr`, `vgpr_offset`, overflow scratch handling) can cause subtle allocation regressions.
  - Correctness depends on precise wait placement around SMEM/VMEM and deferred unaligned conversions.
  - Many gfx-generation special cases (GFX6-12 behavior, SDWA usage, GFX12 offset semantics) are easy to break in refactors.
  - Attribute slot accounting for large 64-bit formats and `misaligned_mask` interplay is nontrivial.
  - Alpha adjust fixups for `2_10_10_10` are format/era-sensitive.

- **Study notes**
  - Trace data flow from `pinfo` bitmasks into fetch-index choice and load opcode selection.
  - Validate how `ac_vtx_format_info` fields (`chan_byte_size`, `num_channels`, `hw_format`, `dst_sel`) drive both load shape and post-load conversion.
  - Cross-check producer of `nontrivial_divisors` payload consumed via `pinfo->inputs` SMEM loads.

