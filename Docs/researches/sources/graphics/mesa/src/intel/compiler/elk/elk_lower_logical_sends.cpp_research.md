# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_lower_logical_sends.cpp

Source group: `group-021499-d8697ea7605c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_ir_fs.h`

- **Purpose**: Core FS backend IR definitions for register modeling (`elk_fs_reg`) and instruction modeling (`elk_fs_inst`), plus many inline helpers used by optimization/scheduling/lowering passes.
- **Important symbols/configuration**
  - `elk_fs_reg`: register file (`VGRF`, `MRF`, `ARF`, `IMM`, etc.), type/stride/offset semantics.
  - Region helpers: `byte_offset`, `horiz_offset`, `offset`, `component`, `subscript`, `quarter`.
  - Alias/overlap helpers: `reg_space`, `reg_offset`, `regions_overlap`, `region_contained_in`.
  - Uniformity logic: `is_periodic`, `is_uniform`.
  - `elk_fs_inst`: opcode, src/dst arrays, send/payload/flag helpers, execution typing (`get_exec_type`), register footprint (`regs_read`, `regs_written`).
  - Payload classifiers: `is_copy_payload`, `is_identity_payload`, `is_multi_copy_payload`, `is_coalescing_payload`.
- **Dependencies**
  - Inherits backend base types from `elk_shader.h` (`elk_backend_reg`, `elk_backend_instruction`, register enums/types, device info).
  - Used directly by lowering (`elk_lower_logical_sends.cpp`) and performance modeling (`elk_ir_performance.cpp`).
- **Integration role**: Foundational ABI for FS IR passes; all send lowering, hazard checks, bank-conflict logic, and scheduler/perf estimation depend on these semantics being consistent.
- **Risks**
  - Heavy correctness reliance on register-file-specific offset math and stride encoding differences (ARF/FIXED_GRF vs virtual files).
  - `assert`/`UNREACHABLE`-guarded paths indicate hard assumptions; malformed IR can crash in debug.
  - Overlap/padding math is subtle and affects hazard/scheduler correctness.
- **Study notes**
  - Start with `reg_offset/reg_space/regions_overlap`, then `regs_read/regs_written/get_exec_type`; these are the highest-impact primitives reused across passes.
  - Compare with vec4 equivalents in `elk_ir_vec4.h` to understand backend differences.

---

## `sources/graphics/mesa/src/intel/compiler/elk/elk_ir_performance.cpp`

- **Purpose**: Static performance estimator for FS and vec4 backend shaders using a timing/dependency simulation model.
- **Important symbols/configuration**
  - Enums: `intel_eu_unit` (FE, FPU, EM, sampler, DP caches, etc.), `intel_eu_dependency_id` (GRF/MRF/ARF/flags/SBID spaces).
  - `state`: per-unit ready time, per-dependency ready time, weighted busy accounting.
  - `instruction_info`: normalized instruction features (`sd/sx/ss/sc`, exec type, sfid/desc).
  - `perf_desc`: per-op timing tuple (`df/db/ls/ld/la/lf`).
  - `instruction_desc()`: giant opcode/device-version timing table; many values marked `XXX` (approximate).
  - Issuers: `issue_fs_inst`, `issue_vec4_instruction`; pipeline of stall -> execute -> mark deps.
  - Aggregation: `calculate_performance`, block latencies + overall latency/throughput.
- **Dependencies**
  - FS/vec4 IR headers (`elk_fs.h`, `elk_vec4.h`, `elk_cfg.h`) and ISA/device helpers (`elk_eu.h`).
  - Uses `regs_read/regs_written/get_exec_type` and send metadata (`sfid`, descriptors).
- **Integration role**: Produces backend performance estimates used for analysis/debugging/tuning decisions, not hardware-accurate scheduling.
- **Risks**
  - Large heuristic table with `abort()` for unsupported opcode/device combos; fragile for new opcodes.
  - Many constants are empirical/low confidence (`XXX`), so predictions can drift from real hardware.
  - Dependency ID mapping assumes bounded register spaces (`assert` limits).
- **Study notes**
  - Read flow in order: `instruction_info` -> `instruction_desc` -> `issue_*` -> `calculate_performance`.
  - Focus on how sends/flags/accumulator dependencies are modeled; that drives most stalls.

---

## `sources/graphics/mesa/src/intel/compiler/elk/elk_ir_performance.h`

- **Purpose**: Public interface for the backend performance estimate result object.
- **Important symbols/configuration**
  - `elk::performance` struct with constructors for FS and vec4 visitors.
  - Outputs: `block_latency[]`, `latency`, `throughput`.
  - Analysis plumbing: `dependency_class()` and always-true `validate()`.
- **Dependencies**
  - Depends on backend analysis framework types (`analysis_dependency_class`, `elk_backend_shader` context).
  - Implemented in `elk_ir_performance.cpp`.
- **Integration role**: Lightweight analysis artifact used by compiler passes/tools to consume timing estimates.
- **Risks**
  - Raw pointer ownership (`unsigned *block_latency`) and manual lifetime.
  - Copy/assignment intentionally disabled (private), so misuse patterns are constrained.
- **Study notes**
  - Treat as data carrier; all model semantics live in `.cpp`.

---

## `sources/graphics/mesa/src/intel/compiler/elk/elk_ir_vec4.h`

- **Purpose**: vec4 backend IR register/instruction definitions and register-region helpers, parallel to FS IR.
- **Important symbols/configuration**
  - `src_reg`, `dst_reg` classes with constructors, equality checks, relative addressing (`reladdr`).
  - Offset utilities in `detail::add_byte_offset`, plus `offset/horiz_offset/swizzle/negate/writemask`.
  - Region utilities: `reg_space`, `reg_offset`, `regions_overlap` (includes COMPR4 MRF handling).
  - `vec4_instruction`: opcode/src/dst, send behavior, read/write sizing, flag predicates, hazards.
  - Execution typing and register footprint: `get_exec_type`, `regs_read`, `regs_written`.
- **Dependencies**
  - Uses backend base IR from `elk_shader.h`, device info, opcode/type utilities.
  - Consumed by vec4 backend passes and performance modeling.
- **Integration role**: Core vec4 IR contract for lowering, scheduling, hazard tracking, and codegen legality checks.
- **Risks**
  - Alignment assumptions (`assert(offset % 16 == 0)` etc.) are strict.
  - Different UNIFORM granularity (16B here) vs FS rules increases cross-backend confusion risk.
  - Implicit behavior (flag reads/writes, g0 implicit reads) is opcode-sensitive.
- **Study notes**
  - Compare helper semantics with FS header to avoid incorrect porting between backends.
  - `reads_flag()/writes_flag()` and `reads_g0_implicitly()` are key for dependency/perf correctness.

---

## `sources/graphics/mesa/src/intel/compiler/elk/elk_isa_info.h`

- **Purpose**: ISA metadata container and opcode encode/decode helpers.
- **Important symbols/configuration**
  - `elk_isa_info`: `devinfo`, `ir_to_descs`, `hw_to_descs`.
  - `elk_opcode_desc`: IR opcode id, HW opcode id, name, src/dst arity, minimum gfx version.
  - APIs: `elk_init_isa_info`, `elk_opcode_desc`, `elk_opcode_desc_from_hw`.
  - Inline helpers: `elk_opcode_encode/decode`, `elk_is_3src`.
- **Dependencies**
  - Device descriptors (`intel_device_info`) and opcode enum definitions (`elk_eu_opcodes.h`).
- **Integration role**: Shared lookup layer across assembler/disassembler, validation, codegen, and performance modeling.
- **Risks**
  - Table initialization correctness is critical; null/mismatched descriptors can cause invalid encodings or assertions downstream.
  - Hardware-version gating is descriptor-level, so stale metadata breaks feature legality checks.
- **Study notes**
  - This is the canonical mapping boundary between abstract IR opcodes and hardware opcode encodings.

---

## `sources/graphics/mesa/src/intel/compiler/elk/elk_lex.l`

- **Purpose**: Flex lexer for Intel EU assembly text consumed by parser (`elk_gram.tab.h`).
- **Important symbols/configuration**
  - Lexer states: `BLOCK_COMMENT`, `FILENAME`, `CHANNEL`, `REG`, `DOTSEL`, `LABEL`, `MSGDESC`.
  - Location tracking via `yylineno`, `yycolumn`, `YY_USER_ACTION`, and `yylloc`.
  - Tokenization for opcodes, math funcs, SFIDs/shared functions, register names, modifiers, predicates, types, labels, and message descriptors.
  - Special handling for comments, jump labels, `MsgDesc` mini-language, and unexpected token diagnostics.
- **Dependencies**
  - Includes `elk_asm.h`, parser-generated token header, parser state (`p->mem_ctx`) for string allocation.
- **Integration role**: Front-end text ingestion for assembly tooling; must match grammar and backend opcode/type universe.
- **Risks**
  - Rule ordering/state transitions are fragile; small regex changes can silently retokenize inputs.
  - Uses manual allocations and parser-owned memory; mismatch can leak or corrupt label handling.
  - Limited error recovery: unexpected tokens only print diagnostics.
- **Study notes**
  - For debugging parse failures, inspect state transitions (`BEGIN(...)`) around `REG/DOTSEL/CHANNEL/LABEL/MSGDESC`.
  - Verify lexer tokens against grammar nonterminals whenever adding opcodes or modifiers.

---

## `sources/graphics/mesa/src/intel/compiler/elk/elk_lower_logical_sends.cpp`

- **Purpose**: Lowers high-level “logical” FS send-like ops into hardware-oriented SEND (or legacy MRF message) instructions with concrete payload/descriptor construction.
- **Important symbols/configuration**
  - Per-domain lowerers: URB (`lower_urb_*`), FB write, sampler (`gfx4/5/7` paths), surface/dataport, A64, varying/uniform pull constants, interpolator, math (gfx4-5).
  - Helper builders: `setup_surface_descriptors`, `emit_load_payload_with_padding`, `emit_predicate_on_vector_mask`, `emit_fragment_mask`.
  - Device/version split logic is pervasive (`ver`, `verx10`, stage checks, SIMD width constraints).
  - Descriptor builders via `elk_*_desc` family; SFID selection and message length/header sizing.
  - Main pass: `elk_fs_visitor::lower_logical_sends()` plus `lower_uniform_pull_constant_loads()`.
- **Dependencies**
  - FS IR and builder APIs (`elk_fs.h`, `elk_fs_builder.h`), device/ISA helpers (`elk_eu.h`), program key/prog_data/payload metadata.
  - Relies on IR helpers in `elk_ir_fs.h` (offset/component/regs_written/etc.).
- **Integration role**: Critical backend lowering stage bridging semantic operations (texture, memory, URB, FB writes) to architecture-specific messaging ABI before final scheduling/codegen.
- **Risks**
  - Very high complexity and many arch-specific assertions; easy regression surface when adding opcodes/platforms.
  - Payload layout mistakes (header, mlen, alignment, component ordering) cause silent GPU misbehavior.
  - Fragment helper/sample-mask predication rules are subtle and side-effect safety-critical.
  - Multiple legacy paths (MRF-era vs send-from-GRF) increase maintenance burden.
- **Study notes**
  - Read entry switch in `lower_logical_sends()` first, then dive opcode family by family.
  - For sampler path, study `sampler_msg_type()` + `lower_sampler_logical_send_gfx7()` together; they encode most payload/descriptor policy.

---

## `sources/graphics/mesa/src/intel/compiler/elk/elk_nir.c`

- **Purpose**: Main NIR preprocessing/postprocessing, IO lowering, optimization orchestration, shader linking helpers, and backend-specific legalization for ELK Intel compiler.
- **Important symbols/configuration**
  - Tess/IO remapping: `remap_tess_levels`, `remap_patch_urb_offsets`, VS/VUE/TES/FS input/output lowerers.
  - Barycentric/smooth interpolation lowerings (`lower_barycentric_*`, gfx4-specific smooth/fragcoord handling).
  - Optimization pipelines: `elk_nir_optimize`, `elk_preprocess_nir`, `elk_postprocess_nir`.
  - Bit-size/mem-access legalizers: `lower_bit_size_callback`, `elk_vectorize_lower_mem_access`, `get_mem_access_size_align`.
  - Key/application hooks: `elk_nir_apply_key`, sampler key lowering, subgroup size policy.
  - Backend mapping helpers: `elk_cmod_for_nir_comparison`, `elk_lsc_aop_for_nir_intrinsic`, `elk_type_for_nir_type`.
  - Utility constructors: passthrough TCS creation, global-const load helper.
- **Dependencies**
  - Heavy NIR API usage (`nir_*` passes/intrinsics/builders), Intel common NIR helpers, device/workaround infra, ELK compiler options and keys.
- **Integration role**: Central NIR-to-backend preparation layer; decides what IR shape/code patterns reach FS/vec4 backends and impacts correctness/performance broadly.
- **Risks**
  - Pass ordering is critical; many comments indicate required relative sequencing.
  - Architecture/robustness/workaround conditionals are dense; wrong gating can break correctness or conformance.
  - Late SSA destruction and boolean resolve analysis are backend-sensitive and hard to debug.
- **Study notes**
  - Treat as pipeline stages:
    1. IO/stage-specific lowering,
    2. generic+backend optimization loops,
    3. memory/vectorization/legalization,
    4. final lowering out of SSA.
  - When debugging a regression, identify whether it appears pre- or post-`elk_postprocess_nir`; that narrows pass search dramatically.

