# Research: sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_load_store_bitsize.c

Source group: `group-020817-824ac34c7054`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/compiler/qpu_schedule.c`
- **Purpose**: Core V3D QPU instruction scheduler. Builds a dependency DAG per block, chooses legal instructions, merges add/mul ops into single QPU instructions, handles hazards/delay slots (`thrsw`, branch), and rewrites uniform ordering.
- **Important symbols/config**:
  - `schedule_node`, `schedule_state`, `choose_scoreboard` hold DAG/hazard/scheduling state.
  - Dependency builders: `calculate_deps()`, `calculate_forward_deps()`, `calculate_reverse_deps()`.
  - Pair/merge logic: `qpu_merge_inst()`, `qpu_merge_raddrs()`, add↔mul conversion helpers.
  - Control-flow emission: `emit_thrsw()`, `emit_branch()`, `qpu_set_branch_targets()`.
  - Top-level entry: `v3d_qpu_schedule_instructions()`.
- **Dependencies**: `util/dag.h`, `util/list`, `v3d_compiler.h`, QPU helpers (`v3d_qpu_*` classification/packing functions), VIR instruction/block model (`qinst`, `qblock`).
- **Integration role**: Late backend phase after RA/lowering; sets final instruction order, pairing, branch offsets, uniform stream remap, and thread-switch placement constraints before validation/assembly emission.
- **Risks**:
  - Very dense hardware-rule encoding (TMU/TLB/VPM/SFU/thrsw/branch interactions) is regression-prone.
  - Cross-gen behavior split (`ver == 42` vs `>=71`) is extensive; new ISA quirks can break assumptions.
  - Heuristic pieces (`priority`, fake TMU latency=100, ldvary fixups) may affect perf or legality edge cases.
- **Study notes**: Trace `schedule_instructions()` loop first, then legality filters in `choose_instruction_to_schedule()`, then delayed-slot helpers; finally branch target/uniform rewriting.

## `sources/graphics/mesa/src/broadcom/compiler/qpu_validate.c`
- **Purpose**: Debug-time post-schedule validator for QPU instruction stream restrictions/hazards.
- **Important symbols/config**:
  - `v3d_qpu_validate_state` tracks IP and hazard windows (`last_sfu_write`, `last_thrsw_ip`, `last_branch_ip`, `first_tlb_z_write`, rtop state).
  - `qpu_validate_inst()` enforces per-instruction legality.
  - `qpu_validate()` only runs under `MESA_DEBUG`.
- **Dependencies**: `v3d_compiler.h`, QPU decode/helpers (`v3d_qpu_decode`, mux/waddr helpers), VIR block/instruction iteration macros.
- **Integration role**: Safety net after scheduling; catches hardware rule violations early with full instruction dump + abort.
- **Risks**:
  - Validation is debug-only; release builds rely on scheduler correctness.
  - Some checks are tied to historical errata/generation quirks; easy to drift from current hardware behavior.
  - Contains apparently-unused helper `qpu_magic_waddr_matches()` (explicitly silenced), suggesting stale code paths.
- **Study notes**: Read grouped by hazard type: branch/thrsw slots, SFU timing, peripheral exclusivity, THREND restrictions, MULTOP/UMUL24 rtop hazard logic.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_compiler.h`
- **Purpose**: Central backend header defining IR structures, compiler/program state, keys, uniforms, and public compiler pass APIs.
- **Important symbols/config**:
  - IR core: `qreg`, `qinst`, `qblock`, `vir_cursor`.
  - Compiler state: `v3d_compile` (huge cross-pass context).
  - Pipeline keys/prog-data: `v3d_key`, `v3d_*_key`, `v3d_*_prog_data`.
  - Uniform ABI: `enum quniform_contents`.
  - Limits/constants: `MAX_TMU_QUEUE_SIZE`, `MAX_UNIFA_SKIP_DISTANCE`.
  - Public pass entry points (`v3d_nir_lower_*`, `v3d_qpu_schedule_instructions`, `qpu_validate`, RA, etc.).
- **Dependencies**: Mesa util/common headers, NIR, V3D device info, QPU instruction definitions.
- **Integration role**: Contract surface across NIR lowering, VIR generation/optimization, RA, scheduling, validation, and final codegen.
- **Risks**:
  - High coupling: many passes depend on exact field semantics in `v3d_compile`/`qinst`.
  - Macro-heavy VIR builders can hide side effects and make debugging harder.
  - ABI-like enums/structs (uniform contents/prog_data) must stay in sync with driver consumers.
- **Study notes**: Start with `qinst` + `v3d_compile`; then inspect function prototypes to map pass order.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_algebraic.py`
- **Purpose**: Generates an algebraic NIR pass (`v3d_nir_lower_algebraic`) with V3D-specific rewrite patterns.
- **Important symbols/config**:
  - Pattern list `lower_alu` (bit-size conversions; clamp/sat rewrites gated by device capability predicates).
  - Capability guards: `has_unpack_sat`, `has_unpack_max0`.
  - `run()` emits C code via `nir_algebraic.AlgebraicPass`.
- **Dependencies**: Python `nir_algebraic` generator infra; emitted pass expects `v3d_compiler.h`.
- **Integration role**: Build-time codegen step feeding runtime NIR optimization/lowering.
- **Risks**:
  - Predicate strings are C snippets; refactors can silently break generated code.
  - Pattern ordering can change canonicalization outcomes/perf.
- **Study notes**: Regenerate and inspect emitted C when changing patterns; verify with NIR print diffs.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_blend.c`
- **Purpose**: Lowers fragment output blending into shader code when software blending is enabled.
- **Important symbols/config**:
  - Entry `v3d_nir_lower_blend()`.
  - Builds `nir_lower_blend_options` from `c->fs_key` RT blend/format state.
  - Disabled RTs get replace semantics (`src=1,dst=0`) to avoid altering outputs.
- **Dependencies**: NIR blend lowering framework, pipe blend enums, `v3d_compile.fs_key`.
- **Integration role**: FS NIR lowering stage for software blend fallback path.
- **Risks**:
  - Assumes logic-op handled elsewhere (`logicop_enable=false`); pipeline ordering must preserve this.
  - Correctness depends on `fs_key` setup matching render state.
- **Study notes**: Validate against multi-RT and masked cbuf configurations.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_image_load_store.c`
- **Purpose**: Lowers image load/store format handling, especially store packing and load unpacking for V3D 4.x/7.x differences.
- **Important symbols/config**:
  - `v3d_gl_format_is_return_32()`.
  - Store paths: `v3d42_nir_lower_image_store()`, `v3d71_nir_lower_image_store()`.
  - Packing helpers: `pack_bits`, `pack_8bit`, `pack_16bit`, `pack_11f11f10f`, `pack_r10g10b10a2_*`, `pack_xbit`.
  - Load path: `v3d_nir_lower_image_load()`.
- **Dependencies**: NIR builder/format-convert ops, util format descriptors, device version from `v3d_compile`.
- **Integration role**: Ensures TMU/image memory payloads match hardware encoding expectations before backend codegen.
- **Risks**:
  - Format matrix complexity (normalized/signed/float/special packed formats) is easy to regress.
  - Version split and custom V3D pack intrinsics require consistent lowering + backend support.
- **Study notes**: Focus on format-class decision tree and component count/bit width transitions.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_io.c`
- **Purpose**: Rewrites NIR I/O for V3D pipeline needs: VPM output layout, fixed-function header/data emission, GS emit/end handling, and some input adjustments.
- **Important symbols/config**:
  - State: `v3d_nir_lower_io_state` (VPM offsets, GS temporaries, stored-varyings bitmap, cached `pos` channels).
  - Core transforms: `v3d_nir_lower_vpm_output()`, `v3d_nir_emit_ff_vpm_outputs()`, GS helpers (`emit_gs_prolog`, `v3d_nir_lower_emit_vertex`, `v3d_nir_lower_end_primitive`).
  - Layout planners: `v3d_nir_setup_vpm_layout_vs()`, `v3d_nir_setup_vpm_layout_gs()`.
- **Dependencies**: NIR builder/intrinsics, shader stage/key metadata (`vs_key`, `gs_key`), V3D varying-slot helpers.
- **Integration role**: Bridges generic NIR I/O model to concrete VPM protocol expected by V3D fixed-function stages.
- **Risks**:
  - Offset accounting errors can corrupt varyings/headers.
  - Stage-conditional behavior (VS/GS/CS) and location remaps are fragile.
  - Emits zeros for unstored varyings (compat behavior), which can mask shader bugs but is intentional.
- **Study notes**: Track one VS and one GS path end-to-end, including final prolog/epilog writes and `driver_location` remap.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_line_smooth.c`
- **Purpose**: Implements line smoothing in FS by computing per-fragment coverage and modulating output alpha; discards fully uncovered fragments.
- **Important symbols/config**:
  - `lower_line_smooth_state` with temp `coverage` variable.
  - `initialise_coverage_var()` computes normalized line coordinate, coverage formula, discard/clamp.
  - `lower_line_smooth_intrinsic()` multiplies store-output RGBA by `(1,1,1,coverage)`.
- **Dependencies**: NIR builder, FS-only builtins (`load_line_coord`, `load_fep_w_v3d`, line width loads).
- **Integration role**: FS NIR lowering when line smoothing is requested; modifies color writes directly.
- **Risks**:
  - Numeric sensitivity (projection remap, rounding, `M_SQRT2`) can affect conformance edge cases.
  - Assumes 4-component color `store_output` patterns; unusual output shapes might bypass lowering.
- **Study notes**: Verify with perspective lines and multisample scenarios; inspect discard/alpha interaction with downstream blending.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_load_output.c`
- **Purpose**: Lowers `load_output` in FS to explicit TLB color reads (including per-sample selection for MSAA).
- **Important symbols/config**:
  - `v3d_nir_get_tlb_color()` helper wraps `nir_load_tlb_color_brcm`.
  - `lower_load_output()` maps output location to render target index and selects sample payload via `nir_bcsel` chain.
- **Dependencies**: NIR intrinsics pass framework, FS key (`msaa`), V3D max sample constants.
- **Integration role**: Enables shader-side framebuffer fetch style behavior via hardware TLB read intrinsics.
- **Risks**:
  - Assumes location mapping from `FRAG_RESULT_DATA0`; nonstandard locations need correct semantics upstream.
  - Per-sample selection emits linear chain; could grow with sample count (bounded by hardware max).
- **Study notes**: Check interaction with software blend/fbfetch paths and RT/sample indexing conventions.

## `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_load_store_bitsize.c`
- **Purpose**: Normalizes memory load/store bit-sizes/component widths to V3D TMU/backend constraints; also lowers legacy global `*_2x32` intrinsics.
- **Important symbols/config**:
  - `lower_load_bitsize()` scalarizes sub-32-bit vector `load_uniform`.
  - `v3d_size_align_cb()` chooses legal access width/components/alignment for mem ops.
  - `v3d_nir_lower_load_store_bitsize()` runs custom pass + `nir_lower_mem_access_bit_sizes`.
  - `v3d_nir_lower_global_2x32()` converts 2x32 global ops to scalar-address forms.
- **Dependencies**: NIR mem access lowering API, intrinsic metadata helpers.
- **Integration role**: Prepares NIR memory ops for legal backend lowering and avoids unsupported vector/bit-size combinations.
- **Risks**:
  - Alignment/bit-size policy mistakes can cause miscompiles or missed performance opportunities.
  - Scalarization may increase instruction count/register pressure in some shaders.
- **Study notes**: Review callback decisions by address space (`scratch`, `ubo/ssbo/global/shared`) and confirm resulting intrinsics with NIR dumps.

