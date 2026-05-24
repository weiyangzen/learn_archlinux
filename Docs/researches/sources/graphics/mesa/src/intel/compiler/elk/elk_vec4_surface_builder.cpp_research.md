# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_surface_builder.cpp

Source group: `group-021503-74a4b1c5decc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_generator.cpp`
- **Purpose**: Low-level code emitter that translates vec4 IR instructions into Intel EU/SEND assembly for VS/GS/TCS/TES-era hardware (mainly Gen4–Gen7.5 vec4 backend).
- **Important symbols/config**: `generate_code()` main opcode switch; helpers like `generate_tex`, `generate_scratch_*`, `generate_*_urb_*`, `generate_math_*`; `send_count/spill_count/fill_count/loop_count`; hardware gates via `devinfo->ver/verx10`.
- **Dependencies**: `elk_codegen`/EU helpers (`elk_MOV`, `elk_SAMPLE`, `elk_urb_WRITE`, `elk_send_indirect_message`), CFG iteration, disasm/validation/compaction, shader debug + BLAKE3 hashing.
- **Integration role**: Final assembly stage used by stage compilers (`elk_vec4_generate_assembly`), consuming pre-lowered vec4 IR and producing binary plus stats/logging.
- **Risks**: Heavy generation-specific conditionals, strict message layout assumptions (MRF/header bits/swizzles), implicit state changes (`ALIGN_1`/`ALIGN_16`), and older-gen quirks can regress silently if opcode lowering changes upstream.
- **Study notes**: Read by feature cluster (texture/SEND, URB, scratch, TCS/TES/GS helpers), then map each pseudo-opcode back to visitor emit sites to understand end-to-end lowering.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_gs_nir.cpp`
- **Purpose**: GS-specific NIR intrinsic lowering overrides on top of generic vec4 NIR emission.
- **Important symbols/config**: `vec4_gs_visitor::nir_emit_intrinsic`; handles `load_per_vertex_input`, `emit_vertex_with_counter`, `end_primitive_with_counter`, primitive/invocation ID loads.
- **Dependencies**: `gs_prog_data` flags (`include_primitive_id`, `invocations`), inherited visitor helpers (`get_nir_def`, `get_nir_src`, `gs_emit_vertex`, `gs_end_primitive`).
- **Integration role**: Bridges GS NIR intrinsics into GS vec4 pseudo-opcodes consumed later by `elk_vec4_generator`.
- **Risks**: Assumes no indirect per-vertex input (asserted by lowering flags); wrong `urb_read_length`/stride assumptions would misaddress attributes.
- **Study notes**: Compare with TCS/TES intrinsic handlers to see stage-specific I/O conventions.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_gs_visitor.cpp`
- **Purpose**: Core vec4 GS backend flow: payload setup, control-data handling, stream/cut-bit logic, dispatch mode fallback orchestration, and final assembly invocation.
- **Important symbols/config**: `setup_payload`, `emit_prolog`, `emit_thread_end`, `emit_control_data_bits`, `gs_emit_vertex`, `gs_end_primitive`; compile entry `elk_compile_gs`; dispatch mode selection (`DUAL_OBJECT`, `DUAL_INSTANCE`, `SINGLE`).
- **Dependencies**: NIR preprocessing/lowering, VUE maps, `elk_vec4_generate_assembly`, optional scalar `elk_fs_visitor` path, debug flags.
- **Integration role**: Stage compiler front-end for GS vec4 path; computes `prog_data`/URB sizing and chooses scalar vs vec4 codegen path.
- **Risks**: Complex control header math (bit packing, per-slot/channel-mask writes), mode fallback state restoration (`param` backup), and URB size constraints can fail or miscompile edge workloads.
- **Study notes**: Trace compile pipeline top-down (`elk_compile_gs`), then focus on emit path invariants around `vertex_count` and control-data flush points.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_gs_visitor.h`
- **Purpose**: Declaration of GS vec4 visitor specialization.
- **Important symbols/config**: Overrides for payload/prolog/thread-end, URB write hooks, GS intrinsic emission; GS-specific state `vertex_count`, `control_data_bits`, `c`, `gs_prog_data`.
- **Dependencies**: Base `vec4_visitor` contract and GS compile/prog-data structs.
- **Integration role**: Defines the stage-specific extension points consumed by GS implementation and generic vec4 passes.
- **Risks**: Minimal alone; correctness depends on matching base-class expectations for lifecycle methods.
- **Study notes**: Use as a map of GS-specific behaviors before reading `.cpp`.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_live_variables.cpp`
- **Purpose**: Block-level liveness analysis for vec4 virtual GRFs and flag channels; computes live ranges used by register allocation.
- **Important symbols/config**: `setup_def_use`, `compute_live_variables`, `compute_start_end`, `validate`, `vgrfs_interfere`; channel-aware tracking via per-component variable indexing.
- **Dependencies**: CFG traversal macros, bitset utilities, allocator layout (`alloc.offsets/sizes`), instruction read/write metadata.
- **Integration role**: Feeds interference decisions in vec4 register allocator and spill heuristics.
- **Risks**: Depends on accurate `size_read/size_written`, predicate/SEL semantics for “full defs,” and flag read/write modeling; mismatches degrade RA quality or correctness.
- **Study notes**: Understand per-component indexing first, then follow how local def/use grows into global livein/liveout fixpoint.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_live_variables.h`
- **Purpose**: Liveness analysis API and data model definitions.
- **Important symbols/config**: `block_data` bitsets, `dependency_class`, `start/end` arrays, `var_from_reg` helpers for src/dst mapping.
- **Dependencies**: `elk_ir_vec4`, analysis framework, `simple_allocator`, bitset macros.
- **Integration role**: Shared contract between analysis producers and reg allocator consumers.
- **Risks**: `var_from_reg` math is central; any type/swizzle/offset interpretation bug corrupts whole analysis.
- **Study notes**: Validate assumptions about `csize` and swizzle-based addressing against 64-bit and multi-reg values.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_nir.cpp`
- **Purpose**: Main NIR→vec4 IR lowering for non-fragment vec4 backend: control flow, intrinsics, ALU, texture, memory ops, and type conversion helpers.
- **Important symbols/config**: `nir_emit_*` family, `get_nir_def/get_nir_src`, `try_immediate_source`, `optimize_predicate`, 64-bit helpers (`emit_conversion_*`, `shuffle_64bit_data`), SSBO/UBO/texture emit paths.
- **Dependencies**: NIR APIs, vec4 builder/surface builder, EU opcodes, backend key/prog_data, hardware-version feature checks.
- **Integration role**: Produces backend IR consumed by optimizer/RA/generator; central translation layer for shader semantics.
- **Risks**: Very high complexity and many lowering assumptions (“should have been lowered” asserts); platform-specific immediate/type constraints and 64-bit emulation paths are fragile.
- **Study notes**: Start with intrinsic and texture paths (message construction), then ALU lowering and special-case predicates/immediates.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_surface_builder.cpp`
- **Purpose**: Utility layer to build vec4 untyped surface read/write/atomic message payloads consistently.
- **Important symbols/config**: `emit_stride`, `emit_insert`, `emit_send`; public helpers `emit_untyped_read/write/atomic`; SIMD4x2 vs SIMD8 payload reshaping logic.
- **Dependencies**: `vec4_builder`, vec4 IR SEND pseudo-opcodes, `emit_uniformize` for dynamic surface indices.
- **Integration role**: Shared abstraction used by NIR lowering to avoid duplicating complex payload packing.
- **Risks**: Payload layout correctness is critical; dimensionality/size mismatches lead to silent memory corruption or wrong channels.
- **Study notes**: Verify how `has_simd4x2` (notably 7.5 behavior) changes addr/src packing.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_surface_builder.h`
- **Purpose**: Public declarations for vec4 untyped surface access helper functions.
- **Important symbols/config**: `emit_untyped_read`, `emit_untyped_write`, `emit_untyped_atomic`.
- **Dependencies**: `elk_vec4_builder.h` types and predicate enums.
- **Integration role**: Interface boundary for memory message emission helpers used by lowering code.
- **Risks**: Low by itself; API misuse (wrong dims/size semantics) is the main concern.
- **Study notes**: Treat parameter conventions (`dims`, `size`, `rsize`) as canonical contract.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_tcs.cpp`
- **Purpose**: Vec4 tessellation control shader backend: payload, TCS intrinsic lowering, URB read/write, barrier/release sequencing, and compile entry path.
- **Important symbols/config**: `emit_input_urb_read`, `emit_output_urb_read`, `emit_urb_write`, `emit_thread_end`; `get_patch_count_threshold`; `elk_compile_tcs` (scalar vs vec4 path, URB sizing, instances).
- **Dependencies**: NIR tessellation lowering passes, TCS key/prog_data, URB message pseudo-opcodes, optional scalar FS backend.
- **Integration role**: Stage compiler for TCS vec4 pipeline; sets hardware-facing program metadata and emits stage-specific IR.
- **Risks**: Thread/barrier semantics and input-handle release ordering on Gen7 are delicate; odd vertex counts and dispatch masking must stay consistent with hardware assumptions.
- **Study notes**: Follow compile-time `prog_data` derivation first, then per-intrinsic URB message construction.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_tcs.h`
- **Purpose**: Declaration of vec4 TCS visitor specialization.
- **Important symbols/config**: Overrides for payload/prolog/thread-end and intrinsic handling; TCS URB helper methods; disabled default vec4 stage URB hooks.
- **Dependencies**: Base vec4 visitor plus TCS key/state.
- **Integration role**: Defines TCS-specific behavior points consumed by implementation.
- **Risks**: Low standalone; correctness tied to overridden lifecycle and URB helper usage.
- **Study notes**: Useful checklist for what TCS customizes versus base vec4 behavior.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_tes.cpp`
- **Purpose**: Vec4 tessellation evaluation shader backend: payload remapping, TES intrinsic lowering, URB input header logic, and end-thread vertex emission.
- **Important symbols/config**: `setup_payload`, `emit_prolog` (`input_read_header`), `nir_emit_intrinsic` (tess coords/levels/primitive ID/input loads), `emit_thread_end`.
- **Dependencies**: TES key/prog_data domain info, URB read pseudo-opcodes, generic vec4 emission helpers.
- **Integration role**: Stage-specific lowering/emission path for TES on vec4 backend, integrating with shared generator.
- **Risks**: Dual path for input loads (pushed ATTR vs pull URB read) and indirect offset clamping must align with hardware address limits.
- **Study notes**: Track when `prog_data->urb_read_length` is expanded by pushed-input fast path.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_tes.h`
- **Purpose**: Declaration of vec4 TES visitor specialization.
- **Important symbols/config**: Overrides for intrinsic handling/payload/prolog/thread-end and URB write hooks; `input_read_header` state.
- **Dependencies**: Base vec4 visitor framework and TES program data.
- **Integration role**: Defines TES customization points used by implementation.
- **Risks**: Minimal alone; behavior depends on consistency with `.cpp` and generator pseudo-opcodes.
- **Study notes**: Read as concise interface summary before TES implementation details.

