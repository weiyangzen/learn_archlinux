# Research: sources/graphics/mesa/src/compiler/shader_enums.h

Source group: `group-020836-8fee5ee4fde0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/shader_enums.h`

**Purpose**
- Central enum/constant contract for Mesa shader/compiler pipeline across GL, Vulkan, and OpenCL-facing paths.
- Defines canonical IDs for stages, varyings, system values, primitive types, interpolation/access qualifiers, and related bitmasks.
- Provides inline classification/helpers used broadly in compile/link/lowering code.

**Important symbols/configuration**
- Shader stages: `mesa_shader_stage` (`MESA_SHADER_VERTEX` … `MESA_SHADER_KERNEL`) plus helpers like `mesa_shader_stage_is_graphics`, `mesa_shader_stage_is_rt`, `mesa_shader_stage_uses_workgroup`.
- Stage-count macros: `MESA_SHADER_STAGES`, `MESA_VULKAN_SHADER_STAGES`, `MESA_ALL_SHADER_STAGES`; ordering comments indicate linker/pipeline ordering requirements.
- Vertex I/O enums and masks: `gl_vert_attrib`, `VERT_ATTRIB_*`, `VERT_BIT_*`.
- Varying slots: `gl_varying_slot`, `VARYING_SLOT_*`, `NUM_TOTAL_VARYING_SLOTS`, `VARYING_BIT_*`; includes aliasing for mesh/task and packed 16-bit varying slots.
- System values: very large `gl_system_value` enum (`SYSTEM_VALUE_*`) spanning subgroup, draw params, FS inputs, compute/workgroup IDs, ray tracing, mesh/task, vendor-specific builtins.
- Fragment output enums: `gl_frag_result`, depth/stencil layout enums.
- Memory/access flags: `enum gl_access_qualifier` bitfield (`ACCESS_COHERENT`, `ACCESS_NON_UNIFORM`, `ACCESS_ATOMIC`, vendor flags, etc.).
- Primitive and tessellation definitions: `mesa_prim`, `tess_primitive_mode`, `gl_tess_spacing`; helpers like `mesa_vertices_per_prim`, `u_decomposed_prims_for_vertices`, `u_reduced_prim`.

**Dependencies**
- Includes `util/macros.h` and `util/u_debug.h` (or `libcl/libcl.h` under OpenCL).
- Relies on `BITFIELD_BIT/BITFIELD_RANGE/BITFIELD64_*`, `ENUM_PACKED`, `static_assert`, `debug_printf`.
- Exported string conversion decls (`*_name`, `*_to_string`, etc.) imply companion implementation files must stay synchronized.

**Integration role**
- Acts as ABI-like shared vocabulary between parser/frontends, NIR, linker, optimization/lowering passes, and drivers.
- Inline helpers encode policy assumptions (which stages are graphics/compute/mesh/RT, primitive decomposition semantics) that downstream logic depends on.
- Comments explicitly call out coupled update points (e.g., varying enum changes requiring updates in print/link helpers).

**Risks**
- High regression risk when adding/reordering enum values: many bitmasks and ordinal assumptions depend on stable numeric layout.
- Alias values in `gl_varying_slot` (multiple semantic names sharing numeric slots) can cause subtle stage-specific misuse.
- Stage-count macros and “must be last” constraints can silently break array sizing or pipeline ordering.
- `ACCESS_*` flags are semantically dense; wrong combinations can introduce memory model/coherency bugs.

**Study notes**
- Treat this file as canonical schema; verify all downstream switch tables/string mappers when changing enums.
- Pay attention to comments documenting invariants (contiguous ranges, GL/Vulkan-only subsets, packed 16-bit varying model).
- For debugging I/O bugs, start from `inputs_read/outputs_written` users and map through `VARYING_SLOT_*`/`SYSTEM_VALUE_*` here.

---

## FILE: `sources/graphics/mesa/src/compiler/shader_info.h`

**Purpose**
- Defines `shader_info`, the per-shader metadata record populated during/after NIR construction and used across optimization, linking, and backend codegen decisions.
- Captures resource usage, I/O usage, execution model details, and stage-specific behavioral flags.

**Important symbols/configuration**
- Core identity: `name`, `label`, `internal`, `source_blake3`, `stage`, `prev_stage`, `next_stage`.
- Resource/accounting fields: `num_textures/ubos/abos/ssbos/images`, bitsets (`textures_used`, `samplers_used`, `images_used`, etc.).
- I/O usage masks: `inputs_read`, `outputs_written/read`, indirect-access masks, patch/per-primitive/per-view masks, 16-bit I/O masks.
- System values: `BITSET_DECLARE(system_values_read, SYSTEM_VALUE_MAX)` tightly coupled to `shader_enums.h`.
- Execution/workgroup metadata: `shared_size`, `task_payload_size`, `workgroup_size`, subgroup sizing fields, `float_controls_execution_mode`.
- Many optimization/semantic flags: e.g., `writes_memory`, `io_lowered`, `var_copies_lowered`, barrier/bindless/printf/legacy-math controls, race model (`assume_no_data_races`).
- Stage-specific `union` sections:
- `vs`: double inputs, edge flag, window-space position, AMD blit SGPR mode.
- `gs`: input/output primitive, vertices/invocations, streams, `uses_end_primitive`.
- `fs`: discard/fetch, quad/helper requirements, sample shading, early tests, interlocks, depth/stencil layouts, blend mode mask.
- `cs`: hints, variable shared mem, cooperative matrix, pointer size, AMDX enqueue fields.
- `tess`: primitive/spacing/ccw/point mode and cross-invocation input/output dependency masks.
- `mesh` (task+mesh): cross-invocation output access, task->mesh dispatch dims, output limits, primitive type, NV compatibility flag.

**Dependencies**
- Includes `util/bitset.h`, `util/mesa-blake3.h`, `shader_enums.h`, `<stdint.h>`.
- Uses enum/types from `shader_enums.h` (`mesa_shader_stage`, `mesa_prim`, `gl_derivative_group`, `gl_frag_depth_layout`, etc.).
- Fixed-size constants (`MAX_XFB_BUFFERS`, `MAX_INLINABLE_UNIFORMS`) define array footprints and packing expectations.

**Integration role**
- Primary data interface between NIR analysis passes and backend/lowering decisions.
- Enables cross-stage/link-time reasoning (`prev_stage/next_stage`, TES/TCS read masks, interpolation qualifiers).
- Backend-specific toggles are embedded with generic metadata, so drivers can consume one structure rather than separate side channels.

**Risks**
- Bitfield packing and mixed-width fields make ABI/layout-sensitive changes risky (especially cross-C/C++ boundaries and serialization/debug tools).
- Semantic drift risk: flags like `io_lowered`, `known_interpolation_qualifiers`, `assume_no_data_races` must remain consistent with pass ordering.
- Stage-union misuse is easy if code reads wrong branch for current `stage`.
- Enum expansion in `shader_enums.h` can invalidate mask assumptions (`SYSTEM_VALUE_MAX`, varying bit widths) if not updated together.

**Study notes**
- Read this struct alongside producers/consumers in NIR passes to understand which fields are authoritative vs advisory.
- For bugs, first classify by domain: I/O masks, resource counts, memory/barrier semantics, or stage-specific union fields.
- Treat comments as contract text; many fields encode API-spec behaviors (GL/Vulkan semantics) rather than implementation convenience.

