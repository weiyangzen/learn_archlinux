# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_fs_saturate_propagation.cpp

Source group: `group-021498-7e6808d815c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_reg_allocate.cpp`
- **Purpose:** Core FS register allocation path: trivial linear assignment, full interference-graph coloring, spill selection/insertion, and final VGRF→HW GRF rewrite.
- **Important symbols/config:** `elk_fs_reg_alloc` state machine; `elk_alloc_reg_set()` register classes (including `aligned_bary_class`); payload liveness via `calculate_payload_ranges()`; hacks: `first_mrf_hack_node`, `grf127_send_hack_node`; spill controls `allow_spilling`, `spill_all`, `compiler->spilling_rate`.
- **Dependencies:** `util/register_allocate.h` RA graph/classes; FS CFG + liveness (`fs_live_variables`); hardware traits (`intel_device_info`, `reg_unit`, `ELK_MAX_GRF/MRF`); opcode-specific helpers (`regs_read/written`, send/scratch opcodes).
- **Integration role:** Sits between IR optimization and codegen; mutates IR (adds scratch read/write, rewrites operands, updates `alloc.count`, `grf_used`, scratch usage), and invalidates analyses after spill.
- **Risks:** Architecture-specific constraints are dense (PLN alignment, SIMD16 overlap hazards, EOT/send placement, MRF spill window); spill insertion without full liveness recompute relies on careful IP bookkeeping; wrong interference edges can cause hangs/artifacts.
- **Study notes:** Trace flow: `build_interference_graph()` → `ra_allocate()` loop → `spill_reg()` fallback → `assign_reg()` rewrite. Compare payload lifetime treatment inside loops and SEND-special cases.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_register_coalesce.cpp`
- **Purpose:** Eliminates MOV / LOAD_PAYLOAD copies by coalescing src/dst VGRFs when live-range and write-read safety allow.
- **Important symbols/config:** `is_coalesce_candidate()`, `is_nop_mov()`, `can_coalesce_vars()`; batching logic over channel slices (`dst_reg_offset`, `mov[]`, `channels_remaining`).
- **Dependencies:** Requires live variable mapping (`live.var_from_vgrf`, `live.start/end`), CFG scan, overlap tests (`regions_overlap`), VGRF allocator metadata (`alloc.sizes`).
- **Integration role:** Early-mid optimization pass reducing move count and register pressure before allocation; updates live intervals for merged vars and removes NOPs, then invalidates instruction analysis.
- **Risks:** Correctness hinges on subtle intersection checks (especially writes before/after copy in same block); partial overlaps or duplicated channel copies intentionally disable coalesce.
- **Study notes:** Focus on the two interference cases in `can_coalesce_vars()` and conditional-modifier preservation path (MOV rewritten to null-dst cmod form).

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_saturate_propagation.cpp`
- **Purpose:** Pushes `MOV.sat` saturation backward onto producer instructions so MOV becomes plain copy (or removable by coalescing).
- **Important symbols/config:** `opt_saturate_propagation_local()` reverse block walk; producer filters (`can_do_saturate()`, partial-write/type/flags checks); negate folding for `MUL/MAD/ADD`.
- **Dependencies:** Live-variable end IP (`live.end`), block-local reverse scans, overlap detection, device-specific flag behavior (`flags_written`, SEL exception).
- **Integration role:** Synergizes with register coalescing by simplifying post-producer MOVs and reducing extra instructions.
- **Risks:** Flag side effects and type conversion legality are critical; negative-source rewriting with immediates can fail and must bail cleanly.
- **Study notes:** Read together with coalescing pass to see intended two-step optimization pipeline (`MOV.sat` rewrite then copy removal).

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_sel_peephole.cpp`
- **Purpose:** Converts IF/ELSE blocks containing parallel MOVs into predicated SELs.
- **Important symbols/config:** `MAX_MOVS`, `count_movs_from_if()`, strict pair checks (same dst/exec/group/writemask/type, no cmod/partial write), immediate handling workaround for SEL source restrictions.
- **Dependencies:** CFG shape assumptions (IF at block end, discover ELSE child block), FS builder insertion APIs, predicate transfer via `set_predicate_inv`.
- **Integration role:** Control-flow simplification + instruction count reduction, often improving scheduling and register pressure.
- **Risks:** Pass is intentionally conservative; wrong block pairing or mismatched MOV metadata would miscompile.
- **Study notes:** Useful to inspect with generated CFG dumps: this pass depends on canonical IF/ELSE layout and consecutive leading MOV runs.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_thread_payload.cpp`
- **Purpose:** Defines/derives per-stage thread payload register layout (VS/TCS/TES/GS/FS/CS) and helper loads (e.g., subgroup id).
- **Important symbols/config:** Stage payload classes (`elk_*_thread_payload`), FS setup split by `setup_fs_payload_gfx4()` vs `setup_fs_payload_gfx6()`, `wm_iz_table`-driven depth/stencil payload behavior, GS push/pull handle policy.
- **Dependencies:** Stage prog_data/key structs, dispatch width and `reg_unit`, hardware gen branches, NIR stage info (e.g., outputs/depth usage).
- **Integration role:** Establishes `first_non_payload_grf` boundary and fixed-register semantics consumed by interpolation setup, register allocation payload pinning, and message emission.
- **Risks:** Payload layout must exactly match hardware thread payload contracts; table-driven Gfx4 behavior is easy to regress; dispatch-width-dependent register counts affect RA headroom.
- **Study notes:** For FS, map each `prog_data->uses_*` bit to added registers and track `source_depth_to_render_target` / `runtime_check_aads_emit` side effects.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_validate.cpp`
- **Purpose:** Debug-only invariant checker for FS IR and selected instruction semantics.
- **Important symbols/config:** `fsv_assert*` macros with fatal diagnostics; checks for SEND/MOV form, 3-src type coherence, pre-Gfx10 source restrictions, VGRF bounds (`regs_read/written` vs `alloc.sizes`).
- **Dependencies:** CFG validator, opcode/type helpers, register allocation state (`grf_used`) to gate stricter checks post-RA.
- **Integration role:** Safety net during pass development; catches invalid IR before codegen.
- **Risks:** Disabled in `NDEBUG`, so release builds rely on test coverage; diagnostic quality depends on instruction dump clarity.
- **Study notes:** Great entry point for backend invariants: each assert documents an implicit contract other passes must preserve.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_visitor.cpp`
- **Purpose:** Central FS backend visitor utilities: interpolation setup, alpha test, FB/URB writes, fences, CS terminate, and constructor/init wiring.
- **Important symbols/config:** `emit_interpolation_setup_gfx4/gfx6`, `emit_fb_writes()`, `emit_urb_writes()`, `emit_urb_fence()`, `emit_cs_terminate()`, payload-dependent helpers (`fetch_payload_reg`, `fs_payload()`), dispatch limits (`limit_dispatch_width`).
- **Dependencies:** FS builder APIs, payload metadata, prog_data/key/NIR state, hardware generation constraints (regioning, send requirements, depth write restrictions).
- **Integration role:** Bridges high-level FS semantics to backend IR sequences and message sends, feeding later optimization/RA/codegen.
- **Risks:** Heavy generation-specific branching and message construction complexity; subtle correctness around EOT, depth, interpolation mode swaps, and payload/header assumptions.
- **Study notes:** Follow dataflow from payload setup → interpolation vars (`delta_xy`, `pixel_z`) → output message construction to understand end-to-end FS lowering.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_gfx6_gs_visitor.cpp`
- **Purpose:** Gfx6-specific GS backend implementing buffered EmitVertex/EndPrimitive, deferred URB writes, FF_SYNC handling, and transform feedback (SOL).
- **Important symbols/config:** `emit_prolog()`, `gs_emit_vertex()`, `gs_end_primitive()`, `emit_thread_end()`, `emit_snb_gs_urb_write_opcode()`, `xfb_write()/xfb_program()`, buffered array `vertex_output`.
- **Dependencies:** Inherits `vec4_gs_visitor`; relies on Gfx6 URB/FF_SYNC protocol, MRF-based messaging, GS prog_data topology/xfb bindings, payload mapping.
- **Integration role:** Specialized GS path for Gen6 where URB synchronization constraints require algorithm-first, write-later execution model.
- **Risks:** Complex control flow and message sequencing; incorrect COMPLETE/UNUSED/EOT flags can hang hardware; careful MRF budgeting needed to avoid spill/read conflicts.
- **Study notes:** Reconstruct lifecycle: collect vertex outputs in scratch-like array, then at thread end run FF_SYNC + per-vertex URB streaming + final EOT.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_gfx6_gs_visitor.h`
- **Purpose:** Declares `gfx6_gs_visitor` specialization and private state for buffered GS emission and XFB.
- **Important symbols/config:** Overridden hooks (`emit_prolog`, `emit_thread_end`, `gs_emit_vertex`, `gs_end_primitive`, `setup_payload`); helper APIs (`xfb_*`, `emit_snb_gs_urb_write_opcode`); member regs (`vertex_output_offset`, `first_vertex`, `prim_count`, etc.).
- **Dependencies:** `elk_vec4_gs_visitor` base and vec4 backend types.
- **Integration role:** Interface contract tying Gen6 GS implementation into common visitor framework.
- **Risks:** Header/implementation drift can break virtual dispatch behavior or state assumptions.
- **Study notes:** Read with `.cpp`; the member list maps almost one-to-one to the runtime state machine.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_gram.y`
- **Purpose:** Bison grammar for ELK assembly parser/assembler frontend, generating encoded instructions via `elk_codegen`.
- **Important symbols/config:** Token/union definitions, instruction production rules (unary/binary/ternary/send/flow), option handling (`add_instruction_option`), label bookkeeping (`add_label`), encoding helpers (`i965_asm_*`).
- **Dependencies:** Lexer + global assembler state (`p`, labels, warnings/errors), ISA encode helpers in `elk_asm.h` / EU APIs, generation checks for feature legality.
- **Integration role:** Translates textual assembly into instruction stream with architecture-specific field settings.
- **Risks:** Grammar actions contain substantial semantic logic; gen-conditional branches are easy to desync with ISA evolution; some opcodes marked unhandled.
- **Study notes:** Best studied by instruction class: parse rule → helper emit call → post-fix bitfield setters/options.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_inst.h`
- **Purpose:** Low-level hardware instruction bitfield API for 128-bit EU instructions and 64-bit compacted form.
- **Important symbols/config:** `elk_inst` / `elk_compact_inst`; macros `F/FF/F8/FC` for per-gen field accessors; send/flow-control/message descriptor helpers; immediate setters/getters; opcode encode/decode wrappers.
- **Dependencies:** `intel_device_info` generation data, opcode/type mapping utilities (`elk_isa_info`, `elk_reg_type`), strict assertions on field ranges.
- **Integration role:** Fundamental ABI layer used by assembler, disassembler, codegen, and validation.
- **Risks:** Any bit-position error corrupts machine code silently; many fields are generation-dependent and assert-gated, so wrong devinfo usage can misencode.
- **Study notes:** Understand the accessor macro pattern first, then focus on high-impact domains: flow control (`jip/uip`), SEND descriptors, src/dst type/file packing.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_interpolation_map.c`
- **Purpose:** Populates FS VUE-slot interpolation modes from NIR input variables and VUE mapping.
- **Important symbols/config:** `elk_setup_vue_interpolation()`, helper `gfx4_frag_prog_set_interp_modes()`, flags `contains_flat_varying` / `contains_noperspective_varying`, special handling for `VARYING_SLOT_POS` and back-face colors.
- **Dependencies:** `nir_shader` input variables, `intel_vue_map` slot mapping, GLSL attribute slot counting.
- **Integration role:** Feeds FS interpolation setup and SF/program-data decisions for coordinate interpolation behavior.
- **Risks:** Incorrect slot mapping or duplicate-mode handling can break shading correctness; debug dump path is compile-time disabled (`debug = false`).
- **Study notes:** Verify how `interp_mode[slot]` is only set from `INTERP_MODE_NONE` to avoid later overrides.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_ir.h`
- **Purpose:** Core backend IR type definitions for registers and instructions shared across backends.
- **Important symbols/config:** `elk_backend_reg` wrapper (offset-aware virtual regs, equality predicates), `elk_backend_instruction` fields (opcode, exec/group, send metadata, predicates, side-effect flags), `MAX_VGRF_SIZE` macro with gen-dependent cap.
- **Dependencies:** Underlying `elk_reg`, list node infra, compiler/device enums/types.
- **Integration role:** Canonical IR contract consumed by optimization passes, RA, and codegen.
- **Risks:** Many semantics are encoded as flags/fields rather than types; misuse (e.g., wrong `size_written`, predicate flags) can invalidate analyses and RA assumptions.
- **Study notes:** Treat this as the schema reference when reading passes; most transformations mutate only this structure.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_ir_allocator.h`
- **Purpose:** Minimal dynamic allocator tracking VGRF allocations, sizes, and cumulative offsets.
- **Important symbols/config:** `simple_allocator::allocate(size)` grows arrays, records `sizes[]`, `offsets[]`, updates `count` and `total_size`.
- **Dependencies:** Utility macros and C allocation APIs.
- **Integration role:** Backend-wide VGRF namespace manager used before physical register assignment.
- **Risks:** No deallocation/compaction support by design; consumers must handle monotonic growth and alignment choices externally.
- **Study notes:** Keep distinction clear: `count` = number of virtual regs, `total_size` = scalar allocation units.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_ir_analysis.h`
- **Purpose:** Generic lazy analysis cache/invalidation framework tied to explicit dependency classes.
- **Important symbols/config:** `analysis_dependency_class` bitmask taxonomy; template `elk_analysis<T,C>` with `require()` lazy construction and `invalidate()` dependency-filtered drop.
- **Dependencies:** Analysis result type `T` must implement constructor from closure `C`, `dependency_class()`, and `validate()`.
- **Integration role:** Shared mechanism for liveness/regpressure/performance analyses to stay coherent across mutating passes.
- **Risks:** Under-invalidation leads to stale analysis usage; correctness relies on passes signaling the right dependency bits.
- **Study notes:** When reading any optimization pass, check its `invalidate_analysis(...)` call against this dependency model.

