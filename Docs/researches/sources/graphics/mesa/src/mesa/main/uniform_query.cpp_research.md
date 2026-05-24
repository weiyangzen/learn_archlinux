# Research: sources/graphics/mesa/src/mesa/main/uniform_query.cpp

Source group: `group-021624-b02d48c6ac5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/main/uniform_query.cpp`

- **Purpose:** Core implementation of uniform query/read/write behavior for Mesa shader programs, including validation, type conversion, storage propagation, sampler/image side effects, and pipeline-state flushing.
- **Important symbols:**
  - Query path: `_mesa_GetActiveUniform_impl`, `_mesa_GetActiveUniformsiv`, `_mesa_get_uniform`.
  - Validation path: `validate_uniform_parameters`, `validate_uniform`.
  - Write path: `_mesa_uniform`, `_mesa_uniform_matrix`, `_mesa_uniform_handle`.
  - Storage sync: `_mesa_propagate_uniforms_to_driver_storage`, `associate_uniform_storage`, `_mesa_ensure_and_associate_uniform_storage`.
  - Sampler/image validity: `_mesa_sampler_uniforms_are_valid`, `_mesa_sampler_uniforms_pipeline_are_valid`.
- **Key configuration/behavior switches:**
  - `ctx->Const.PackedDriverUniformStorage` changes storage layout and copy path.
  - `_mesa_is_no_error_enabled(ctx)` enables fast-path writes with reduced validation.
  - `ctx->Const.NativeIntegers` controls `uniform_native` vs `uniform_int_float` driver format decisions.
  - GLES2 transpose restriction in `_mesa_uniform_matrix` (`transpose` must be `GL_FALSE` for GLES < 3.0).
  - Bindless behavior (`uni->is_bindless`) changes size handling, storage format, and sampler/image unit mapping.
- **Dependencies:**
  - Program-resource system: `_mesa_program_resource_find_index`, `_mesa_program_resource_prop`, `_mesa_program_resource_location`.
  - Shader program lookup and context error machinery.
  - GLSL type helpers (`glsl_type_is_*`, `glsl_get_components`, etc.).
  - State tracker flush/state bits (`FLUSH_VERTICES`, `ST_SET_STATES`, `ST_SET_SHADER_STATES`).
  - Range remap (`util_range_remap`) for uniform location -> storage resolution.
- **Integration role:**
  - Acts as the authoritative backend for all `glUniform*`, `glGetUniform*`, and related DSA entrypoints declared in `uniforms.c`.
  - Bridges API-level uniform writes to internal constant buffers and driver-visible storage.
  - Updates cross-stage sampler/image usage metadata used by draw-time validation.
- **Risks / fragile areas:**
  - Large conversion matrix across float/int/double/64-bit/16-bit/bool creates high regression risk.
  - Multiple storage layouts (packed vs legacy) and per-driver stride formats increase mismatch risk.
  - Thread-safety comment for `_mesa_GetActiveUniform_impl` depends on strict immutability assumptions around link/delete.
  - Redundant-update optimization is context-sensitive (`unknown_src_ctx`), so multi-context behavior can be subtle.
  - Sampler/image/bindless update logic has many side effects beyond raw uniform bytes (validation flags, texture state flushes).
- **Study notes:**
  - Best entry trace: `uniforms.c` wrapper -> `_mesa_uniform` / `_mesa_uniform_matrix` -> `copy_*_to_storage` -> optional `_mesa_propagate_uniforms_to_driver_storage` -> sampler/image fixups.
  - For debugging sampler conflicts, follow `_mesa_update_shader_textures_used` and sampler validation helpers.
  - For data corruption issues, first confirm `size_mul`, `components/vectors`, and packed 16-bit path indexing.

## FILE: `sources/graphics/mesa/src/mesa/main/uniforms.c`

- **Purpose:** GL API-facing dispatch layer for uniform operations plus uniform/block query/binding helpers; forwards almost all heavy logic to `uniform_query.cpp`.
- **Important symbols:**
  - Massive wrapper families: `_mesa_Uniform*`, `_mesa_ProgramUniform*`, matrix variants, 64-bit and bindless variants.
  - Query entrypoints: `_mesa_GetUniform*`, `_mesa_GetnUniform*`, `_mesa_GetUniformLocation*`, `_mesa_GetUniformIndices`, block-name/index queries.
  - Resource binding helpers: `uniform_block_binding`, `shader_storage_block_binding`.
  - Shared logic: `_mesa_update_shader_textures_used`, `_mesa_uniform_attach_driver_storage`, `_mesa_uniform_detach_all_driver_storage`, `mesa_bufferiv`.
- **Key configuration/extension gates:**
  - `ARB_uniform_buffer_object` gates uniform-block APIs.
  - `ARB_shader_storage_buffer_object` gates SSBO block binding.
  - `ARB_shader_atomic_counters` gates atomic counter buffer queries.
  - `glthread`-safe variant support in `_mesa_GetUniformLocation_impl`.
- **Dependencies:**
  - Calls directly into core uniform backend (`_mesa_uniform`, `_mesa_uniform_matrix`, `_mesa_uniform_handle`, `_mesa_get_uniform`).
  - Uses shader-program/resource lookup APIs and enum-to-string diagnostics.
  - Uses state tracker bits for UBOS/SSBOS when bindings change.
- **Integration role:**
  - This is the API glue between the GL dispatch table and Mesa’s uniform core.
  - Keeps command naming/error context accurate per entrypoint while sharing backend logic.
  - Central point for extension-conditional command behavior and parameter validation before backend call.
- **Risks / fragile areas:**
  - Very large, repetitive wrapper surface is error-prone for copy/paste mistakes and inconsistent caller strings.
  - Behavior correctness relies on wrappers passing exact `basicType` and component count to `_mesa_uniform`.
  - Binding helpers must flush state exactly when binding changes; omissions would cause stale driver state.
- **Study notes:**
  - Treat this file as routing/ABI surface, not algorithmic core.
  - If a specific GL command misbehaves, verify wrapper arguments first, then inspect `uniform_query.cpp` backend path.
  - `mesa_bufferiv` is the shared pname remap point for block/atomic-counter queries.

## FILE: `sources/graphics/mesa/src/mesa/main/uniforms.h`

- **Purpose:** Public internal header defining the uniform subsystem interface between API wrappers, shader linkage, and state tracker code.
- **Important symbols:**
  - Core backend prototypes: `_mesa_uniform`, `_mesa_uniform_matrix`, `_mesa_uniform_handle`, `_mesa_get_uniform`.
  - Storage linkage/sync: `_mesa_uniform_attach_driver_storage`, `_mesa_uniform_detach_all_driver_storage`, `_mesa_propagate_uniforms_to_driver_storage`, `_mesa_ensure_and_associate_uniform_storage`.
  - Validation/flush helpers: `_mesa_update_shader_textures_used`, `_mesa_sampler_uniforms_are_valid`, `_mesa_sampler_uniforms_pipeline_are_valid`, `_mesa_flush_vertices_for_uniforms`.
  - Thread-aware query interfaces: `_mesa_GetUniformLocation_impl`, `_mesa_GetActiveUniform_impl`.
  - Built-in uniform descriptors: `gl_builtin_uniform_element`, `gl_builtin_uniform_desc`.
- **Dependencies:**
  - Pulls GLSL type system (`glsl_base_type`), program parameter types, and shader-stage definitions.
  - Exposes C linkage for C/C++ mixed implementation (`extern "C"` guards).
- **Integration role:**
  - Defines the contract between `uniforms.c` (entrypoints) and `uniform_query.cpp` (implementation).
  - Exposes enough symbols for shader/program linking code to attach uniform storage and propagate values.
- **Risks / maintenance notes:**
  - Interface drift risk: prototypes here must stay aligned with C/C++ implementations and dispatch generators.
  - Cross-language ABI sensitivity due to mixed C and C++ translation units.
- **Study notes:**
  - Use this file as the map of subsystem boundaries.
  - When tracing ownership, functions here split naturally into API write/read, storage plumbing, and validation/state-update utilities.

