# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_lower_fill_spill.cpp

Source group: `group-021476-204b003f3e23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_generator.cpp`
- **Purpose:** Core backend emitter from BRW IR (`brw_inst`) to native EU binary, including opcode lowering, send encoding, control-flow fixups, compaction, validation, and shader debug/stats output.
- **Important symbols/config:**
  - `brw_generator::generate_code()` is the central dispatch loop over CFG instructions.
  - Specialized emitters: `generate_send`, `generate_mov_indirect`, `generate_shuffle`, `generate_quad_swizzle`, `generate_ddx/ddy`, `generate_scratch_header`, `generate_barrier`.
  - `brw_set_uip_jip()` backpatches control-flow (`IF/ELSE/ENDIF`, `BREAK/CONT`, `HALT`, `WHILE`).
  - Debug knobs: `INTEL_SHADER_ASM_READ_PATH` override path, shader dump/debug flags, SWSB stall debug injection.
  - Multiple per-platform WAs (e.g. `14010017096`, `14013672992`) and generation checks (`devinfo->ver`, `verx10`).
- **Dependencies:** `brw_eu` emit helpers, disassembler/validator, CFG traversal macros, device info/workaround infra, debug archiver, BLAKE3 hashing, shader/program data structures.
- **Integration role:** Last major codegen stage after IR/legalization and register allocation; produces final instruction stream and metadata consumed by runtime/program upload.
- **Risks:** Hardware-specific restrictions are dense and easy to regress (indirect addressing, 64-bit moves, SWSB, HALT path). Control-flow patching correctness is critical for hangs/misrendering. Stats can become misleading if instruction insertion accounting drifts.
- **Study notes:** Read with `brw_lower*.cpp` to see which opcodes are expected pre-lowered. Track `devinfo` branches carefully; Xe2/Xe3 behavior differs significantly from pre-Gfx12.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_generator.h`
- **Purpose:** Public interface and state for the BRW EU code generator class.
- **Important symbols/config:**
  - Entrypoints: `generate_code`, `add_const_data`, `add_resume_sbt`, `get_assembly`, `enable_debug`.
  - Internal emit helpers mirror specialized opcodes handled in `brw_generator.cpp`.
  - State: `compiler/params/devinfo`, `brw_codegen *p`, `prog_data`, dispatch width, HALT bookkeeping, debug flag/name, stage.
- **Dependencies:** `brw_shader.h` types and compile parameter/prog-data types.
- **Integration role:** Bridge object passed through final backend emission.
- **Risks:** Header declares `patch_halt_jumps()` but shown implementation path uses free function `brw_set_uip_jip()`; potential stale API artifact.
- **Study notes:** Use as map of generator responsibilities; detailed behavior is entirely in `.cpp`.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_gram.y`
- **Purpose:** Bison grammar for Intel EU text assembly parser and assembler-side semantic actions.
- **Important symbols/config:**
  - Grammar covers opcodes, predicates, regions, reg files, sends, control flow labels (`JIP/UIP`), SWSB depinfo, DPAS params, instruction options.
  - Helper emitters: `i965_asm_unary_instruction`, `_binary_`, `_ternary_`, and `i965_asm_set_instruction_options`.
  - Option handling encodes pre-Gfx12 dependency bits vs Gfx12+ SWSB encoding.
  - Extensive validation/error paths for register ranges, exec size, strides, and platform restrictions.
- **Dependencies:** `brw_asm_internal.h`, `brw_codegen` emit APIs, device info, lexer token contract (`brw_lex.l`).
- **Integration role:** Tooling/debug path for textual assembly ingestion/round-tripping rather than normal GLSL/NIR compile flow.
- **Risks:** Grammar complexity + generation branches can drift from hardware spec or emitter semantics; subtle parser acceptance differences can silently produce wrong instruction bits.
- **Study notes:** Best read alongside `brw_lex.l` and opcode descriptors to confirm token-to-opcode mapping and per-generation feature gates.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_inst.cpp`
- **Purpose:** Implementation of BRW IR instruction allocation, mutation, classification, legality helpers, size/flag accounting, and payload analysis utilities.
- **Important symbols/config:**
  - Allocation/transform: `brw_new_inst`, `brw_clone_inst`, `brw_transform_inst`, `brw_inst_kind_for_opcode`.
  - Semantic helpers: `is_send`, `is_control_flow`, `can_do_source_mods`, `can_do_cmod`, `can_do_saturate`, `has_side_effects`, `uses_indirect_addressing`.
  - Dataflow sizing: `components_read`, `size_read`, `flags_read/written`, `is_partial_write`.
  - Legalization helpers: `get_exec_type`, region restriction checks, payload identity/multi-copy/coalescing tests.
- **Dependencies:** ISA descriptor lookup (`brw_isa_info`), compiler/device info, CFG/block links, reg utilities.
- **Integration role:** Core utility layer used by optimization/lowering/scheduling/codegen passes for reasoning and transformations.
- **Risks:** Many helpers encode hardware quirks (predicate width, DPAS size rules, send payload sizes). Incorrect size/flag math propagates into RA/hazard/scheduler bugs.
- **Study notes:** Treat as canonical semantics of `brw_inst`; when adding opcodes, update classification functions consistently.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_inst.h`
- **Purpose:** Type definitions for BRW IR instructions and per-kind payload structs, plus inline helpers for predicates/flags/register accounting.
- **Important symbols/config:**
  - `brw_inst` base fields: opcode/kind, exec/group/sources, predicate/cmod, size_written, side-effect bits, SWSB schedule, dst/src.
  - Kind-specific structs: `brw_send_inst`, `brw_tex_inst`, `brw_mem_inst`, `brw_dpas_inst`, `brw_load_payload_inst`, `brw_urb_inst`, `brw_fb_write_inst`, `brw_scratch_inst`.
  - Inline helpers: `regs_read/written`, `is_unordered`, flag-mask computation, restriction wrappers.
  - Limits/macros: `MAX_VGRF_SIZE(devinfo)`, sampler message limits.
- **Dependencies:** register model (`brw_reg.h`), sampler enums, compiler list infra, device info/SWSB types.
- **Integration role:** Fundamental IR contract shared by nearly all BRW backend passes.
- **Risks:** Bitfield packing and helper assumptions are ABI-critical across passes; adding flags/sources without updating helpers can break analyses.
- **Study notes:** Keep `.h` and `.cpp` semantics synchronized; kind helper macros make downcast safety explicit.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_isa_info.h`
- **Purpose:** ISA metadata interface mapping IR opcodes <-> hardware opcode encodings and descriptors.
- **Important symbols/config:**
  - `brw_isa_info` tables: `ir_to_descs`, `hw_to_descs`.
  - `opcode_desc` fields (`ir`, `hw`, `name`, `nsrc`, `ndst`, `gfx_vers`).
  - Query helpers: `brw_opcode_desc`, `brw_opcode_encode/decode`, `is_3src`.
- **Dependencies:** device info, EU opcode definitions.
- **Integration role:** Shared lookup layer used by parser, codegen, validation, and opcode capability checks.
- **Risks:** Descriptor mismatches corrupt encoding/decoding and nsrc assumptions in transforms.
- **Study notes:** When introducing opcode support, descriptor population in init path is as important as emitter code.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_lex.l`
- **Purpose:** Flex lexer for Intel EU text assembly syntax.
- **Important symbols/config:**
  - Tokenizes opcodes, registers, predicates/modifiers, datatypes, send shared functions, SWSB syntax, DPAS params, labels, and MsgDesc blocks.
  - Uses lexer states (`REG`, `DOTSEL`, `LABEL`, `MSGDESC`, etc.) for context-sensitive parsing.
  - Version-aware tokenization for `send/sendc` opcode tokens (gfx4-style vs gfx12-style).
- **Dependencies:** parser ABI (`brw_gram.tab.h`), `brw_asm_internal.h`, parser extra state.
- **Integration role:** Front-end feeding `brw_gram.y`; enables assembly text ingestion for tooling/debug/override paths.
- **Risks:** State-machine errors can mis-tokenize subtle syntax; token/version coupling must match grammar semantics.
- **Study notes:** Validate changes with representative asm snippets covering label, depinfo, send variants, and register-region syntax.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_load_reg.cpp`
- **Purpose:** Inserts and lowers `SHADER_OPCODE_LOAD_REG` to improve def-tracking/SSA behavior for selected non-SSA VGRF uses.
- **Important symbols/config:**
  - `brw_insert_load_reg()` selectively wraps VGRF sources in `LOAD_REG` under strict safety constraints (opcode blacklist, full-def destination, stride==1, exec size >=8, no sensitive ARF reads).
  - Redundancy control scans backward in block to reuse equivalent prior `LOAD_REG`.
  - `brw_lower_load_reg()` expands `LOAD_REG` into one or more `MOV`s by byte chunks.
- **Dependencies:** def analysis (`brw_def_analysis`), CFG walkers, builder utilities.
- **Integration role:** Mid/late IR normalization pass, then legalized away before final codegen.
- **Risks:** Conservative filtering avoids many cases; incorrect eligibility could change semantics with masked/scalar behavior.
- **Study notes:** This pass is intentionally narrow; widening applicability likely needs stronger predicate/mask reasoning.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_lower.cpp`
- **Purpose:** Large legalization/lowering suite handling ISA restrictions, semantic rewrites, and pre-codegen normalization.
- **Important symbols/config:**
  - Key passes: `brw_lower_load_payload`, `brw_lower_csel`, `brw_lower_sub_sat`, `brw_lower_barycentrics`, `brw_lower_derivatives`, `brw_lower_find_live_channel`, `brw_lower_sends_overlapping_payload`, `brw_lower_3src_null_dest`, `brw_lower_alu_restrictions`, `brw_lower_vgrfs_to_fixed_grfs`, `brw_lower_send_gather`, `brw_lower_load_subgroup_invocation`, `brw_lower_indirect_mov`.
  - Heavy per-generation gating (`ver`, `verx10`, `has_64bit_*`, `has_bfloat16`, Xe2/Xe3-specific rules).
- **Dependencies:** builder + IR transform APIs, stage/prog-data metadata, register allocator outputs (for fixed-GRF lowering/send gather).
- **Integration role:** Critical pre-emission pipeline phase ensuring IR is legal and performant for target hardware.
- **Risks:** Ordering dependencies between passes are significant (e.g. derivative lowering, VGRF->fixed GRF, send gather post-RA). Misordering can produce illegal regions or wrong payload interpretation.
- **Study notes:** Track pass pipeline order in driver compile flow; many assertions here assume prior passes already ran.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_dpas.cpp`
- **Purpose:** Lowers `DPAS` matrix ops into older primitive sequences when native DPAS is unavailable/inappropriate.
- **Important symbols/config:**
  - Float16 path: `f16_using_mac` (MUL+MAC via accumulator).
  - Int8 paths: `int8_using_dp4a` (Gfx12+) or `int8_using_mul_add` (older fallback).
  - `brw_lower_dpas()` selects strategy by destination type and generation.
- **Dependencies:** builder emit ops, DPAS instruction metadata (`sdepth`, `rcount`, types), device generation checks.
- **Integration role:** Compatibility/perf fallback path preserving DPAS semantics on broader hardware.
- **Risks:** Accumulator semantics and type retyping are fragile; saturation and lane packing details are easy to get wrong. Comments indicate known limitations (SIMD width opportunities not exploited).
- **Study notes:** Verify numeric parity vs native DPAS in tests; especially signed/unsigned int8 and mixed type conversions.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_fill_spill.cpp`
- **Purpose:** Lowers logical scratch spill/fill pseudo-ops (`LSC_FILL`/`LSC_SPILL`) into explicit UGM LSC SEND messages.
- **Important symbols/config:**
  - `build_ex_desc()` constructs bindless extended descriptor from `g0.5` base, with generation-specific encoding.
  - `brw_lower_lsc_fill()` emits load send; supports transpose mode for larger loads.
  - `brw_lower_lsc_spill()` emits store send with payload split (`mlen` + `ex_mlen`).
  - Requires `devinfo->verx10 >= 125`.
- **Dependencies:** message descriptor builders (`lsc_msg_desc`, `brw_message_desc`, addr len helpers), builder SEND creation, scratch opcode conventions.
- **Integration role:** Final lowering step converting abstract spill/fill operations to concrete message traffic for backend emission.
- **Risks:** Descriptor bit composition and length calculations are high-risk; wrong ex_desc/sfid/length causes memory corruption or GPU faults.
- **Study notes:** Cross-check with `brw_lower_logical_sends` conventions; this file intentionally uses separate address subreg to avoid descriptor clobber interactions.

