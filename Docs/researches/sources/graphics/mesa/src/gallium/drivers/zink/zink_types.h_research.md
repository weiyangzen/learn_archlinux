# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_types.h

Source group: `group-021170-a817aee6ee4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_types.h`

### Purpose
Central type/config header for the Zink Gallium driver (OpenGL-on-Vulkan path in Mesa). It defines cross-module ABI: constants, enums, state structs, resource/batch/program/pipeline/context/screen objects, and inline cast helpers used across most Zink compilation units.

### Important Symbols and Configuration
- Global limits/constants:
  - `ZINK_GFX_SHADER_COUNT`, `ZINK_MAX_SHADER_IMAGES`, `ZINK_MAX_BINDLESS_HANDLES`
  - Descriptor-related sizing/count (`ZINK_MAX_DESCRIPTOR_SETS`, `ZINK_MAX_DESCRIPTORS_PER_TYPE`, `MAX_LAZY_DESCRIPTORS`)
  - Memory/suballoc constants (`NUM_SLAB_ALLOCATORS`, `MIN_SLAB_ORDER`, `ZINK_SPARSE_BUFFER_PAGE_SIZE`)
- Runtime global knobs:
  - `extern uint32_t zink_debug;`
  - `extern bool zink_tracing;`
  - `extern enum zink_descriptor_mode zink_descriptor_mode;`
- Key enums:
  - Descriptor taxonomy and modes: `zink_descriptor_type`, `zink_descriptor_mode`, descriptor size indices.
  - Pipeline/dynamic-state variants: `zink_pipeline_idx`, `zink_dynamic_state`, `zink_pipeline_dynamic_state`.
  - Memory/alloc policy: `zink_heap`, `zink_alloc_flag`.
  - Debug bitmask flags: `enum zink_debug`.
- Core state/data models:
  - Synchronization and submission: `zink_tc_fence`, `zink_fence`, `zink_batch_usage`, `zink_batch_state`.
  - GPU memory objects: `zink_bo`, `zink_resource_object`, `zink_resource`.
  - Descriptor systems: `zink_descriptor_data`, `zink_program_descriptor_data`, `zink_batch_descriptor_data`, pool/layout keys.
  - Shader/program/pipeline: `zink_shader`, `zink_shader_module`, `zink_program`, `zink_gfx_program`, `zink_compute_program`, pipeline state structs.
  - Frontend-facing Gallium objects: sampler/image/buffer views, transfer objects, stream output targets.
  - Top-level runtime containers: `zink_screen` and `zink_context`.
- Invariants called out in comments:
  - Push-constant member order must match enum order (`zink_gfx_push_constant_member`).
  - Descriptor set ordering conventions and aliasing (`ZINK_DESCRIPTOR_TYPE_UNIFORMS` aliasing).
  - Batch usage/tracking lifecycle rules are explicitly documented and critical.

### Dependencies
- Vulkan core API types: `vulkan_core.h`, dispatch table integration.
- Mesa Gallium interfaces: `pipe/*`, threaded context/transfer, blitter, vertex state cache.
- Mesa util infrastructure: `set`, `hash_table`, `dynarray`, locks/queues/slab/cache/idalloc, disk cache, perf tracing.
- Shader toolchain: NIR headers and `nir_to_spirv`.
- Platform/optional integrations:
  - `HAVE_LIBDRM` (`renderonly`)
  - `HAVE_RENDERDOC_INTEGRATION` (`renderdoc_app.h`)

### Integration Role
- Serves as the shared contract between major Zink subsystems:
  - Context draw/dispatch path and dynamic rendering state.
  - Descriptor allocation/update path (classic sets + descriptor buffer mode + bindless).
  - Program/shader variant caching, pipeline libraries, and precompile flow.
  - Batch submission, synchronization primitives, and BO/resource hazard tracking.
  - Screen/device capabilities, workarounds, driconf toggles, and Vulkan function access.
- Inline casting helpers (`zink_screen`, `zink_context`, `zink_resource`, etc.) are relied on pervasively for polymorphic Gallium object handling.

### Risks
- High coupling: this header is a choke point; layout/signature changes can ripple widely.
- Concurrency complexity: many locks/fences/queues and shared mutable caches increase race/deadlock risk if invariants drift.
- Descriptor mode bifurcation (`LAZY`/`DB`/bindless) and unioned storage increase state-management fragility.
- Lifetime hazards: reused batch states, pooled descriptors, BO tracking comments indicate strict ordering requirements.
- Bitfields and packed keys/hashes require careful consistency; subtle mismatches can break cache correctness.
- Conditional compilation (`LIBDRM`, RenderDoc, driver workarounds) creates behavior variability across builds/drivers.

### Study Notes
- Read this file as a map of subsystem boundaries; then follow implementations by struct ownership:
  - `zink_screen` (device/global), `zink_context` (per-context), `zink_batch_state` (submission unit), `zink_program`/`zink_shader` (compilation/caching), `zink_resource*` (memory/sync).
- Prioritize understanding documented usage/tracking rules in `zink_batch_usage` comments; they explain many later barrier and lifetime decisions.
- Track descriptor flow end-to-end:
  - program descriptor metadata (`zink_program_descriptor_data`) -> context descriptor state (`zink_descriptor_data`) -> batch descriptor instantiation (`zink_batch_descriptor_data`).
- Keep an eye on “must stay in sync” notes and enum/member ordering constraints; these are common regression points.

