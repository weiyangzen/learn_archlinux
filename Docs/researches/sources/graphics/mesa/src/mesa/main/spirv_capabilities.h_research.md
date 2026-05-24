# Research: sources/graphics/mesa/src/mesa/main/spirv_capabilities.h

Source group: `group-021618-825df66e6d74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/mesa/main/shaderapi.c`
- **Purpose:** Core GLSL/SPIR-V API implementation layer (create/attach/source/compile/link/use/query/validate), plus shader include support, shader source dump/replace hooks, and subroutine APIs.
- **Important symbols/configuration:** `_mesa_get_shader_flags()` (`MESA_GLSL`), `_mesa_get_shader_capture_path()` (`MESA_SHADER_CAPTURE_PATH`), `ENABLE_SHADER_CACHE`, `CUSTOM_SHADER_REPLACEMENT`, `ANDROID_SHADER_CAPTURE`, `link_program()`, `shader_source()`, `_mesa_use_program()`, subroutine helpers, ARB_shading_language_include tree structs.
- **Dependencies:** `shaderobj.*` for object lifetime, GLSL compiler entry points (`_mesa_glsl_compile_shader`), state tracker link path (`st_link_shader`), program binary helpers, transform feedback checks, pipeline object iteration, hash/list/ralloc/os helpers.
- **Integration role:** Main dispatch backend for GL shader commands; coordinates compiler, linker, pipeline binding, context dirtying (`FLUSH_VERTICES`, `ST_SET_STATE`), and program install/update across both monolithic programs and program pipelines.
- **Risks:** Very high complexity and many extension-specific branches; mixed no-error/error paths can diverge subtly; manual realloc/free paths in attach/detach/source concatenation are sensitive to OOM/partial updates; shader include path resolution uses mutable shared cursor state (protected in compile-include path, but still subtle).
- **Study notes:** Follow flows in order: `CreateShader` -> `ShaderSource` -> `CompileShader` -> `AttachShader` -> `LinkProgram` -> `UseProgram`; then inspect query paths (`get_programiv`, subroutine queries) and include APIs (`NamedStringARB`/`CompileShaderIncludeARB`) separately.

### FILE: `sources/graphics/mesa/src/mesa/main/shaderapi.h`
- **Purpose:** Public internal interface for shader API services and program-resource/subroutine/include helpers.
- **Important symbols/configuration:** Prototypes for `_mesa_compile_shader`, `_mesa_link_program`, `_mesa_use_program`, program resource query family, shader source dump/read, include-tree entry points, `_mesa_CreateShaderProgramv_impl`.
- **Dependencies:** `glheader`, shader stage enums, BLAKE3 hash type, forward declarations of context/program/shader types.
- **Integration role:** Contract used by core Mesa modules (`shared.c`, shader object management, dispatch code) to call shader API functionality.
- **Risks:** Header drift risk (large API surface); minor typo in `_mesa_set_shader_include_cursor(..., size_t cusor)` parameter name.
- **Study notes:** Map this header against `shaderapi.c` to find stable extension points and cross-module calls.

### FILE: `sources/graphics/mesa/src/mesa/main/shaderimage.c`
- **Purpose:** Shader image unit format mapping, validation, default state, and image bind/multi-bind command implementations.
- **Important symbols/configuration:** `_mesa_get_shader_image_format`, `_mesa_get_shader_image_pixel_type`, `_mesa_get_image_format_class`, `_mesa_is_shader_image_format_supported`, `_mesa_is_image_unit_valid`, `bind_image_texture(s)`; format-class enum for compatibility checks.
- **Dependencies:** texture object/image state (`texobj`, `teximage`), context limits/extensions, state tracker dirty bits (`IMAGES`), shared texture hash lock for multi-bind.
- **Integration role:** Bridges GL image load/store API to internal `gl_image_unit` state and driver-facing dirty state updates.
- **Risks:** Validation semantics differ between core and EXT entry points (intentional but easy to regress); multi-bind per-binding error continuation is subtle and spec-driven; format compatibility by size/class must stay aligned with driver expectations.
- **Study notes:** Compare single-bind and multi-bind error behavior; inspect GLES immutable-texture rule handling in `glBindImageTexture`.

### FILE: `sources/graphics/mesa/src/mesa/main/shaderimage.h`
- **Purpose:** Declarations for shader image format and image-unit state helpers.
- **Important symbols/configuration:** format conversion/query APIs, support test, default/init/free image-unit routines, `_mesa_is_image_unit_valid`.
- **Dependencies:** `glheader`, `formats.h`, `gl_context` forward declaration.
- **Integration role:** Shared interface used by core state and dispatch code to manage image unit state.
- **Risks:** Low; mostly declaration sync risk.
- **Study notes:** Treat as index for image-state functionality; implementation details are in `shaderimage.c`.

### FILE: `sources/graphics/mesa/src/mesa/main/shaderobj.c`
- **Purpose:** Lifetime/refcount/hash-table management for shader objects and shader program objects/data.
- **Important symbols/configuration:** `_mesa_reference_shader`, `_mesa_new_shader`, `_mesa_delete_shader`, `_mesa_reference_shader_program_`, `_mesa_new_shader_program`, `_mesa_clear_shader_program_data`, `_mesa_free_shader_program_data`, lookup/error helpers.
- **Dependencies:** shared shader hash table, atomic refcount helpers, uniform driver-storage detach path, string-to-uint maps for bindings, range-remap utility.
- **Integration role:** Ownership backbone used by shader API, shared-state teardown, and program-link data replacement.
- **Risks:** Locking and refcount ordering are critical; shader/program objects share one hash table and rely on `Type` checks; freeing linked data before object delete is required to avoid use-after-free.
- **Study notes:** Track object states by `{Name, Type, RefCount, DeletePending}` and verify who owns `data` during relink/ProgramBinary.

### FILE: `sources/graphics/mesa/src/mesa/main/shaderobj.h`
- **Purpose:** Shader/shader-program object API and inline stage/subroutine enum conversion helpers.
- **Important symbols/configuration:** lookup/reference/new/delete declarations; `_mesa_shader_enum_to_shader_stage`; subroutine enum<->stage conversion helpers; prefix helper for subroutine uniform naming.
- **Dependencies:** shader enums, macros (`UNREACHABLE`), GL enums.
- **Integration role:** Shared utility header used across compilation/link/resource-query/state code paths.
- **Risks:** Enum mapping helpers must stay consistent with added stages/extensions; `UNREACHABLE` paths imply strict caller correctness.
- **Study notes:** Useful for understanding stage routing in APIs like subroutine queries and per-stage program installs.

### FILE: `sources/graphics/mesa/src/mesa/main/shared.c`
- **Purpose:** Allocate, initialize, reference-count, and free `gl_shared_state`; manage cross-context shared object stores and delayed resource release.
- **Important symbols/configuration:** `_mesa_alloc_shared_state`, `free_shared_state`, `_mesa_reference_shared_state`, `_mesa_release_pending_resource`; shader include init/destroy and mutex setup.
- **Dependencies:** hash tables/sets, default program/texture creation, multiple object subsystems (buffers, FBOs, samplers, sync, memory/semaphore objects), threaded-context helpers.
- **Integration role:** Central shared-object lifecycle manager for all contexts in a share group.
- **Risks:** Teardown ordering is delicate (e.g., free shader-program data before deleting shader objects; FBOs before textures); multi-context resource-release path has concurrency-sensitive bookkeeping.
- **Study notes:** Read allocation and free functions side-by-side to verify symmetry and ordering invariants.

### FILE: `sources/graphics/mesa/src/mesa/main/shared.h`
- **Purpose:** Public interface for shared-state allocation/refcount and pending resource release.
- **Important symbols/configuration:** `_mesa_reference_shared_state`, `_mesa_alloc_shared_state`, `_mesa_release_pending_resource`.
- **Dependencies:** `gl_context`, `pipe_resource`.
- **Integration role:** Minimal entry points consumed by context creation/destruction and buffer-resource cleanup paths.
- **Risks:** Low; contract stability matters because these are central lifecycle hooks.
- **Study notes:** Use with `shared.c` to trace cross-context ownership logic.

### FILE: `sources/graphics/mesa/src/mesa/main/spirv_capabilities.c`
- **Purpose:** Build runtime-supported SPIR-V capability bitset from GL extensions and limits.
- **Important symbols/configuration:** `_mesa_fill_supported_spirv_capabilities`; uses `consts->SpirVExtensions->supported[]`, `ShaderSubgroupSupportedFeatures`, and many extension gates.
- **Dependencies:** `spirv_info.h` capability struct, GL extension struct, constants/limits.
- **Integration role:** Capability gate for GL_ARB_gl_spirv and related SPIR-V extension behavior.
- **Risks:** Capability/extension drift can silently misreport support; mixed conditions (extension + SPIR-V extension flag + numeric limits) are easy to misconfigure.
- **Study notes:** Cross-check each capability assignment against extension spec language and driver-advertised extension tables.

### FILE: `sources/graphics/mesa/src/mesa/main/spirv_capabilities.h`
- **Purpose:** Declaration of SPIR-V capability-fill routine.
- **Important symbols/configuration:** `_mesa_fill_supported_spirv_capabilities`.
- **Dependencies:** `mtypes.h`, `spirv_extensions.h`.
- **Integration role:** Narrow interface between context init/configuration logic and SPIR-V capability population.
- **Risks:** Low; mainly declaration consistency.
- **Study notes:** Small header; all logic is in `.c`.

### FILE: `sources/graphics/mesa/src/mesa/main/spirv_extensions.c`
- **Purpose:** Enumerate and stringify enabled SPIR-V extensions exposed by context.
- **Important symbols/configuration:** `_mesa_get_spirv_extension_count`, `_mesa_get_enabled_spirv_extension`, `_mesa_spirv_extensions_to_string`.
- **Dependencies:** `spirv_supported_extensions` in context constants; `SPV_EXTENSIONS_COUNT` enum.
- **Integration role:** Backend for GL queries that expose SPIR-V extension list.
- **Risks:** Count/list mismatch risk if `count` field and `supported[]` diverge; switch must stay updated with enum additions.
- **Study notes:** Verify extension enumeration order is deterministic and matches API expectations.

### FILE: `sources/graphics/mesa/src/mesa/main/spirv_extensions.h`
- **Purpose:** SPIR-V extension enum/type declarations and query API prototypes.
- **Important symbols/configuration:** `enum SpvExtension`, `struct spirv_supported_extensions { bool supported[]; count; }`.
- **Dependencies:** `mtypes.h`.
- **Integration role:** Canonical extension ID namespace shared by SPIR-V capability and query code.
- **Risks:** Adding new enum values requires coordinated updates to string conversion and any table walkers.
- **Study notes:** Treat enum order as ABI-internal contract for array indexing.

### FILE: `sources/graphics/mesa/src/mesa/main/sse_minmax.c`
- **Purpose:** SSE4.1-optimized min/max scan for unsigned index arrays.
- **Important symbols/configuration:** `_mesa_uint_array_min_max`; alignment pre-loop, vector loop with `_mm_max_epu32`/`_mm_min_epu32`, scalar tail.
- **Dependencies:** `smmintrin.h`, alignment assumptions, fallback scalar handling.
- **Integration role:** Utility fast path likely used in index-bound computations for draw calls.
- **Risks:** Requires SSE4.1 support in build/runtime path; vectorization threshold (`>=8`) is heuristic and may not be optimal across CPUs.
- **Study notes:** Check call sites for feature gating and benchmark rationale if tuning.

### FILE: `sources/graphics/mesa/src/mesa/main/sse_minmax.h`
- **Purpose:** Declaration for SSE min/max utility.
- **Important symbols/configuration:** `_mesa_uint_array_min_max`.
- **Dependencies:** None beyond basic types.
- **Integration role:** Interface used by main draw/index processing code.
- **Risks:** Low; declaration sync only.
- **Study notes:** Pair with non-SSE alternatives to understand dispatch strategy.

### FILE: `sources/graphics/mesa/src/mesa/main/state.c`
- **Purpose:** Central derived-state update engine: program selection, shader resource activity masks, constant updates, and vertex processing mode transitions.
- **Important symbols/configuration:** `_mesa_update_state_locked`, `update_program`, `update_program_constants`, `_mesa_set_active_states`, `_mesa_update_allow_draw_out_of_order`, `_mesa_update_vertex_processing_mode`.
- **Dependencies:** broad core subsystems (textures, lighting, matrices, fixed-function emulation), shader program state, state tracker dirty-bit system (`ST_NEW_*`).
- **Integration role:** Orchestrates all state recomputation before rendering/clear; decides effective programs from GLSL/ARB/ATI/FFP and propagates driver invalidations.
- **Risks:** Highly coupled logic; wrong dirty-bit propagation causes stale state/perf regressions; mixed compatibility/core behavior and mesh/task interactions add complexity.
- **Study notes:** Trace state flow by dirty flags: `ctx->NewState` -> derived updates -> `ctx->NewDriverState` -> `st_invalidate_state`.

### FILE: `sources/graphics/mesa/src/mesa/main/state.h`
- **Purpose:** Declarations and inline helpers for state management and feature-enable predicates.
- **Important symbols/configuration:** `_mesa_update_state*`, `_mesa_set_vp_override`, `_mesa_update_vertex_processing_mode`; inline checks for ATI/ARB program enable, secondary color need, two-sided lighting, polygon front bit.
- **Dependencies:** `mtypes.h`, GL state structs.
- **Integration role:** Shared low-level utility API used across core and driver-facing paths.
- **Risks:** Inline predicates are behavior-critical and easy to desync from implementation assumptions.
- **Study notes:** Good starting point for understanding key “is feature active?” decisions.

### FILE: `sources/graphics/mesa/src/mesa/main/stencil.c`
- **Purpose:** Implements stencil state APIs (legacy, ATI separate, EXT two-side, core separate variants) and initialization.
- **Important symbols/configuration:** `validate_stencil_op/func`, `_mesa_Stencil*` family, `_mesa_ActiveStencilFaceEXT`, `_mesa_init_stencil`; explicit three-state model (`front`, `back`, `EXT back`).
- **Dependencies:** context stencil state, error reporting, state tracker DSA dirty flag (`ST_NEW_DSA`), vertex flush.
- **Integration role:** Converts GL stencil commands into internal per-face state while honoring extension/version semantic differences.
- **Risks:** Semantics differ across APIs/extensions; face-index conventions (`0/1/2`) are non-obvious and bug-prone; frequent flush/state updates can impact performance if called redundantly.
- **Study notes:** Keep a mapping cheat-sheet for which API writes which face slots.

### FILE: `sources/graphics/mesa/src/mesa/main/stencil.h`
- **Purpose:** Stencil API declarations plus inline helpers for clamped ref value and stencil-enabled/write-enabled/two-sided checks.
- **Important symbols/configuration:** `_mesa_get_stencil_ref`, `_mesa_stencil_is_enabled`, `_mesa_stencil_is_two_sided`, `_mesa_stencil_is_write_enabled`.
- **Dependencies:** `gl_context`, stencil/drawbuffer visual state.
- **Integration role:** Shared helper layer for state validation and backend decisions.
- **Risks:** `_mesa_get_stencil_ref` depends on draw framebuffer stencil bit count; callers must ensure drawbuffer is valid.
- **Study notes:** Use alongside `stencil.c` to connect API writes to runtime predicate behavior.

