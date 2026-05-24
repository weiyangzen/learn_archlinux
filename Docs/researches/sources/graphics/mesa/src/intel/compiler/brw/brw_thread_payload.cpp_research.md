# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_thread_payload.cpp

Source group: `group-021482-0280623fbc84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_shader.cpp`
- Purpose: Core BRW shader backend implementation for payload/register setup, termination message emission, uniform/attribute remapping, register allocation/scheduling orchestration, and shader compile bookkeeping.
- Important symbols/configuration: `brw_shader` ctor/dtor, `assign_curb_setup()`, `brw_assign_urb_setup()`, `emit_tes_terminate()` (Wa_1805992985 path), `emit_cs_terminate()`, `mark_last_urb_write_with_eot()`, `brw_allocate_registers()`, `brw_cs_get_dispatch_info()`, `brw_shader_phase_update()`, `brw_allocate_vgrf*()`.
- Dependencies: NIR (`nir_shader`, shader info), CFG/IR iterators, analysis objects (`live`, `regpressure`, `performance`, `def`, etc.), builder/send abstractions, Intel device/workaround helpers, debug archiver.
- Integration role: Central “pipeline glue” between NIR-lowered IR and final hardware-ready instruction stream; drives pass ordering, analysis invalidation, scheduling mode choice, spill policy, and final lowering/post-RA fixes.
- Risks: Heavy hardware-generation branching and workaround logic can regress silently on new gens; pass-order invariants are strict (`phase` + assertions); missed `invalidate_analysis()` calls after IR mutation can corrupt later decisions; scheduler heuristics trade throughput vs register pressure and may mis-pick in edge workloads.
- Study notes: Trace compilation timeline around `BRW_SHADER_PHASE_*`; follow pre-RA scheduling matrix (`pre_modes`) and fallback paths; inspect how push constants/robust UBO masking rewrites UNIFORM sources; review EOT logic differences between TES/CS and generation boundaries.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_shader.h`
- Purpose: Defines `brw_shader` state container/API, shader phases/stats, payload accessors, and declarations for optimization/lowering/scheduling/register-allocation entrypoints.
- Important symbols/configuration: `UBO_START` pseudo-reg contract, `brw_shader_phase`, `brw_shader_params`, analysis members, payload accessor macros (`vs_payload()`, `fs_payload()`, etc.), `dispatch_width`, `api_subgroup_size`, `shader_stats`.
- Dependencies: `brw_inst`, `brw_cfg`, `brw_analysis`, `brw_thread_payload`, NIR types, compiler/device key/prog_data structs.
- Integration role: Shared interface boundary used across most BRW backend passes; provides lifecycle state and helper contracts consumed by lowering, optimization, validation, and codegen passes.
- Risks: Stage-specific payload accessor assertions can fail if stage transitions/initialization are incorrect; `alloc.sizes`/VGRF metadata is globally trusted by validators and passes; enum phase ordering is relied on by `brw_shader_phase_update()`.
- Study notes: Keep `UBO_START` semantics in sync with `assign_curb_setup()` rewrite logic; map declarations here to implementation ownership across `brw_shader.cpp`, lowering/opt files, and validators.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_simd_selection.cpp`
- Purpose: Policy logic for deciding which SIMD widths to compile/select (8/16/32) for CS/task/mesh/RT, considering required subgroup width, spills, thread limits, and debug env flags.
- Important symbols/configuration: `brw_simd_should_compile()`, `brw_simd_mark_compiled()`, `brw_simd_select()`, `brw_simd_select_for_workgroup_size()`, `brw_required_dispatch_width()`, `brw_geometry_stage_dispatch_width()`, `prog_mask`/`prog_spilled`.
- Dependencies: `intel_device_info`, `brw_simd_selection_state`, `brw_cs_prog_data` and stage prog-data variants, `intel_simd` debug flags.
- Integration role: Feeds front-end compile strategy and runtime dispatch choice for workgroup-dependent kernels; ties compile-time variant availability to dispatch-time selection.
- Risks: Heuristic skips (e.g., SIMD32 on pre-Xe2 unless forced) can miss wins; env-variable gating can mask variants unexpectedly; cloned-prog-data path for overridden local sizes depends on accurate `prog_mask` provenance.
- Study notes: Compare behavior for fixed vs variable workgroup sizes; track generation-specific constraints (`ver >= 20` bans SIMD8 for applicable stages here); verify assumptions against `test_simd_selection.cpp`.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_thread_payload.cpp`
- Purpose: Computes per-stage hardware thread payload register layout and helper loads for VS/TCS/TES/GS/FS/CS/task-mesh/BS.
- Important symbols/configuration: Constructors for each payload struct, `setup_fs_payload_gfx20()` vs `setup_fs_payload_gfx9()`, CS subgroup/local ID handling (`verx10 >= 125`), mesh/task URB fields, BS argument pointers.
- Dependencies: `brw_shader` stage/devinfo/prog_data, `brw_builder`, per-stage prog-data flags (`uses_src_depth`, `generate_local_id`, etc.).
- Integration role: Establishes canonical mapping from architectural payload GRFs to logical `brw_reg` handles used by lowerings and instruction emission.
- Risks: Generation- and dispatch-width-specific offsets are easy to break with off-by-one register math; payload contracts must match fixed-function HW delivery and NIR lowering assumptions.
- Study notes: Cross-check each field against stage PRM expectations and companion header struct layout; inspect FS payload differences around barycentrics and coefficient regions.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_thread_payload.h`
- Purpose: Declares payload data structures and stage-specific fields used by backend passes to reference incoming thread payload.
- Important symbols/configuration: Base `brw_thread_payload::num_regs`, derived payload structs (`brw_fs_thread_payload`, `brw_cs_thread_payload`, etc.), helper methods `load_subgroup_id()` and `load_shader_type()`.
- Dependencies: `brw_reg` type system and forward declarations for shader/builder.
- Integration role: Shared schema between payload construction (`.cpp`) and all consumers (lowering, emit, register setup).
- Risks: Struct field semantics are implicit; adding/removing fields without constructor updates causes latent miscompiles.
- Study notes: Treat this as ABI-like internal contract; read with `brw_thread_payload.cpp` side-by-side.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_validate.cpp`
- Purpose: Debug-only IR validator enforcing backend invariants (opcode/source/destination legality, phase legality, address/flag usage discipline, memory message correctness).
- Important symbols/configuration: `brw_validate()`, `validate_memory_logical()`, `brw_validate_instruction_phase()`, assertion macros (`VAL_ASSERT*`), phase-to-string helper.
- Dependencies: `brw_shader` state, CFG traversal, opcode helpers, lsc message decode helpers, device/workaround checks, def/live analyses.
- Integration role: Safety net after transformations; catches illegal IR before codegen/runtime hangs, especially around sends/3-src rules/flag-address behavior.
- Risks: Compiled out in release (`#ifndef NDEBUG`), so production safety depends on test coverage; duplicated/complex architecture-specific checks are maintenance-heavy and can drift from hardware docs.
- Study notes: Use failing assert messages plus printed instruction to localize pass regressions; phase checks are valuable for diagnosing pass-order violations.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_vue_map.c`
- Purpose: Builds VUE/PUE slot mappings for inter-stage varying transport (including tessellation and per-primitive maps), balancing fixed-function header rules and flexible generic packing.
- Important symbols/configuration: `brw_compute_vue_map()`, `brw_compute_tess_vue_map()`, `brw_compute_per_primitive_map()`, `assign_vue_slot()`, layout modes (`FIXED`, `SEPARATE`, `SEPARATE_MESH`), `slots_valid`.
- Dependencies: shader stage/varying enums, NIR variable/type helpers, utility bit iteration/macros, Intel VUE map struct.
- Integration role: Defines producer/consumer varying ABI between non-FS stages and informs URB/VUE access calculations downstream.
- Risks: Layout mismatch across stages or SSO/separate modes can corrupt varyings; special-casing clip/layer/viewport/primitive shading rate and mesh primitive indices is subtle.
- Study notes: Validate with stage pairs (producer/consumer) under fixed vs separate layout; pay attention to header padding and generic slot index stability rules.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_workaround.cpp`
- Purpose: Implements hardware workaround passes by injecting or predicating instructions to avoid known GPU issues.
- Important symbols/configuration: `brw_workaround_emit_dummy_mov_instruction()` (Wa_14015360517), `brw_workaround_emit_dummy_mov_mulmac()` (Wa_18035690555), `brw_workaround_memory_fence_before_eot()` (Wa_22013689345), `brw_workaround_nomask_control_flow()` (Wa_1407528679), `brw_workaround_source_arf_before_eot()`.
- Dependencies: device workaround table (`intel_needs_workaround`), send/LSC descriptor decoding, builder insertion APIs, liveness analysis for flag save/restore, shader phase assertions.
- Integration role: Late/mid pipeline corrective transforms ensuring functional correctness on affected gens where normal IR would be legal but unsafe in hardware.
- Risks: Over-application can hurt performance; under-application can cause hangs/data corruption; several functions assume single EOT or specific phase windows.
- Study notes: Track exact invocation points in compile pipeline; verify each WA’s preconditions and instruction patterns against generated IR around EOT and control flow.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/meson.build`
- Purpose: Build manifest and targets for Intel BRW compiler library, generated sources, tests, and optional assembler/disassembler tools.
- Important symbols/configuration: `libintel_compiler_brw_files`, `custom_target` generators (`brw_nir_lower_fsign`, `brw_nir_workarounds`), `static_library('intel_compiler', ...)`, `with_tests` gtest target, `with_intel_tools` asm/disasm tooling.
- Dependencies: NIR/util/device/genxml/vtn/mda deps, Python/Bison/Flex tooling for generated sources.
- Integration role: Defines compilation units and dependency graph; controls which validation/tests/tools are built in different build modes.
- Risks: Missing file registration silently drops code; conditional blocks can hide test/tool regressions; generated-source pipeline depends on external tools and script compatibility.
- Study notes: When adding passes/tests, update both file lists and relevant conditional targets; keep test suites aligned with newly introduced backend behavior.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/test_def_analysis.cpp`
- Purpose: Unit tests for def-analysis behavior around accumulator/address-register interactions and VGRF alias-like edge cases.
- Important symbols/configuration: `defs_test` fixture, tests `dst_is_acc0`, `dst_and_src_are_acc0`, `src_is_acc2`, `src_is_address`, calls to `brw_calculate_cfg()`, `brw_validate()`, `def_analysis.require()`.
- Dependencies: `test_helpers`, `brw_builder`, gtest, backend CFG/validation/analysis pipeline.
- Integration role: Regression guard ensuring def-tracking does not incorrectly attribute definitions when ARF/address registers are involved.
- Risks: Coverage is narrow (few patterns, specific gfx setting `verx10=125`); behavior on other gens/opcodes may still regress.
- Study notes: Extend with multi-block/control-flow and mixed-width tests to stress def propagation and alias handling further.

