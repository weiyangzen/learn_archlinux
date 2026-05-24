# Research: sources/graphics/mesa/src/microsoft/clc/clc_compiler_test.cpp

Source group: `group-021641-e829dde3f3d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/microsoft/clc/clc_compiler.c`
- **Purpose:** Core OpenCL-on-D3D12 compiler path from linked SPIR-V to DXIL, including NIR lowering, resource/binding assignment, metadata generation, and final DXIL emission.
- **Important symbols/configuration:**
  - `clc_spirv_to_dxil(...)`: main pipeline driver.
  - `clc_libclc_new*`, serialize/deserialize helpers: lifecycle for linked libclc NIR.
  - Image lowering stack: `clc_lower_images`, `clc_lower_input_image_deref`, `lower_read_only_image_deref`, `lower_read_write_image_deref`.
  - Runtime/layout helpers: `add_kernel_inputs_var`, `add_work_properties_var`, `clc_lower_constant_to_ssbo`, `clc_change_variable_mode`, `copy_const_initializer`.
  - Semantics adjustments: `clc_lower_64bit_semantics`, `clc_lower_nonnormalized_samplers`, `shader_has_double`.
  - Build/version: `clc_compiler_get_version()` parses `MESA_GIT_SHA1`.
- **Dependencies:**
  - Heavy NIR/GLSL/SPIR-V stack (`nir_*`, `spirv_to_nir`, serialization).
  - DXIL backend/lowering (`dxil_nir*`, `nir_to_dxil`, sampler-int lowering).
  - Mesa util (`u_math`, logging/debug), CLC interfaces/metadata structs.
- **Integration role:**
  - Bridge between parsed kernel metadata (`clc_parsed_spirv`) and executable DXIL blob with runtime-facing binding metadata (`clc_dxil_metadata`).
  - Encodes ABI contracts used by runtime test harness: UAV/SRV/sampler IDs, kernel input CBV layout, work-properties CBV, local/private memory sizes, printf buffer, constant uploads.
- **Risks:**
  - Very stateful binding allocation (`uav_id/srv_id/sampler_id`, metadata mutation) is order-sensitive.
  - Image handling is complex (typed variants, format/order emulation via extra uniforms, two-pass deref replacement); easy regression point.
  - Manual memory ownership across many `calloc/malloc` paths plus `goto err_free_dxil` cleanup.
  - Double-precision currently hard-fail (`shader_has_double`) despite some float64 capability declarations.
  - Local memory alignment heuristic (`ffs(size)`) assumes nonzero size and may be fragile for edge-case runtime inputs.
- **Study notes:**
  - Read in phases: SPIR-V import → optimization loops → resource lowering/binding assignment → explicit IO/system values → DXIL emission.
  - Track where metadata fields are populated and later consumed in runtime (`compute_test.cpp`).
  - Image path and constant-pointer lowering are the highest-value deep-dive areas.

## FILE: `sources/graphics/mesa/src/microsoft/clc/clc_compiler.h`
- **Purpose:** Public ABI for the CLC-to-DXIL compiler shared library.
- **Important symbols/configuration:**
  - Limits: `CLC_MAX_CONSTS`, `CLC_MAX_BINDINGS_PER_ARG`, `CLC_MAX_SAMPLERS`.
  - Core outputs: `clc_dxil_metadata`, `clc_dxil_object`.
  - Runtime inputs: `clc_runtime_arg_info`, `clc_runtime_kernel_conf`.
  - Entrypoints: `clc_libclc_new_dxil`, `clc_spirv_to_dxil`, `clc_free_dxil_object`, `clc_compiler_get_version`.
  - `clc_work_properties_data`: ABI layout for work-dimension/offset CBV consumed by lowered system-value loads.
- **Dependencies:**
  - `clc/clc.h` kernel/SPIR-V metadata types.
  - `dxil_versions.h` shader model/validator enums.
- **Integration role:**
  - Contract between compiler DLL and host runtime/tests; metadata struct fields directly drive descriptor creation and argument marshaling.
- **Risks:**
  - Fixed-size arrays can cap unusual workloads (const samplers/const initializers).
  - ABI stability is critical: any struct layout drift breaks runtime argument packing.
- **Study notes:**
  - Map each metadata subfield to where it is written in `clc_compiler.c` and read in `compute_test.cpp`.

## FILE: `sources/graphics/mesa/src/microsoft/clc/clc_compiler_test.cpp`
- **Purpose:** Large end-to-end functional test suite validating OpenCL C compilation/linking/specialization and execution on D3D12 via the compiler/runtime harness.
- **Important symbols/configuration:**
  - Uses `TEST_F(ComputeTest, ...)` with `run_shader`, `compile`, `link`, `specialize`, `validate`.
  - Covers pointers/address spaces, constants/null pointers, struct packing/alignment, vectors, atomics, control flow, builtins/system values, math intrinsics, image/sampler features, async copy, printf, specialization constants, metadata qualifiers.
  - Some tests intentionally disabled (`DISABLED_*`) for known gaps (e.g., doubles/saturated conversions issue reference).
- **Dependencies:**
  - GTest + `compute_test.h` harness.
  - D3D12 execution path indirectly via `ComputeTest`.
- **Integration role:**
  - Regression net for compiler lowering correctness and ABI adherence across host argument setup and DXIL execution/validation.
- **Risks:**
  - Many image tests only compile/validate, not full runtime image data verification.
  - Disabled tests indicate known behavior gaps; coverage is broad but not complete.
- **Study notes:**
  - Best read by feature clusters (memory model, type lowering, images/samplers, atomics, metadata/system values) rather than linearly.

## FILE: `sources/graphics/mesa/src/microsoft/clc/clc_nir.c`
- **Purpose:** Custom NIR lowering passes specific to CLC runtime ABI and pointer model.
- **Important symbols/configuration:**
  - `clc_nir_lower_system_values`: rewrites selected system-value intrinsics to UBO reads from `clc_work_properties_data`.
  - `clc_nir_lower_kernel_input_loads`: lowers `load_kernel_input` via UBO deref-cast loads.
  - `clc_lower_printf_base`: materializes printf SSBO and rewrites `load_printf_buffer_address`.
  - `clc_nir_lower_global_pointers_to_constants`: pattern-based rewrite of deref-base pointers into constant-encoded pointers (binding in high bits).
- **Dependencies:**
  - NIR builder/intrinsics/deref path APIs.
  - `clc_compiler.h` for work-properties layout.
  - DXIL NIR infrastructure.
- **Integration role:**
  - Implements ABI-specific indirection elimination and system-value plumbing needed before `nir_to_dxil`.
- **Risks:**
  - Pattern matcher in `lower_deref_base_to_constant` is strict and may miss valid variants after optimization changes.
  - UBO load assumptions (alignment/range) are hardcoded and sensitive to layout contracts.
- **Study notes:**
  - Follow each pass invocation site in `clc_spirv_to_dxil` to understand required ordering and preconditions.

## FILE: `sources/graphics/mesa/src/microsoft/clc/clc_nir.h`
- **Purpose:** Header exposing custom CLC NIR lowering pass APIs.
- **Important symbols/configuration:**
  - Declares: `clc_nir_lower_system_values`, `clc_nir_lower_kernel_input_loads`, `clc_lower_printf_base`, `clc_nir_lower_global_pointers_to_constants`.
- **Dependencies:**
  - `nir.h`, `stdbool.h`.
- **Integration role:**
  - Narrow interface consumed by `clc_compiler.c`; separates general compiler flow from pass implementations.
- **Risks:**
  - Minimal; risk is mostly semantic drift between declarations and pass behavior.
- **Study notes:**
  - Use as quick index for custom pass entrypoints.

## FILE: `sources/graphics/mesa/src/microsoft/clc/clon12compiler.def`
- **Purpose:** Windows export definition for `clon12compiler` shared library.
- **Important symbols/configuration:**
  - Exports full CLC toolchain surface: C↔SPIR/SPIR-V compile/link/parse/specialize plus DXIL compilation and libclc serialization lifecycle.
- **Dependencies:**
  - Windows linker/module-def mechanism.
- **Integration role:**
  - Defines externally visible ABI for consumers/tests.
- **Risks:**
  - Missing/renamed exports would break dynamic loading or downstream integration.
- **Study notes:**
  - Compare against public headers to detect ABI mismatches.

## FILE: `sources/graphics/mesa/src/microsoft/clc/compute_test.cpp`
- **Purpose:** D3D12-backed test harness implementation used by `clc_compiler_test.cpp` for compile/configure/dispatch/readback/validation workflows.
- **Important symbols/configuration:**
  - Device/bootstrap: debug layer, DXGI factory/adapter selection, device creation (`WARP` default unless debug flag requests HW).
  - Pipeline setup: descriptor heap, root signature (single descriptor table), compute PSO from DXIL blob.
  - Runtime compile flow: `compile` (OpenCL C→SPIR-V), `link`, `assemble`, `configure` (SPIR-V→DXIL), `validate`.
  - Dispatch flow: `run_shader_with_raw_args` builds `clc_runtime_kernel_conf`, packs kernel-input CBV buffer, allocates UAV/CBV resources from metadata, dispatches, reads back outputs.
  - Debug flags (`COMPUTE_TEST_DEBUG`): experimental shaders, HW D3D, libclc optimize/serialize.
- **Dependencies:**
  - D3D12/DXGI COM interfaces, DXIL validator helper, SPIRV-Tools assembler, CLC compiler API.
- **Integration role:**
  - Concrete consumer of compiler metadata ABI; effectively documents expected runtime binding semantics.
- **Risks:**
  - Forces `conf.lower_bit_size = 64` (lower int64) for compatibility, so some tests may not exercise native 64-bit backend paths.
  - Descriptor/resource state transitions and message-queue checks can produce platform-dependent failures.
  - Uses process-wide static compiler context; lifecycle/threading assumptions are implicit.
- **Study notes:**
  - This file is the best reference for how `clc_dxil_metadata` is intended to be consumed by a host runtime.

## FILE: `sources/graphics/mesa/src/microsoft/clc/compute_test.h`
- **Purpose:** Test harness declarations/utilities and templated shader argument abstraction.
- **Important symbols/configuration:**
  - `ComputeTest::Shader` wrapper (`obj`, parsed metadata, dxil).
  - `Resources` descriptor-range coalescing logic.
  - `RawShaderArg` polymorphic API with `ShaderArg<T>` and `NullShaderArg`.
  - Multiple `run_shader` overloads and `specialize` helper for SPIR-V specialization constants.
  - `CompileArgs` includes dispatch dims, compile CLI args, and `clc_work_properties_data`.
- **Dependencies:**
  - GTest, D3D12/DXGI headers, `clc_compiler.h`.
- **Integration role:**
  - Defines host-side argument marshaling model used across the full test suite.
- **Risks:**
  - Template conversions/operators make usage concise but can hide accidental scalar/vector shape mistakes.
  - Recursive `gather_args` assumes references live long enough through dispatch (true in tests, but noteworthy).
- **Study notes:**
  - Read together with `compute_test.cpp` to see declaration-to-execution mapping.

## FILE: `sources/graphics/mesa/src/microsoft/clc/meson.build`
- **Purpose:** Build wiring for `clon12compiler` shared library and optional Windows test executable.
- **Important symbols/configuration:**
  - Library sources: `clc_compiler.c`, `clc_nir.c`.
  - `shared_library('clon12compiler', ...)` with module-def exports and no `lib` prefix (MinGW naming constraint).
  - Test target `clc_compiler_test` built only when DX headers found, tests enabled, and host/build are Windows as required.
- **Dependencies:**
  - Mesa CLC/NIR/util/DXIL/VTN deps, SPIRV-Tools, gtest, DX headers.
- **Integration role:**
  - Encodes platform constraints and links compiler/runtime-test pieces together.
- **Risks:**
  - Windows-only gating means CI coverage may be limited on non-Windows builders.
  - Export and dependency drift here can silently desync from source expectations.
- **Study notes:**
  - Use this file to understand which components are production library vs. test-only and platform-scoped.

