# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_schedule_instructions.cpp

Source group: `group-021481-96229e6e797d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_print.cpp`
- **Purpose:** Debug/diagnostic pretty-printer for BRW IR instructions, CFG blocks, register pressure, and SWSB annotations.
- **Important symbols/config:** `brw_print_instructions()`, `brw_print_instruction()`, `brw_instruction_name()`, `print_memory_logical_source()`, `brw_print_swsb()`, `INTEL_DEBUG(DEBUG_REG_PRESSURE)`.
- **Dependencies:** `brw_shader` IR model, CFG iteration macros, def/reg-pressure analyses, opcode enums, sampler payload metadata, device info (`verx10`) for naming/pipe formatting.
- **Integration role:** Main introspection surface used when allocation/scheduling/spilling fails or for manual compiler debugging; prints pre/post-lowering opcodes consistently (including transient opcodes like `DPAS`).
- **Risks:** Large opcode switch requires maintenance sync with new opcodes; printing logic is architecture-conditional and easy to desync from actual lowering semantics; formatting branches for send/memory/texture are brittle.
- **Study notes:** Track how virtual defs are shown (`%n` vs `vn`), how memory logical operands are labeled, and where send descriptors (`Desc`, `ExDesc`) and SWSB are emitted.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_private.h`
- **Purpose:** Internal cross-module declarations/macros for BRW compiler passes, pass tracking, SIMD variant selection, and program-data helpers.
- **Important symbols/config:** `brw_pass_tracker`, `BRW_NIR_PASS`, `BRW_NIR_LOOP_PASS`, `brw_simd_selection_state`, `SIMD_COUNT=3`, SIMD selection APIs.
- **Dependencies:** NIR pass framework (`NIR_PASS`), debug archiver hooks, device info, stage-specific prog-data variants (`brw_cs_prog_data`, `brw_bs_prog_data`).
- **Integration role:** Governs optimization-loop control (progress/early-break semantics) and SIMD compile/select policy across shader stages.
- **Risks:** Macro-driven control flow is subtle (`opt_line` loop break heuristic); incorrect pass tracking can hide non-idempotent behavior or archive gaps.
- **Study notes:** Read call sites of `BRW_NIR_LOOP_PASS(_NOT_IDEMPOTENT)` and SIMD selection functions to understand real stage policy decisions.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_reg.cpp`
- **Purpose:** Implements non-inline `brw_reg` helpers for immediate transforms/comparisons and region-contiguity/component-size logic.
- **Important symbols/config:** `brw_reg_negate_immediate()`, `brw_reg_abs_immediate()`, `is_zero()/is_one()/is_negative_one()`, `is_contiguous()`, `component_size()`.
- **Dependencies:** `brw_reg` encoding rules from `brw_reg.h`, type-size helpers, assertions around packed half/word replication.
- **Integration role:** Shared utility layer used by optimizer/codegen passes for constant folding, pattern matching, and register-region math.
- **Risks:** Multiple `UNREACHABLE` paths for unsupported types (`UV/V`, unsigned abs cases); incorrect assumptions can surface as hard asserts when new IR patterns appear.
- **Study notes:** Pay attention to packed immediate conventions (`UW/W/HF` duplicated halves) and ARF/FIXED_GRF stride interpretation.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_reg.h`
- **Purpose:** Core register abstraction API and inline utilities for BRW IR register construction, mutation, addressing, stride/swizzle/writemask, and overlap analysis.
- **Important symbols/config:** `brw_reg` struct bitfields; files (`VGRF/FIXED_GRF/ARF/IMM/...`); `REG_SIZE`; `brw_make_reg`; helpers like `byte_offset`, `subscript`, `horiz_offset`, `regions_overlap`, `reg_offset`, `byte_stride`; Xe2-specific GRF helpers.
- **Dependencies:** EU defines (`brw_eu_defines.h`), reg type model (`brw_reg_type.h`), utility macros/math.
- **Integration role:** Foundational contract for nearly every compiler stage (NIR lowering -> IR opts -> scheduling -> RA -> code emission).
- **Risks:** Heavy inline complexity with generation-specific behavior (`devinfo->ver >= 20` physical numbering); subtle region semantics can create silent miscompiles if misused.
- **Study notes:** Start with file model + offset rules, then region encoding (`vstride/width/hstride` vs `stride`) and overlap/periodicity helpers used by dependency analyses.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_reg_allocate.cpp`
- **Purpose:** Register allocation pipeline: trivial mapping, reg-set/class setup, interference graph build, hazard modeling, spill/unspill insertion, final assignment.
- **Important symbols/config:** `brw_assign_regs_trivial()`, `brw_alloc_reg_sets()`, `brw_reg_alloc` class, `build_interference_graph()`, `spill_reg()`, `emit_spill()/emit_unspill()`, `assign_regs()`, `brw_assign_regs()`.
- **Dependencies:** Liveness/IP-range analyses, RA library (`util/register_allocate.h`), CFG iteration, builder/send/scratch instruction constructors, device feature gates (LSC vs legacy messages), debug flags.
- **Integration role:** Converts virtual GRF program to hardware-legal GRF layout while enforcing correctness constraints (send hazards, payload liveness, EOT placement).
- **Risks:** Highest correctness risk area: many architecture/workaround branches, implicit assumptions about message widths and alignment, and spill-time graph mutation without full liveness recompute.
- **Study notes:** Follow flow in order: payload ranges -> interference -> hazard deps -> RA attempt -> spill loops -> remap. The send-specific hazard comments are critical to understand non-obvious edges.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_reg_type.c`
- **Purpose:** Encodes/decodes abstract `brw_reg_type` to/from hardware type fields across generations, including 3-src and data-type-specific encodings.
- **Important symbols/config:** `brw_type_encode/decode`, `brw_type_encode_for_3src`, `brw_type_decode_for_3src`, `brw_data_type_encode/decode`, `brw_reg_type_to_letters`.
- **Dependencies:** Device capabilities (`has_64bit_int/float`, `has_fp8`, `has_bfloat16`, `ver`), enum layout from `brw_reg_type.h`, EU define constants.
- **Integration role:** Central translation boundary between IR type semantics and instruction binary encoding/decoding.
- **Risks:** Generation table drift can cause invalid op encodings; capability gating must match hardware/ISA behavior exactly or backend emits illegal instructions.
- **Study notes:** Compare ver>=12, ver>=11, and older paths side-by-side; note special immediate-vector handling where file (`IMM`) changes decode result.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_reg_type.h`
- **Purpose:** Defines canonical BRW type enum bit layout and type-query/transform helpers used compiler-wide.
- **Important symbols/config:** `enum brw_reg_type` bit semantics (`SIZE_MASK`, `BASE_MASK`, `VECTOR`), helpers like `brw_type_is_*`, `brw_type_size_bits/bytes`, `brw_type_with_size`, `brw_type_larger_of`, float/int data-type enums.
- **Dependencies:** Standard headers plus utility macros (`MAX2`, `ffs` assumptions in inline funcs).
- **Integration role:** Type system contract shared by IR, optimizer, emitter, and type-encoding layer.
- **Risks:** Bitfield encoding is overloaded by design; misuse of vector-immediate types in scalar contexts can produce invalid assumptions.
- **Study notes:** Internalize the enum bit encoding first; most helper behavior is straightforward once the bit layout is clear.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_rt.h`
- **Purpose:** Ray-tracing constants/layout formulas and inline helpers for RT scratch/hotzone/stack sizing and dispatch/trampoline ABI.
- **Important symbols/config:** `BRW_RT_*` size/offset macros, `brw_rt_scratch_layout`, `brw_rt_raygen_trampoline_params`, `brw_rt_compute_scratch_layout()`, ray-query stack sizing helpers, workaround IDs `14021821874/14018813551/14026600921`.
- **Dependencies:** device-info queries (`intel_device_info_dual_subslice_id_bound`, `max_scratch_ids`, workaround checks), Vulkan/SPIR-V-aligned enums for hit kind/ray flags.
- **Integration role:** Defines memory ABI between compiler-generated RT shaders and runtime/hardware traversal expectations.
- **Risks:** ABI/size mismatches are catastrophic; workaround-conditioned stride logic must stay aligned with platform requirements.
- **Study notes:** Validate all struct/macro size assumptions against hardware docs and any packet/xml definitions (`gen_rt.xml`) when touching this file.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_sampler.c`
- **Purpose:** Sampler opcode/payload selection engine mapping NIR texture ops + platform constraints to BRW sampler opcodes and payload layouts.
- **Important symbols/config:** `opcode_filters[]`, `sampler_opcode_descs[]`, `brw_get_sampler_opcode_from_tex()`, `brw_get_sampler_payload_desc()`, `brw_nir_tex_offset_in_constant_range()`.
- **Dependencies:** NIR texture IR, device generation/features (`verx10`), sampler message opcode defines, payload param enums.
- **Integration role:** Bridge between frontend texture semantics and backend send payload/message encoding; heavily impacts correctness and register pressure.
- **Risks:** Table-driven complexity and generation split (`gfx125/gfx200` rules) can introduce wrong opcode selection; source-mask matching is permissive (`desc_mask & src_mask == src_mask`) and relies on well-formed descriptors.
- **Study notes:** Focus on offset handling strategy (header-encodable vs payload), two-pass pre-Xe2 behavior, and duplicated descriptors marked packed/reduced.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_sampler.h`
- **Purpose:** Public interface for sampler opcode/payload metadata and selection utilities.
- **Important symbols/config:** `enum brw_sampler_payload_param`, `enum brw_sampler_opcode`, `brw_sampler_payload_desc`, lookup APIs (`*_name`, `*_desc`, `*_hw_opcode`, selection function), `brw_sampler_opcode_param_index()`.
- **Dependencies:** NIR (`nir_tex_instr`), compiler/device types from `brw_compiler.h`.
- **Integration role:** Shared contract consumed by sampler lowering/emission and debugging/printing code.
- **Risks:** Enum order must remain aligned with descriptor/filter tables in `.c`; mismatch yields silent semantic breakage.
- **Study notes:** Keep header and table definitions in lockstep; this file is the authoritative opcode/param namespace.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_schedule_instructions.cpp`
- **Purpose:** Block-local list scheduler for BRW IR with dependency DAG construction, latency modeling, heuristic candidate selection, and pre/post-RA scheduling modes.
- **Important symbols/config:** `schedule_node`, `brw_instruction_scheduler`, `set_latency()`, `calculate_deps()`, `choose_instruction_to_schedule()`, `run()`, `brw_schedule_instructions_pre_ra/post_ra()`.
- **Dependencies:** CFG and analyses (liveness, IP ranges), register model helpers (`is_uniform`, address slots, regs_read/written), send/message opcode decode for latency bins, hazard classification helpers.
- **Integration role:** Reorders instructions for latency hiding and/or register-pressure reduction while preserving correctness through RAW/WAW/WAR, barrier, memory, flag/accumulator/address dependencies.
- **Risks:** Heuristic scheduler correctness depends on complete hazard/dependency modeling; special address-register handling is complex and deadlock-prone if altered; latency constants are empirical and architecture-sensitive.
- **Study notes:** Read in sequence: DAG construction -> delay/exit computation -> selection heuristic -> child update. Distinguish pre-RA pressure-driven mode from latency-driven modes.

