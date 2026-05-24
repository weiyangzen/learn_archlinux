# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_vs_visitor.cpp

Source group: `group-021504-1bccf3c2699b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_visitor.cpp`
- Purpose: Core vec4 backend implementation for Intel ELK compiler IR emission, register typing/allocation helpers, URB payload emission, scratch spilling, and hardware-generation-specific lowering/workarounds.
- Important symbols/configuration: `vec4_instruction` defaults; `vec4_visitor::emit*` builders; ALU macro-generated ops (`ALU1/2/3`); control-flow helpers `IF`, `CMP`; packing/unpacking helpers (`emit_pack_half_2x16`, `emit_unpack_*`, `emit_pack_*`); type sizing (`elk_type_size_xvec4`, `elk_type_size_vec4`, `elk_type_size_dvec4`); URB path (`emit_vertex`, `emit_urb_slot`, `emit_psiz_and_flags`); scratch rewrite path (`move_grf_array_access_to_scratch`, `emit_scratch_read/write`, `emit_resolve_reladdr`); float controls (`emit_shader_float_controls_execution_mode`); error path (`fail`).
- Dependencies: ELK IR/opcode/types (`elk_vec4.h`, `elk_eu.h`, `elk_cfg.h`), GLSL type system helpers, NIR float-controls flags, device info (`devinfo->ver`) and many generation gates.
- Integration role: Base class used by stage visitors (VS/GS/TES/TCS) to produce lowered vec4 instructions and final URB writes compatible with VUE layout.
- Risks: Heavy gen-conditional behavior; reliance on documented-and-undocumented HW behavior (notably align16 `f32to16/f16to32` assumptions); complex scratch/reladdr rewriting (recursive reladdr + 64-bit shuffling); predicate/saturate interactions can be regression-prone.
- Study notes: Trace flow from NIR lowering to `emit_vertex()`; cross-check with `elk_vec4_*_visitor` subclasses and register allocation passes; focus on spill path invariants and message length/alignment rules.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_vs.h`
- Purpose: Declares VS-specific vec4 visitor specialization.
- Important symbols/configuration: `class vec4_vs_visitor : public vec4_visitor`; overrides `setup_payload`, `emit_prolog`, `emit_thread_end`, `emit_urb_write_header`, `emit_urb_slot`, `emit_urb_write_opcode`; holds `key` and `vs_prog_data`.
- Dependencies: `elk_vec4.h` base API and VS key/prog-data types.
- Integration role: Defines the VS contract layer that customizes generic vec4 codegen for vertex-shader behavior.
- Risks: Mostly interface-level; incorrect override behavior would silently alter VS output semantics.
- Study notes: Read together with `elk_vec4_vs_visitor.cpp` and base virtual implementations to understand what VS customizes vs inherits.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_vs_visitor.cpp`
- Purpose: Implements VS-stage specializations on top of `vec4_visitor`.
- Important symbols/configuration: `emit_prolog()` no-op; `emit_urb_write_header()` no-op for VS implicit header behavior; `emit_urb_write_opcode()` uses `ELK_VEC4_VS_OPCODE_URB_WRITE` plus `ELK_URB_WRITE_EOT_COMPLETE` when done; `emit_urb_slot()` conditionally saturates color outputs (`COL0/COL1/BFC0/BFC1`) when `key->clamp_vertex_color`; `emit_thread_end()` emits exactly one vertex via `emit_vertex()`.
- Dependencies: VS key (`clamp_vertex_color`), base vec4 URB/output machinery.
- Integration role: Thin stage adapter that keeps most logic in base class while enforcing VS-specific end-of-thread and compatibility-color handling.
- Risks: Compatibility-profile color clamping logic is narrowly scoped; mistakes here directly affect fixed-function-era color behavior.
- Study notes: Compare with GS/TES visitors to see where stage-specific emission diverges (thread end, URB message flags, slot handling).

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vue_map.c`
- Purpose: Computes VUE/PUE slot mappings between shader outputs and next-stage inputs, including fixed header requirements and SSO layout behavior.
- Important symbols/configuration: `assign_vue_slot`; `elk_compute_vue_map` (fixed vs separate layout, generation-specific header layout, clip-distance reservation, position-slot replication, color adjacency, generic slot assignment); `elk_compute_tess_vue_map` (patch/per-vertex split); debug printing (`elk_print_vue_map`, `varying_name`).
- Dependencies: `intel_device_info`, varying bitmasks/enums, shader-stage naming helpers, `intel_vue_map` structure.
- Integration role: Canonical interface layout contract consumed by vec4 URB emission and cross-stage linkage correctness.
- Risks: Slot arithmetic/padding mistakes can break stage IO matching; SSO forced reservations can shift layout unexpectedly; constrained signed-char storage is guarded by static asserts.
- Study notes: Validate mappings with `elk_print_vue_map`; pay attention to `layout == SEPARATE` generic slot formula and Gen<6 forced fixed-layout fallback.

## `sources/graphics/mesa/src/intel/compiler/elk/meson.build`
- Purpose: Build manifest for ELK compiler library, generated sources, tests, and optional assembler/disassembler tools.
- Important symbols/configuration: `libintel_compiler_elk_files` source list; `elk_nir_trig` generated target; `libintel_compiler_elk` static library config (`-Werror=vla`, hidden symbols, dependency linkage); `idep_intel_compiler_elk`; `with_tests` unit tests; `with_intel_tools` bison/flex-generated `elk_asm` plus `elk_disasm` and per-gen asm test matrix.
- Dependencies: NIR, Mesa util, Intel device libs, VTN, gtest, python/bison/flex tooling.
- Integration role: Defines how ELK compiler sources (including vec4 VS/VUE files above) are compiled/tested and exposed to the rest of Mesa.
- Risks: Source-list drift or generated-target dependency issues can cause build/link failures; strict warnings-as-errors may surface compiler-version-specific breaks.
- Study notes: Any new ELK source/test/tool needs explicit Meson wiring here; optional blocks (`with_tests`, `with_intel_tools`) affect CI coverage and local debugging capabilities.

