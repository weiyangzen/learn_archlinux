# Research: sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_insn.c

Source group: `group-021146-ba0bad11dc67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_insn.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_insn.c)

- **Purpose**
  - Core TGSI-to-SVGA shader instruction translator/emitter for the Gallium `svga` driver.
  - Converts TGSI opcodes/registers/immediates into SVGA3D bytecode, including many multi-instruction emulation paths for unsupported or restricted ops.
  - Handles shader prologue/epilogue fixups for VS/PS semantic differences (clip space, depth/position, color routing, two-sided lighting, frontface, point-sprite texcoord inversion, etc.).

- **Important symbols/configuration**
  - Opcode/file translation: `translate_opcode`, `translate_file`, `translate_src_register`, `translate_dst_register`.
  - Emission primitives: `emit_src`, `emit_dst`, `emit_op{1..4}`, `submit_op{0..4}`, `emit_repl`.
  - Temp lifecycle: `get_temp`, `release_temp`, `reset_temp_regs`.
  - Helper constant creation: `create_common_immediate`, `create_loop_const`, `create_arl_consts`, plus getters like `get_zero_immediate`, `get_one_immediate`, `get_loop_const`.
  - Control flow: `emit_if/else/endif`, `emit_bgnloop/endloop/brk`, `emit_call`, `emit_bgnsub`, `emit_end`.
  - Complex opcode lowering: `emit_div`, `emit_dp2`, `emit_cmp`, `emit_tex`, `emit_deriv`, `emit_trunc_round`, `emit_log`, `emit_exp`, `emit_lit`, `emit_pow`, `emit_sqrt`, etc.
  - Front-door: `svga_shader_emit_instructions()` performs parse, declaration/immediate handling, helper injection, per-instruction translation, and final `RET/END`.

- **Dependencies**
  - TGSI infrastructure: `tgsi_parse`, token structures/opcodes, declaration translation (`svga_translate_decl_sm30`).
  - SVGA emit/util layer: `svga_tgsi_emit.h` helpers (`inst_token`, `dst_register`, `src_register`, bytecode dword emission).
  - Utility modules: `u_math`, `u_memory`, `u_pstipple` (fragment stipple shader rewrite).
  - Shader-key/runtime state from `svga_shader_emitter` (`key`, `info`, `input_map/output_map`, texture metadata, hw temp/const counters, branching depth).

- **Integration role**
  - Sits between Gallium TGSI IR and SVGA command stream shader definition.
  - Encodes hardware restrictions into lowering decisions (single const/input source per instruction class, scalar-only ops, derivative restrictions in dynamic branching, PS/VS instruction set asymmetries).
  - Cooperates with declaration stage and postamble logic to guarantee final outputs match SVGA/D3D expectations.

- **Risks / sharp edges**
  - Heavy stateful behavior (`emit` fields/counters/maps) means ordering bugs are easy to introduce.
  - Several workaround paths depend on shader key flags; incorrect key population can silently miscompile.
  - Potential code issues worth auditing:
    - `submit_op4`: `type3` is read from `src2` (`type3 = ...src2...`) instead of `src3`.
    - `create_arl_consts`: switch writes `emit->arl_consts[i + 0].swizzle` in all cases, likely intended `i + j`.
    - `svga_shader_emit_helpers` VS branch condition appears suspicious: `if (!emit_adjusted_vertex_attribs(emit) || emit->key.vs.adjust_attrib_w_1) return false;`.
  - Temp handling is intentionally opportunistic (`reset_temp_regs` each parsed token), so incorrect cross-instruction temp assumptions will break.

- **Study notes**
  - Read this file in three passes: register translation, generic submit/emission constraints, then opcode-specific lowerings.
  - Track `dynamic_branching_level` carefully; it gates texture LOD and derivative behavior.
  - Build a map of “TGSI opcode -> lowering strategy” for debugging shader miscompiles.
  - For regressions, first inspect helper-constant creation predicates (`needs_to_create_*`) and pre/postamble routing of outputs.

---

## [sources/graphics/mesa/src/gallium/drivers/svga/svga_winsys.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/svga/svga_winsys.h)

- **Purpose**
  - Defines the SVGA winsys interface contract between Gallium `svga` driver code and backend/platform-specific winsys implementation.
  - Central ABI-like header for context/screen operations, resource lifetimes, relocations, command submission, fences, guest-backed objects, and capability flags.

- **Important symbols/configuration**
  - Usage/reloc/fence/query/hint flags: `SVGA_BUFFER_USAGE_*`, `SVGA_RELOC_*`, `SVGA_FENCE_FLAG_*`, `SVGA_QUERY_FLAG_*`, `SVGA_HINT_FLAG_*`, `SVGA_SURFACE_USAGE_*`.
  - Stats enums/macros: `enum svga_stats_count`, `enum svga_stats_time`, `SVGA_STATS_*_NAMES`, timeframe struct.
  - `struct svga_winsys_context` function table:
    - Command buffer reservation/commit/flush.
    - Relocation APIs (`surface_relocation`, `region_relocation`, `shader_relocation`, `mob_relocation`, etc.).
    - Map/unmap for GB surfaces, GB shader lifecycle, resource rebind, query bind.
    - Runtime fields (`cid`, hints, imported fence fd, counters, `last_command`, retry flag).
  - `struct svga_winsys_screen` function table:
    - Device caps/version/fd, context create.
    - Surface and buffer lifecycle, sharing/export (`surface_from_handle`, `surface_get_handle`).
    - Fence operations (`signalled`, `finish`, fd import/export/sync).
    - GB shader/query lifecycle and stats/host logging callbacks.
    - Capability booleans (`have_vgpu10`, `have_sm4_1`, `have_sm5`, `have_gl43`, command support flags, device id).

- **Dependencies**
  - VMware SVGA register/type headers: `svga3d_types.h`, `svga_reg.h`, `svga3d_reg.h`.
  - Gallium interfaces: `pipe_screen`, `pipe_context`, `pipe_resource`, `pipe_fence_handle`, `pipe/p_defines.h`.
  - Utility/debug and stats glue: `util/compiler.h`, `util_debug_callback`, `svga_mksstats.h`.

- **Integration role**
  - Establishes strict callback surface for all SVGA driver subsystems (resource manager, command emitter, shader manager, query/fence path).
  - Enables multiple winsys backends to plug in while keeping core driver logic backend-agnostic.
  - Exposes feature/capability toggles consumed by higher-level SVGA driver code for conditional paths.

- **Risks / sharp edges**
  - Call-order constraints are explicit for relocation methods; violating order can corrupt command interpretation.
  - Multiple low-level contracts are implicit (e.g., map retry/rebind semantics, MOB offset restrictions); misuse can cause subtle sync/data hazards.
  - Feature booleans are numerous; inconsistent initialization can cause wrong command paths or missing fallbacks.
  - As a function-pointer interface, null/unimplemented callbacks are catastrophic unless guarded by capability checks.

- **Study notes**
  - Treat this file as the winsys contract checklist when tracing bugs across driver/winsys boundary.
  - Cross-reference each callback with its implementation site to understand synchronization and error propagation.
  - For performance investigations, start with stats callbacks and relocation/fence paths; they expose core submission costs.

