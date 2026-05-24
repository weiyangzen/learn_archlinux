# Research: sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_derivatives.c

Source group: `group-021727-bf5658a30e71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/compiler.h`
- **Purpose**: Core Midgard backend IR contract. Defines MIR instruction/block/bundle/context structs, CFG/liveness metadata, SSA/reg index encoding, traversal macros, and function declarations for optimization, scheduling, RA, emission, and analysis.
- **Important symbols/config**:
  - Branch targets: `TARGET_GOTO/BREAK/CONTINUE/DISCARD/TILEBUF_WAIT`.
  - IR primitives: `midgard_instruction`, `midgard_block`, `midgard_bundle`, `compiler_context`.
  - SSA/register encoding helpers: `PAN_IS_REG`, `nir_ssa_index`, `nir_reg_index`, `mir_is_ssa`.
  - Metadata bit: `MIDGARD_METADATA_LIVENESS`.
  - Scratch/segment aliases: `LDST_GLOBAL`, `LDST_SHARED`, `LDST_SCRATCH`.
- **Dependencies**: Midgard ISA/types (`midgard.h`, `midgard_ops.h`), NIR (`nir.h`), panfrost compiler interfaces (`pan_compiler.h`), Mesa util containers (`list`, `set`, `dynarray`, hash tables).
- **Integration role**: Shared header used by almost every Midgard backend pass; it is the in-memory ABI between NIR lowering, MIR opts, scheduler, RA, and binary emitter.
- **Risks**:
  - Heavy macro iteration API can hide control-flow bugs.
  - Mixed SSA/reg encoding (`<<1` + `PAN_IS_REG`) is easy to misuse.
  - Many fields are pass-specific (`hint`, `dependents`, `no_spill`) and need strict lifecycle discipline.
- **Study notes**: Start by tracing instruction lifecycle: `emit_mir_instruction` → optimization passes → `midgard_schedule_program` → `mir_ra` → `emit_binary_bundle`.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/disassemble.c`
- **Purpose**: Midgard machine-code disassembler with validation heuristics and detailed textual decoding for ALU, load/store, texture, branch/writeout encodings.
- **Important symbols/config**:
  - `disassemble_context` tracks inferred tags and write-before-read register heuristics.
  - Core printers: `print_alu_word`, `print_load_store_word`, `print_texture_word`.
  - Branch decoders: compact/extended (`print_compact_branch_writeout_field`, `print_extended_branch_writeout_field`).
  - Swizzle/mask/expand decoding logic (`print_vec_swizzle`, `condense_writemask`, `print_alu_mask`).
- **Dependencies**: ISA layouts from `midgard.h`, opcode metadata (`midgard_ops.h`), helper macros (`helpers.h`), quirks (`midgard_quirks.h`), Mesa util math/bit helpers.
- **Integration role**: Debug and reverse-engineering support; used by compiler debug path (`midgard_compile.c`) and standalone disasm library target.
- **Risks**:
  - Heuristic uniform-vs-work-register inference may be wrong in complex control flow.
  - Many `assert/UNREACHABLE` paths assume valid encoding; malformed binaries can abort.
  - Tag-sequence checks are helpful but non-authoritative (can produce warning-style mismatch diagnostics).
- **Study notes**: Read `disassemble_midgard()` loop first; it is the control spine for tag parsing, lookahead semantics, and bundle-type dispatch.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/disassemble.h`
- **Purpose**: Public disassembly API declaration.
- **Important symbols/config**: `disassemble_midgard(FILE *fp, const void *code, size_t size, uint64_t gpu_id, bool verbose)`.
- **Dependencies**: Standard C types only.
- **Integration role**: Bridge between compiler/debug callers and disassembler implementation.
- **Risks**: Minimal; API correctness depends on caller-provided binary size/alignment and correct `gpu_id`.
- **Study notes**: Pair with `meson.build` to see separate disasm static library packaging.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/helpers.h`
- **Purpose**: Shared Midgard utility/macro layer: opcode-class predicates, register aliases, writemask/swizzle helpers, lightweight packing/unpacking helpers, and extern property table structs.
- **Important symbols/config**:
  - Opcode predicates: `OP_IS_*` family (UBO, image, attrib, atomic, reg2reg, etc.).
  - ALU enable bits: `ALU_ENAB_*`, unit shorthand macros.
  - Register constants: `REGISTER_*`, `MAX_WORK_REGISTERS`, fixed SSA mapping macros.
  - Writemask tools: `expand_writemask`, `mask_of`, displacement pack/unpack macros.
- **Dependencies**: `midgard.h`, Mesa macros/util.
- **Integration role**: Cross-cutting compile-time vocabulary used by compiler, scheduler, emitter, and disassembler.
- **Risks**:
  - Predicate macros encode semantic assumptions; drift vs opcode tables can cause silent misclassification.
  - Dense macro usage reduces type safety and debug visibility.
- **Study notes**: Treat this file as semantic “legend” for Midgard backend code reading.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/meson.build`
- **Purpose**: Build graph for Midgard backend and disassembler libraries.
- **Important symbols/config**:
  - `libpanfrost_midgard_files` enumerates backend source set.
  - `midgard_nir_algebraic_c` generated via `midgard_nir_algebraic.py`.
  - Two static libs: `panfrost_midgard_disasm` and `panfrost_midgard` (compiler links disasm lib).
  - `build_by_default : false` for both targets.
- **Dependencies**: `idep_nir`, `idep_mesautil`, include dirs `inc_include`, `inc_src`, Python generator inputs.
- **Integration role**: Encodes modular separation (compiler vs disassembler) and generated algebraic lowering source.
- **Risks**:
  - Source list/manual wiring can drift from code changes.
  - Generated file dependency correctness is critical for incremental builds.
- **Study notes**: Useful for understanding which units are intended reusable/standalone.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard.h`
- **Purpose**: Midgard ISA definition header: enums, packed bitfield structs, tags/opcodes/modifiers/register modes, texture/ldst/branch encodings, constants union.
- **Important symbols/config**:
  - Bundle tags `TAG_*`, ALU op enum `midgard_alu_op`, load/store op enum `midgard_load_store_op`.
  - Packed encodings: `midgard_vector_alu`, `midgard_scalar_alu`, `midgard_load_store_word`, `midgard_texture_word`, branch structs.
  - Semantics flags/types: sampler modes/types, derivative/partial execution modes, outmods, expand/shrink modes.
  - Debug flags `MIDGARD_DBG_*`.
- **Dependencies**: stdint/stdbool only; foundational low-level ABI.
- **Integration role**: Single source of truth for encoding/decoding; shared by compiler, emitter, disassembler.
- **Risks**:
  - Bitfield packing is compiler/ABI sensitive; relies on expected layout conventions.
  - Any mismatch with hardware behavior or undocumented fields yields hard-to-debug codegen/disasm errors.
- **Study notes**: Keep this open while reading emitter/disassembler; nearly every field is consumed there.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_address.c`
- **Purpose**: Pattern-matches NIR address expressions into Midgard LD/ST addressing form `A + (B << shift) + bias` with index format selection.
- **Important symbols/config**:
  - `struct mir_address` captures decomposed address.
  - Match passes: `mir_match_constant/iadd/u2u64/i2i64/ishl/mov`.
  - Entry points: `mir_set_offset` (global/shared/scratch), `mir_set_ubo_offset`.
  - Constraint: shift limited to 3 bits, positive immediate folding bound (`MAX_POSITIVE_OFFSET`).
- **Dependencies**: `compiler.h` (MIR/NIR helpers, constants), Midgard index formats.
- **Integration role**: Address lowering utility invoked by intrinsic emission in `midgard_compile.c`; reduces ALU pressure and maps to hardware-friendly addressing.
- **Risks**:
  - Pattern matching is intentionally narrow; missed patterns leave performance on table.
  - Sign/zero extension decisions (`force_sext`) can affect correctness on negative offsets.
  - Bias folding assumes unsigned constants in some paths.
- **Study notes**: Compare `mir_match_offset()` output against `midgard_load_store_word` fields to internalize the mapping.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_compile.c`
- **Purpose**: Main Midgard compiler pipeline from NIR to MIR to scheduled/RA’d binary; includes lowering, instruction selection, MIR optimization orchestration, emission, stats/debug.
- **Important symbols/config**:
  - Pipeline entry: `midgard_compile_shader_nir`.
  - NIR prep/post/lowering helpers: `midgard_preprocess_nir`, `midgard_postprocess_nir`, `midgard_lower_texture_nir`, `optimise_nir`.
  - Core emitters: `emit_alu`, `emit_intrinsic`, `emit_tex`, `emit_global`, `emit_atomic`, `emit_varying_read`, control-flow emit (`emit_if`, `emit_loop`).
  - MIR post-isel transforms: constant inlining, inline-constant demotion, derivative lowering hook, invert legalization, dead branch cull, writeout loop synthesis.
  - Final backend stages: `midgard_schedule_program`, `mir_ra`, `emit_binary_bundle`, optional `disassemble_midgard`.
- **Dependencies**: NIR/GLSL/Mesa util stack, Midgard helpers/ops/quirks, panfrost NIR helpers, disassembler (for debug).
- **Integration role**: Central coordinator connecting all per-pass modules into one backend compile flow and producing `pan_shader_info` metadata.
- **Risks**:
  - Large monolithic emitter with many architecture-specific special cases.
  - Stage-specific ABI assumptions (blend paths, writeout loops, tilebuffer behavior).
  - Correctness sensitive to pass ordering (NIR opts, MIR opts, scheduling, helper analysis).
- **Study notes**: Best read in order: `midgard_compile_shader_nir` high-level flow, then `emit_intrinsic` and `emit_alu` for instruction selection details.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_compile.h`
- **Purpose**: Public Midgard compile interface and shared NIR compiler options.
- **Important symbols/config**:
  - Compile APIs: preprocess/postprocess/lower texture/compile shader/dump-check.
  - `midgard_nir_options`: extensive lowering policy (booleans, bit ops, pack/unpack, int64/double lowering, indirect unrolling, limits).
- **Dependencies**: NIR headers, pan compiler types, util dynarray.
- **Integration role**: Consumed by both standalone and driver-integrated compilation paths; options define frontend-to-backend contract.
- **Risks**:
  - Option toggles strongly affect generated NIR shape; backend assumptions may break if changed without coordinated pass updates.
- **Study notes**: Treat `midgard_nir_options` as prerequisite for understanding why emitter sees particular NIR patterns.

---

## FILE: `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_derivatives.c`
- **Purpose**: Handles derivative operations by mapping NIR ddx/ddy intrinsics to Midgard texture-pipe derivative ops and lowering unsupported wide derivatives.
- **Important symbols/config**:
  - `mir_derivative_mode` maps intrinsic to `TEXTURE_DFDX/DFDY`.
  - `mir_op_computes_derivatives` identifies derivative-producing texture ops with stage guard.
  - `midgard_emit_derivatives` emits `midgard_tex_op_derivative`.
  - `midgard_lower_derivatives` splits vec3/vec4 derivative masks into two vec2-capable instructions and rewrites destination to temp reg.
- **Dependencies**: `compiler.h` MIR utilities and NIR types.
- **Integration role**: Called during intrinsic emission and later MIR lowering pass in `midgard_compile.c`, ensuring hardware derivative constraints are met.
- **Risks**:
  - Mask/split logic assumes specific lane layout; subtle swizzle mistakes can corrupt components.
  - Destination rewrite to register introduces RA pressure/aliasing complexity.
- **Study notes**: Key architectural constraint: derivative hardware supports up to vec2 per op, so split pass is mandatory for wider vectors.

