# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_dead_control_flow.cpp

Source group: `group-021490-cc693de0d844`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_asm.h`
- **Purpose:** Shared declarations for the ELK assembler frontend (lexer/parser globals, label tracking, per-instruction option structs).
- **Important symbols/config:** `yyparse/yylex/lex_text`; globals `p`, `errors`, `input_filename`; label lists `instr_labels`/`target_labels`; bitfield structs `condition`, `predicate`, `options`, `msgdesc`; label types `INSTR_LABEL_JIP/UIP`.
- **Dependencies:** ELK ISA/register/instruction headers, `intel_device_info`, Mesa `util/list.h`, C std headers.
- **Integration role:** Contract between parser/lexer and `elk_asm_tool` backend code emission and post-parse label fixup.
- **Risks:** Heavy global state; bitfield layout assumptions; manual label lifecycle management.
- **Study notes:** Track how `instr_label` and `target_label` are produced in parser rules, then consumed by postprocess label patching.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_asm_tool.c`
- **Purpose:** CLI assembler tool: parses text assembly, resolves labels, validates/optionally compacts, writes binary/hex/C-literal output.
- **Important symbols/config:** `output_type` enum; `i965_postprocess_labels()` JIP/UIP relocation logic by opcode/gen; `--gen`, `--type`, `--compact`, `--output`.
- **Dependencies:** Flex/Bison globals (`yyin`, `yyparse`), Intel device lookup (`intel_device_name_to_pci_device_id`), ELK codegen/disasm/validation/compaction.
- **Integration role:** Developer utility and test path for ELK ISA encoding correctness across generations.
- **Risks:** Output opened with `"w"` even for binary path; strict opcode-label expectations can fail on unexpected parser output; many globals and manual cleanup.
- **Study notes:** The most important behavior is gen-conditional branch offset encoding in `i965_postprocess_labels()`.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_cfg.cpp`
- **Purpose:** Builds and manipulates backend CFG from instruction lists, including logical/physical edges for SIMD divergence modeling.
- **Important symbols/config:** `elk_cfg_t` constructor CFG builder; `elk_bblock_t::add_successor/combine_with`; `remove_block`; `idom_tree` (Cooper-Harvey-Kennedy algorithm); `validate` (debug-only invariants).
- **Dependencies:** `elk_cfg.h`, backend shader/instruction types, Mesa exec-list and dynarray utilities.
- **Integration role:** Core control-flow substrate used by analyses/optimizations (dominance, dead control flow, liveness-sensitive passes).
- **Risks:** Complex edge-kind semantics (`logical <= physical`) can be misused; stack-based IF/DO matching assumes structured control flow; block removal rewiring is delicate.
- **Study notes:** Read DO/BREAK/CONTINUE/WHILE handling comments carefully; they explain why extra physical edges are required for correct interference/live-range behavior.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_cfg.h`
- **Purpose:** Public CFG/block/link data model plus traversal helpers/macros and C++ convenience APIs.
- **Important symbols/config:** `bblock_link_kind`; `elk_bblock_t`, `elk_cfg_t`; inline helpers (`bblock_*`, `cfg_*`); iteration macros (`foreach_block*`, `foreach_inst_in_block*`); `idom_tree` declaration.
- **Dependencies:** `elk_ir.h`, optional `elk_ir_analysis.h` for C++.
- **Integration role:** Shared interface used by backend passes in C/C++.
- **Risks:** Macro-based iteration is powerful but easy to misuse (`break` only exits inner loop in combined macros); C/C++ dual-path inlines can diverge subtly.
- **Study notes:** The edge membership rule (`l.kind <= k`) is fundamental and appears repeatedly in CFG logic.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_clip.h`
- **Purpose:** Shared definitions for fixed-function clip shader codegen.
- **Important symbols/config:** `elk_clip_compile` state (register allocations, key/prog_data, `vue_map`, tmp tracking, RHW workaround flags); `MAX_VERTS`; clip emit/util prototypes.
- **Dependencies:** `elk_compiler.h`, `elk_eu.h`.
- **Integration role:** Central struct/API consumed by line/tri/unfilled/point clip code generators and compile entrypoint.
- **Risks:** Static register planning with many aliases; correctness depends on consistent key bits (`nr_userclip`, interpolation modes, unfilled settings).
- **Study notes:** Understand `reg.vertex_src_mask` and `reg.clipdistance_offset`; they unify fixed-plane and user-plane handling.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_clip_line.c`
- **Purpose:** Generates clip-stage program for line primitives.
- **Important symbols/config:** `elk_clip_line_alloc_regs`; `clip_and_emit_line`; per-plane loop updates `t0/t1`; negative-RHW workaround path; emits two VUE vertices as line strip.
- **Dependencies:** clip utilities (`elk_clip_*`), primitive enums (`intel_prim.h`), EU codegen ops.
- **Integration role:** Selected by clip compiler when primitive is lines.
- **Risks:** Tight dependence on planemask semantics and predicate control; workaround-specific paths can hide edge cases.
- **Study notes:** Algorithm mirrors Liang-Barsky style parameter clipping; watch the branch on `dp1 < 0` and update of `t0/t1`.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_clip_point.c`
- **Purpose:** Point primitive clip program emitter (effectively no clipping work, just thread termination).
- **Important symbols/config:** `elk_emit_point_clip`.
- **Dependencies:** clip register allocation helper and kill-thread utility.
- **Integration role:** Minimal endpoint for point primitive in clip stage.
- **Risks:** Assumes no per-point clipping work is needed in this legacy path.
- **Study notes:** Good baseline for understanding clip thread termination flow.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_clip_tri.c`
- **Purpose:** Triangle clipping codegen, including polygon clipping against fixed/user planes and polygon emission.
- **Important symbols/config:** `elk_clip_tri_alloc_regs`; `elk_clip_tri_init_vertices`; `load_clip_distance`; `elk_clip_tri`; `elk_clip_tri_emit_polygon`; `elk_emit_tri_clip`; negative-RHW `elk_clip_test`.
- **Dependencies:** clip utilities, primitive enums, EU math/flow control instructions.
- **Integration role:** Main triangle clip path used by normal and unfilled modes.
- **Risks:** Very stateful pointer/list choreography (`inlist/outlist/freelist`), many predicates, and architecture-specific workarounds.
- **Study notes:** Map it to Sutherland-Hodgman: iterate planes, walk polygon edges, write new vertex list.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_clip_unfilled.c`
- **Purpose:** Handles unfilled triangle modes (line/point/cull), polygon offset, direction tests, BFC color copy, and conditional clipping.
- **Important symbols/config:** `compute_tri_direction`, `cull_direction`, `copy_bfc`, `compute_offset`, `emit_lines`, `emit_points`, `emit_unfilled_primitives`, `elk_emit_unfilled_clip`.
- **Dependencies:** clip tri/util code, primitive enums, VUE varying helpers.
- **Integration role:** Specialized clip-stage program when rasterization mode is not filled triangles.
- **Risks:** Complex state interactions (fill modes, offsets, edge flags, flat shading) can regress correctness if key flags mismatch pipeline state.
- **Study notes:** `need_direction` is the key gate that decides whether expensive orientation math is emitted.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_clip_util.c`
- **Purpose:** Common clip codegen helpers: temp register management, plane setup, vertex interpolation, URB emission, clipmask init, FF sync.
- **Important symbols/config:** `get_tmp/release_tmp`; `elk_clip_interp_vertex`; `elk_clip_emit_vue`; `elk_clip_kill_thread`; `elk_clip_init_clipmask`; `elk_clip_ff_sync` (gen5 path).
- **Dependencies:** EU message/send helpers, VUE map accessors from compiler headers.
- **Integration role:** Shared backbone for all clip emitters.
- **Risks:** Temp allocator is LIFO-sensitive; interpolation logic depends on `interp_mode` and noperspective handling; URB flags must be coherent (`ALLOCATE` vs `EOT`).
- **Study notes:** `elk_clip_interp_vertex` is the highest-value function to study for attribute correctness across interpolation modes.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_compile_clip.c`
- **Purpose:** Top-level builder for fixed-function clip programs from key + VUE map.
- **Important symbols/config:** `elk_compile_clip`; primitive dispatch to `elk_emit_*_clip`; `c.nr_regs = (num_slots+1)/2`; optional debug disassembly (`DEBUG_CLIP`).
- **Dependencies:** clip emitters, codegen init/compaction/program extraction, Intel debug flags.
- **Integration role:** Driver-facing entrypoint producing clip machine code + `elk_clip_prog_data`.
- **Risks:** Relies on key completeness; compaction post-pass could expose latent encoding issues.
- **Study notes:** This file is orchestration; behavior lives mostly in clip emitter units.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_compile_ff_gs.c`
- **Purpose:** Compiles fixed-function GS programs: Gen4/5 primitive decomposition and Gen6 stream-output (SOL/transform feedback).
- **Important symbols/config:** header manipulation helpers (`overwrite_header_dw2*`), `elk_ff_gs_emit_vue`, `elk_ff_gs_ff_sync`, `gfx6_sol_program`, primitive-specific emitters (`quads`, `quad_strip`, `lines`), main `elk_compile_ff_gs_prog`.
- **Dependencies:** compiler/EU/disasm, primitive enums, debug flags.
- **Integration role:** Bridges fixed-function pipeline requirements to generated GS assembly.
- **Risks:** Message sequencing correctness (SVB writes, commit/wait semantics, URB allocation) is critical; primitive-order/PV handling for strips is easy to break.
- **Study notes:** The Gen6 SOL path is the most subtle part, especially destination index remapping for reversed tristrips.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_compile_sf.c`
- **Purpose:** Compiles SF (setup function) programs for triangles/lines/points/unfilled variants, generating interpolation coefficients and setup URB writes.
- **Important symbols/config:** attribute mapping helpers (`vert_reg_to_*`, `get_varying`), flatshade/two-side color handlers, setup emitters (`elk_emit_tri_setup`, `line`, `point`, `point_sprite`, `anyprim`), predicate-mask handling.
- **Dependencies:** compiler/EU/disasm, primitive enums, VUE map and interpolation modes.
- **Integration role:** Legacy fixed-function stage producing per-primitive interpolation data consumed later by raster/FS.
- **Risks:** Predicate-mask bookkeeping is dense; computed jumps for flatshade/anyprim complicate maintenance; no compaction due to calculated jumps.
- **Study notes:** `calculate_masks()` and point sprite mask logic explain which attributes get perspective vs linear vs constant treatment.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_compiler.c`
- **Purpose:** Creates and configures `elk_compiler`, including ISA, register sets, stage scalarization policy, NIR lowering options, and relocation patching helpers.
- **Important symbols/config:** `elk_compiler_create`; `scalar_stage[]` policy; `int64/fp64` lowering option assembly; env option `INTEL_PRECISE_TRIG`; `has_negative_rhw_bug`; `elk_get_compiler_config_value`; `elk_write_shader_relocs`.
- **Dependencies:** NIR core/options, Intel debug flags, ELK reg-set allocators, device info.
- **Integration role:** Central compiler initialization used by all stage compilers.
- **Risks:** Device-version conditionals heavily affect generated code; config hash must track all behavior-affecting toggles to keep shader cache sound.
- **Study notes:** Follow how `nir_options` differ for scalar vs vector stages; this drives many backend assumptions.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_compiler.h`
- **Purpose:** Main public compiler API/types: compiler object, per-stage keys/prog_data, utility macros, compile entrypoints, and helper inlines.
- **Important symbols/config:** `struct elk_compiler`; all `*_prog_key` and `*_prog_data`; stage compile APIs (`elk_compile_vs/fs/...`, `elk_compile_clip/sf/ff_gs`); varying/VUE helpers; FS dispatch/barycentric helper inlines.
- **Dependencies:** device info, Mesa utility libs, shader enums, ISA info, threading primitives.
- **Integration role:** Contract between driver frontend and ELK backend compilation pipeline.
- **Risks:** Packed key structs compared by `memcmp` require strict padding discipline; many bitfields and stage-specific flags are easy to misconfigure.
- **Study notes:** Key/prog_data structures are the backbone of shader cache specialization and runtime packet programming.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_dead_control_flow.cpp`
- **Purpose:** Optimization pass removing structurally dead control flow (`IF/ELSE/ENDIF` simplifications).
- **Important symbols/config:** `elk_dead_control_flow_eliminate`; cases handled: drop `ELSE` before `ENDIF`, remove empty `IF..ENDIF`, invert IF predicate when eliminating `ELSE`.
- **Dependencies:** backend shader and CFG/block APIs.
- **Integration role:** CFG/instruction cleanup pass reducing unnecessary flow control and enabling block merging.
- **Risks:** Correctness depends on structured block boundaries and safe instruction removal/update of iteration pointer `__next`.
- **Study notes:** Good example of block-aware instruction mutation and analysis invalidation (`DEPENDENCY_BLOCKS | DEPENDENCY_INSTRUCTIONS`).

## `sources/graphics/mesa/src/intel/compiler/elk/elk_dead_control_flow.h`
- **Purpose:** Declaration of dead control-flow elimination pass.
- **Important symbols/config:** `bool elk_dead_control_flow_eliminate(elk_backend_shader *s);`
- **Dependencies:** `elk_shader.h`.
- **Integration role:** Lightweight header to wire optimization pass into pass pipelines.
- **Risks:** None in header itself; behavior risk is in implementation.
- **Study notes:** Pair directly with `.cpp`; no extra policy in header.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_debug_recompile.c`
- **Purpose:** Diagnostic logging of why shader recompiles occur by diffing old/new program keys.
- **Important symbols/config:** `elk_debug_key_recompile`; per-stage diff helpers (`debug_vs_recompile`, `debug_fs_recompile`, etc.); sampler/base key diff helpers; `check` macros.
- **Dependencies:** compiler key structs, perf log callback (`elk_shader_perf_log`).
- **Integration role:** Observability tool for cache misses/recompile churn analysis.
- **Risks:** Only logs fields explicitly checked; untracked differences appear as “something else”.
- **Study notes:** Useful map of “expected recompile drivers” per stage and a quick sanity check when tuning key size/specialization.

