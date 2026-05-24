# Research: sources/graphics/mesa/src/microsoft/compiler/dxil_validator.h

Source group: `group-021644-7a2e0c5a00f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/microsoft/compiler/dxil_validator.h`
- **Purpose**: Public C API for creating/using a DXIL validator/disassembler wrapper.
- **Important symbols/config**:
  - `struct dxil_validator` (opaque handle).
  - Lifecycle: `dxil_create_validator()`, `dxil_destroy_validator()`.
  - Operations: `dxil_validate_module()`, `dxil_disasm_module()`.
  - Capability query: `dxil_get_validator_version()`.
- **Dependencies**:
  - `dxil_versions.h` for `enum dxil_validator_version`.
  - `size_t` from `<stddef.h>`.
- **Integration role**:
  - Boundary between DXIL emission and platform validator backend (likely implemented in `dxil_validator.cpp` on Windows).
  - Gives callers a validation gate and diagnostics string channel (`char **error`).
- **Risks**:
  - Memory ownership of returned `char*` (`error` and disassembly string) is not documented here.
  - Opaque `ctx` passed into create function is untyped and contract is external.
- **Study notes**:
  - Read implementation to confirm allocator/ownership and thread-safety.
  - Map this API’s use sites in compiler/container writing path.

## `sources/graphics/mesa/src/microsoft/compiler/dxil_versions.h`
- **Purpose**: Central enums for supported shader model and validator version ranges.
- **Important symbols/config**:
  - `enum dxil_shader_model`: `SHADER_MODEL_6_0` … `6_8` encoded as hex version words.
  - `enum dxil_validator_version`: `NO_DXIL_VALIDATION`, `DXIL_VALIDATOR_1_0` … `1_8`.
- **Dependencies**:
  - Standalone header with C/C++ guards.
- **Integration role**:
  - Shared version contract across frontend option parsing and backend DXIL emission/validation.
- **Risks**:
  - Numeric encoding assumptions (`0x60000`, `0x10000` style) must stay consistent with comparison logic.
  - Adding new versions requires updating checks in conversion code (`nir_to_dxil.c` has explicit min/max constants).
- **Study notes**:
  - Track all comparisons against these enums to avoid accidental lexicographic/version mismatches.

## `sources/graphics/mesa/src/microsoft/compiler/meson.build`
- **Purpose**: Build wiring for the `dxil_compiler` static library and test.
- **Important symbols/config**:
  - `files_libdxil_compiler` source list.
  - Windows-only inclusion of `dxil_validator.cpp`.
  - Generated source target: `dxil_nir_algebraic.c` from Python script.
  - Library: `libdxil_compiler` (`gnu_symbol_visibility: 'hidden'`).
  - Declared dependency: `idep_libdxil_compiler`.
  - Optional test: `dxil_buffer_test` under `with_tests`.
- **Dependencies**:
  - NIR headers (`idep_nir_headers`), valgrind dep, Mesa utility/version deps.
  - Python toolchain for algebraic codegen.
- **Integration role**:
  - Defines compilation unit composition and platform-conditioned validator backend.
- **Risks**:
  - Non-Windows builds omit `dxil_validator.cpp`; consumers must tolerate missing native validator path.
  - Generated file dependency correctness (`nir_algebraic_depends`) is critical for reproducible builds.
- **Study notes**:
  - Verify downstream linkers only consume `idep_libdxil_compiler`.
  - Check whether validator API behavior differs by platform due to source inclusion.

## `sources/graphics/mesa/src/microsoft/compiler/nir_to_dxil.c`
- **Purpose**: Main NIR→DXIL lowering/emission pipeline, including resource/signature metadata, instruction translation, and DXIL container serialization.
- **Important symbols/config**:
  - Core context: `struct ntd_context` (shader/options, DXIL module, resource metadata arrays, SSA map, feature flags, logger).
  - Entry API: `nir_to_dxil(...)`.
  - Version caps:
    - `dxil_validator_min_capable_version = DXIL_VALIDATOR_1_4`
    - `dxil_validator_max_capable_version = DXIL_VALIDATOR_1_8`
    - shader model min/max `6.0` / `6.8`.
  - Environment-dependent behavior via `opts->environment` (GL/CL/Vulkan).
  - Large opcode/intrinsic mapping tables and helpers (`emit_*` functions) for ALU/intrinsics/tex/resource ops.
  - NIR optimization and legalization pipeline (`optimize_nir`, vectorize, mem access bit-size lowering, system-value handling).
  - Metadata/state serialization: signatures, shader flags, PSV validation state, entry points, resources, feature bits.
- **Dependencies**:
  - Internal DXIL subsystems: module/container/function/signature/enums/nir helpers/dumper.
  - NIR core and many lowering/optimization passes.
  - Mesa util libs (`ralloc`, `dynarray`, debug, math, hash tables).
  - Vulkan core header for some semantics.
- **Integration role**:
  - Central backend translation unit for D3D12-style execution in Mesa’s Microsoft compiler stack.
  - Produces final DXIL blob and state-validation chunks expected by downstream drivers/validators.
- **Risks**:
  - High complexity and many environment-specific branches increase regression surface.
  - Numerous `UNREACHABLE` paths and hard-coded limits (`MAX_SRVS/UAVS/CBVS/SAMPLERS`) can fail on new IR patterns.
  - Feature-bit correctness is critical; wrong flags can cause validator rejection or undefined runtime behavior.
  - Version-gated paths (SM/validator minor checks) are fragile when extending to newer DXIL versions.
  - Resource-handle creation logic mixes static/dynamic/indexed/heap modes; mismatches can silently corrupt bindings.
- **Study notes**:
  - Best read order:
    1. `nir_to_dxil()` pipeline orchestration.
    2. `emit_module()` resource/signature/module assembly.
    3. `emit_function()` + `emit_instr()` dispatch tree.
    4. Metadata/flags (`emit_metadata`, `get_module_flags`, `dxil_fill_validation_state`).
  - Build a mapping table from NIR intrinsics/opcodes to DXIL ops from `emit_intrinsic` and `emit_alu`.
  - Pay special attention to GL/CL/Vulkan resource semantics and validator-version conditionals.

## `sources/graphics/mesa/src/microsoft/compiler/nir_to_dxil.h`
- **Purpose**: Public interface/options for the NIR→DXIL compiler.
- **Important symbols/config**:
  - `enum dxil_environment` with detailed semantics for `GL`, `CL`, `VULKAN`.
  - `struct nir_to_dxil_options`:
    - behavior toggles (`interpolate_at_vertex`, `lower_int16`, `disable_math_refactoring`, `advanced_texture_ops`, etc.),
    - resource layout controls (`num_kernel_globals`, `input_clip_size`, `last_ubo_is_not_arrayed`),
    - target caps (`shader_model_max`, `validator_version_max`).
  - Logging hook: `struct dxil_logger` / `dxil_msg_callback`.
  - Exposed functions: `nir_to_dxil`, `dxil_get_base_nir_compiler_options`, `dxil_get_nir_compiler_options`.
- **Dependencies**:
  - `nir.h` and `dxil_versions.h`.
- **Integration role**:
  - Front-door contract used by callers to configure backend lowering and DXIL target compatibility.
- **Risks**:
  - Option combinations can trigger subtle environment-specific assumptions (especially resource lowering/indexing paths).
  - Header comments encode important behavioral contracts not enforced by types.
- **Study notes**:
  - Treat this as the canonical config surface; cross-check each option’s actual effect in `nir_to_dxil.c`.
  - Validate caller-provided version/environment combinations early to reduce deep-pipeline failures.

