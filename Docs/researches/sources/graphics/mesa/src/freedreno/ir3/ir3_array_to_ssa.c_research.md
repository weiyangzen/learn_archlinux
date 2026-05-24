# Research: sources/graphics/mesa/src/freedreno/ir3/ir3_array_to_ssa.c

Source group: `group-020929-069492ad37cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_a6xx.c`

- **Purpose**
  - A6xx-specific intrinsic lowering/emission layer for IR3 backend memory ops: SSBO/UAV/image/global load/store/atomics.
  - Encodes cat6/cat7 instruction fields and barrier semantics for newer hardware encodings.

- **Important symbols/config**
  - `lower_ssbo_offset()`: handles split of dynamic vs immediate offsets depending on `has_ssbo_imm_offsets`.
  - `emit_load_uav()`, `emit_intrinsic_*ssbo/uav/image/global*()`: build `LDIB/STIB/LDG/STG` forms, set `cat6` fields (`type`, `iim_val`, `d`, `typed`), and per-op barriers.
  - `emit_intrinsic_atomic_ssbo/image/global()`: maps NIR atomic ops to IR3 atomics, handles cmpxchg packing and 64-bit type selection.
  - `parse_src_shift()` + `ldg_stg_offset()`: a6xx/a7xx-specific addressing decomposition for `ldg/stg(.a)` offset encoding.
  - `ir3_a6xx_funcs`: function table wiring this file into backend intrinsic dispatch.

- **Dependencies / integration role**
  - Depends on IR3 builder/helpers (`ir3_context.h`, `ir3_image.h`, `ir3_*` emit helpers), NIR intrinsics metadata, and compiler gen/property flags.
  - Central bridge from generic NIR memory intrinsics to exact A6xx ISA encoding + hazard annotations.

- **Risks**
  - Encoding fragility: incorrect `cat6` fields, `IR3_INSTR_IMM_OFFSET`, or typed/untyped mode can silently miscompile.
  - 8-bit SSBO paths are highly special-cased; vectorization assumptions (`assert(ncomp==1)`) are strict.
  - Offset legality logic (`base`, `offset_shift`, src shift extraction) is generation-sensitive; regressions likely if NIR offset transforms change.
  - Atomics rely on register tying/dummy components for RA; mistakes can break scheduling/RA correctness.

- **Study notes**
  - Track each intrinsic by: NIR source layout -> collect/pack pattern -> emitted opcode -> `cat6` fields -> barrier class/conflict.
  - Compare SSBO/image/global atomic paths to see shared register-packing idiom and where typed mode differs.
  - For a7xx bring-up/readability, start with `parse_src_shift()` + `base_fits_ldg_stg_a()` branch points.

---

## `sources/graphics/mesa/src/freedreno/ir3/ir3_alias.c`

- **Purpose**
  - Implements alias register optimizations:
  - `alias.tex` (two-pass process around RA/legalization) to relax source contiguity constraints for texture instructions.
  - `alias.rt` creation for fragment output constants/immediates.

- **Important symbols/config**
  - Pass 1: `ir3_create_alias_tex_regs()` + `alias_srcs()` mark/expand alias candidates (`IR3_REG_ALIAS`, `IR3_REG_FIRST_ALIAS`).
  - Pass 2: `ir3_insert_alias_tex()` + `insert_aliases()` allocate alias table entries and insert `OPC_ALIAS` instructions.
  - Allocation machinery: `alias_table_state`, `alloc_alias()`, `alloc_aliases()`, reuse heuristics (`num_reused`, sorting by `cmp_alloc`).
  - Output aliasing: `ir3_create_alias_rt()` / `create_output_aliases()` inserts preamble `alias.rt` for RT const/immed components.
  - Hard limits/guards: `MAX_ALIASES=16`, `FIRST_ALIAS_REG regid(40,0)`, debug disables `IR3_DBG_NOALIASTEX/NOALIASRT`.

- **Dependencies / integration role**
  - Depends on IR3 instruction/register model, SSA use/def semantics, RA results, preamble insertion helpers (`ir3_find_shpe`, `ir3_create_empty_preamble`).
  - Sits as late lowering/peephole infrastructure to reduce register pressure/copies and encode hardware alias features safely.

- **Risks**
  - Alias table overflow/under-allocation risks if constraints drift from hardware (`MAX_ALIASES`, reuse assumptions).
  - Ordering hazards noted explicitly (`alias.rt` before `alias.tex` may hang GPU), so scheduling is correctness-critical.
  - Conservative exclusions (ISAM imm-offset, half const in `alias.rt`) suggest hardware quirks; removing guards risks instability.
  - Complexity in mixed reused/new alias ranges can hide edge-case misallocation bugs.

- **Study notes**
  - Read in pass order: candidate marking -> allocation heuristic -> alias instruction insertion -> source compaction.
  - Validate understanding with the comments’ concrete examples; they document non-obvious allocation strategy decisions.
  - Cross-check where this runs in pipeline (post-RA/post-legalization requirement is key).

---

## `sources/graphics/mesa/src/freedreno/ir3/ir3_array_to_ssa.c`

- **Purpose**
  - Converts IR3 array-style defs/uses into SSA-like form by synthesizing array PHIs and wiring live-in/live-out definitions per block.

- **Important symbols/config**
  - Context/state: `array_ctx`, `array_state` (`live_in_definition`, `live_out_definition`, `constructed`).
  - Recursive construction: `read_value_beginning()` / `read_value_end()` based on predecessor traversal.
  - Phi cleanup: `remove_trivial_phi()` collapses redundant PHIs with cycle-breaking via `phi->data`.
  - Final rewrite in `ir3_array_to_ssa()`: sets defs for unresolved array sources, marks array regs SSA, and links “last array” with `ir3_reg_set_last_array()`.

- **Dependencies / integration role**
  - Uses block CFG/predecessor structure, array metadata (`ir3_array` IDs/length), IR3 meta-phi opcodes.
  - Prepares later passes (RA/spilling/out-of-SSA handling) by making array dataflow explicit and canonical.

- **Risks**
  - Correctness depends on precondition: source array `reg->def` already points to previous writer within block or NULL.
  - Recursive phi construction + trivial-phi pruning can be subtle around loops/cycles.
  - Memory indexed by `block->index` and array IDs requires stable block indexing and consistent array ID assignment.

- **Study notes**
  - Map algorithm to classic SSA paper approach: prepass live-out capture, recursive read, then trivial-phi elimination.
  - Focus on distinction between `live_in_definition` vs `live_out_definition` and when each is populated.

---

## `sources/graphics/mesa/src/freedreno/ir3/ir3_assembler.c`

- **Purpose**
  - Utility entrypoint to parse IR3 assembly text and assemble it into a single-variant compute shader object.

- **Important symbols/config**
  - `ir3_parse_asm()`:
    - allocates `ir3_shader` + one `ir3_shader_variant`,
    - initializes compute defaults (`real_wavesize`, `mergedregs` for gen>=6, default `local_size=1,1,1`),
    - initializes kernel info defaults (`numwg`/`buf_addr_regs` invalid),
    - runs `ir3_parse()`, debug print, `ir3_shader_assemble()`.

- **Dependencies / integration role**
  - Depends on parser (`ir3_parser.h`), assembler path (`ir3_shader_assemble`), and shader object layout.
  - Acts as tooling/test harness path for asm roundtrip/debug workflows.

- **Risks**
  - Hardcoded compute-only assumptions.
  - Minimal safety defaults avoid crashes but may hide missing metadata in tests.
  - Error path is coarse (NULL return after freeing root object).

- **Study notes**
  - Useful anchor for understanding minimal required initialization for standalone IR3 assembly pipeline.

---

## `sources/graphics/mesa/src/freedreno/ir3/ir3_assembler.h`

- **Purpose**
  - Public interface/types for IR3 asm parsing utility and kernel buffer metadata.

- **Important symbols/config**
  - `MAX_BUFS 4`.
  - `enum kernel_buf_type { KERNEL_BUF_UAV, KERNEL_BUF_UBO }`.
  - `struct ir3_kernel_info`: buffer counts/types/sizes/address regs/init blobs, print buffer IOVA, driver-param register fields (`numwg`, `wgid`, `early_preamble`).
  - API: `ir3_parse_asm(...)`.

- **Dependencies / integration role**
  - Shared contract between parser/assembler consumers and backend setup code.

- **Risks**
  - Fixed-size arrays (`MAX_BUFS`) require callers to stay within bounds.
  - `buf_sizes` are in dwords; unit mismatch is an easy integration bug.

- **Study notes**
  - Treat this as ABI-ish interface for IR3 assembly tooling; field semantics matter more than algorithmics.

---

## `sources/graphics/mesa/src/freedreno/ir3/ir3_cf.c`

- **Purpose**
  - Conversion folding pass (`ir3_cf`) that folds compatible `cov`/`mov` type conversions into producer ALU instructions.

- **Important symbols/config**
  - Safety checks:
    - `is_safe_conv()`: validates convert mov shape, type compatibility, rounding/sat constraints, opcode swap feasibility.
    - `all_uses_safe_conv()` / `all_uses_same_cov()` enforce multi-use consistency.
  - Rewrite helpers:
    - `rewrite_src_uses()` adjusts use flags/types after folding.
    - `try_conversion_folding()` handles movs special case and generic ALU case.
  - Driver entry: `ir3_cf()` computes SSA uses then scans instructions.

- **Dependencies / integration role**
  - Depends on SSA use analysis (`ir3_find_ssa_uses`), opcode/type helpers (`ir3_output_conv_*`, signedness swap helper), shader/compiler quirks.
  - Mid-level optimization reducing extra conversion ops while preserving hardware/legal typing behavior.

- **Risks**
  - Type/sign/halfness interactions are subtle; wrong fold causes semantic drift.
  - Special opcode exclusions (`MUL_S24/U24`, `MAD_*24`) encode hardware behavior assumptions.
  - Multi-use opcode signedness conflicts can block optimization or miscompile if mishandled.

- **Study notes**
  - Follow one fold end-to-end: identify `MOV` convert, prove all uses safe, mutate producer types/opcode, then patch use metadata.
  - Pay attention to “already folded conversion” guard to avoid invalid chained reinterpretations.

---

## `sources/graphics/mesa/src/freedreno/ir3/ir3_compiler.c`

- **Purpose**
  - Creates/configures `ir3_compiler`, initializes debug flags, and defines baseline + per-generation NIR compiler options and hardware capability tuning.

- **Important symbols/config**
  - Debug infra:
    - `shader_debug_options[]`, `ir3_shader_debug`, `ir3_shader_override_path`,
    - one-time init via `util_call_once`, and cache-disabling side effects.
  - NIR lowering policy:
    - `ir3_nir_lower_convert_alu_types()` selective preservation/lowering,
    - `ir3_base_options` extensive feature/lowering matrix.
  - Core constructor:
    - `ir3_compiler_create()` sets generation-specific limits/quirks (const limits, delay slots, predicates, alias support, preamble/shared const behavior, reg sizes, private mem, etc.),
    - applies device props (dot-product support, workgroup limits, indirect behavior),
    - initializes disk cache unless disabled.
  - Accessors/destructor: `ir3_get_compiler_options()`, `ir3_compiler_destroy()`, `ir3_shader_debug_as_string()`.

- **Dependencies / integration role**
  - Depends on device identity/info (`fd_dev_id`, `fd_dev_info`), NIR option structs, disk cache, debug helpers.
  - Central policy node: all later IR3 passes consume fields initialized here.

- **Risks**
  - Large set of generation/property conditionals; regressions likely when new GPU props are added.
  - Const limit safety values and quirks are partly empirical; wrong values can cause hangs/perf loss.
  - Debug flags influence codegen/hash behavior indirectly; misclassification can poison cache behavior.

- **Study notes**
  - Read `ir3_compiler_create()` as capability matrix initialization.
  - Track which fields are hard constraints vs heuristics/comments from empirical behavior.

---

## `sources/graphics/mesa/src/freedreno/ir3/ir3_compiler.h`

- **Purpose**
  - Declares compiler options/state structures, debug enums/helpers, and compiler/cache/shader API surface for IR3 backend.

- **Important symbols/config**
  - `struct ir3_compiler_options`: driver-facing toggles (preamble UBO push, cache disable, descriptor features, lower_base_vertex, shared_push_consts, etc.).
  - `struct ir3_compiler`: comprehensive hardware/strategy state (limits, quirks, capabilities, delay slots, nir options, debug-relevant data).
  - Debug API:
    - `enum ir3_shader_debug` flags,
    - helpers `shader_debug_enabled()`, `ir3_shader_debug_hash_key()`, `ir3_debug_print()`.
  - Lifecycle/APIs:
    - create/destroy compiler,
    - disk cache store/retrieve/serialize,
    - shader compile entry, bisect helpers,
    - `ir3_pointer_size()` convenience.

- **Dependencies / integration role**
  - Core shared header across backend passes; establishes the contract between device probing, NIR lowering, optimization, RA, and final codegen.

- **Risks**
  - Structural drift risk: fields/flags added here must be reflected in init, hashing, cache keys, and pass logic.
  - Debug hash deny-list model requires maintenance to avoid accidental cache-key omissions.

- **Study notes**
  - Best starting point for understanding what backend decisions are configurable vs fixed per GPU generation.
  - Cross-reference each major field with initialization in `ir3_compiler.c` and consumption sites in passes like alias/cf/a6xx emitters.

