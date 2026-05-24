# Research: sources/graphics/mesa/src/intel/vulkan/anv_private.h

Source group: `group-021558-c6b4cf539a06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_private.h`

### Purpose
Master internal header for Mesa’s Intel Vulkan driver (`anv`). It centralizes:
- Core driver object models (`anv_instance`, `anv_physical_device`, `anv_device`, `anv_queue`, `anv_cmd_buffer`).
- Internal memory/address/state abstractions.
- Descriptor/pipeline/shader binding metadata.
- Image/surface/aux state handling.
- Command emission helpers and sync/flush semantics.
- Gen-specific dispatch plumbing (`gfx9`/`gfx11`/`gfx12`/`gfx125`/`gfx20`/`gfx30`/`gfx35`).

It is effectively the internal contract across most `anv` compilation units.

### Important symbols and configuration
- Memory/BO:
  - `enum anv_bo_alloc_flags`: key policy surface for allocation behavior (mapping, coherence, external/imported, local/system mem, TR-TT, protected, compression, null-initialized heap, etc.).
  - `struct anv_bo`, `anv_device_alloc_bo`, `anv_vma_alloc/free`, `anv_bo_cache`.
- Addressing/state allocators:
  - `struct anv_address` + helpers (`anv_address_physical`, `anv_address_map`, add/aligned add).
  - `anv_block_pool`, `anv_state_pool`, `anv_state_stream`, reserved pools.
- Pipeline/shader binding:
  - `struct anv_pipeline_bind_map`, `anv_pipeline_binding`, `anv_push_range`, descriptor-set sentinel constants (`ANV_DESCRIPTOR_SET_*`).
  - `struct anv_shader`, `struct anv_shader_internal`, shader heap APIs.
- Device topology/capability:
  - `struct anv_physical_device` (queue families, memory types/heaps, VA ranges, feature/workaround toggles).
  - `struct anv_instance` runtime/perf/workaround knobs.
- Command execution:
  - `struct anv_batch`, emission macros (`anv_batch_emit*`, `anv_pack_struct`), relocation tracking.
  - `struct anv_cmd_state`, `anv_cmd_graphics_state`, `anv_cmd_compute_state`, `anv_cmd_ray_tracing_state`.
- Synchronization/flush:
  - `enum anv_pipe_bits`, `enum anv_query_bits`, pending barrier bookkeeping helpers.
- Image/descriptor model:
  - `struct anv_image`, `anv_image_view`, `anv_surface_state`, `anv_descriptor_set_layout`, `anv_descriptor_set`, write/update helpers.
- Debug/perf:
  - `anv_perf_warn`, `anv_finishme`, `ANV_DEBUG(...)`, utrace/perf hooks, memory report/address binding report macros.

### Dependencies
- Heavy dependency fan-in from Mesa common/util layers (`intel_*`, `isl`, `blorp`, `brw`, `vk_*`, `u_trace`, alloc/hash/list/bitset helpers).
- Vulkan loader/ICD headers (`vulkan.h`, `vk_icd.h`) and WSI types (`wl_*`, `xcb_*`, `wsi_common.h`).
- Generation-specific declarations included via repeated `anv_genX.h` inclusion pattern.

### Integration role
- Defines ABI-like internal structs shared across `.c` files; field layout stability matters inside driver.
- Encodes cross-cutting policy: memory placement, descriptor path (direct/indirect/buffer), sparse/TR-TT behavior, aux/compression tracking, and queue/engine routing.
- Command construction and synchronization logic depend on these enums/macros being consistent with gen-specific emit code.
- Acts as bridge between Vulkan frontend objects and Intel HW packet/state programming.

### Risks and maintenance hotspots
- Header breadth/coupling: very high rebuild impact and easy to introduce unintended cross-module coupling.
- Flag combinatorics: `anv_bo_alloc_flags`, descriptor data/layout modes, and aux/clear/layout state mappings are easy to misuse.
- Gen-conditional behavior: many paths hinge on `devinfo->ver/verx10`; regressions likely when adding new gens/workarounds.
- Concurrency pitfalls: multiple mutex-protected subsystems (`bo_cache`, shader replay, embedded samplers, TR-TT state) plus lock-free freelists.
- Address correctness: canonical address assumptions, offset arithmetic, aux/TR-TT alignment rules, and slab-parent BO behavior are error-prone.
- Macro-heavy command emission: compile-time convenience but weaker type/debug ergonomics.

### Study notes
- Read in layers:
  1. Object graph (`instance` → `physical_device` → `device` → `queue/cmd_buffer`).
  2. Memory model (`anv_bo`, `anv_address`, state/block pools, VA ranges).
  3. Descriptor/shader binding (`anv_pipeline_bind_map`, descriptor layouts/sets).
  4. Image/aux state transitions and clear/resolve ops.
  5. Barrier/pipe bits and command emission helpers.
- While tracing behavior, pair this header with:
  - gen-specific emit files (`genX` command emission),
  - descriptor update paths,
  - image layout/aux transition implementations,
  - sparse/TR-TT submission paths.

