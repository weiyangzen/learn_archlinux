# Research: sources/graphics/mesa/src/vulkan/runtime/vk_render_pass.h

Source group: `group-021832-1568142d3278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/runtime/vk_queue.c`

- **Purpose:** Core runtime implementation of Vulkan queue submission paths (`QueueSubmit2`, `QueueBindSparse`, `QueueWaitIdle`) with support for immediate, deferred, threaded, and threaded-on-demand submit modes.
- **Important symbols/config:**
  - `vk_queue_init`, `vk_queue_finish`, `_vk_queue_set_lost`
  - Submit object lifecycle: `vk_queue_submit_alloc/create/final/destroy`
  - Mode-specific routing in `vk_queue_submit()`
  - Merge logic: `vk_queue_submits_merge`, `vk_queue_merge_submit`
  - Threading: `vk_queue_submit_thread_func`, `vk_queue_enable_submit_thread`
- **Dependencies:** `vk_sync*` stack (binary/timeline/dummy), semaphore/fence/command buffer objects, device lost reporting, c11 threads (`mtx/cnd/thrd`), Vulkan spec-driven behavior around timeline/binary semantics.
- **Integration role:** Central “submit orchestrator” between app-facing queue APIs and driver hook `queue->driver_submit`, including semaphore wait/signal preparation, sparse bind batching, timeline emulation point handling, and fence signaling.
- **Risks/hotspots:**
  - Subtle binary semaphore reset/move behavior in threaded-capable devices.
  - Ownership/lifetime of temporary waits and timeline points during merge/cleanup.
  - Lost-device propagation from thread errors and wait/submit failures.
  - Concurrency correctness around queue draining, pop/push condition variables.
- **Study notes:** Trace end-to-end flow from `vk_common_QueueSubmit2` → `vk_queue_submit_create` → `vk_queue_submit` (mode switch) → `vk_queue_submit_final` to understand semantics and where driver-facing submission actually occurs.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_queue.h`

- **Purpose:** Queue runtime contract and data model for common submit implementation.
- **Important symbols/config:**
  - `struct vk_queue` fields for submit thread state, queue flags/family/index, loss info, debug labels, optional Android semaphore.
  - `driver_submit` callback contract (runtime serializes submits per queue).
  - `vk_queue_lock/unlock` for `VK_KHR_internally_synchronized_queues`.
  - `struct vk_queue_submit` payload schema (waits, command buffers, sparse binds, signals, internal temp/timeline arrays).
- **Dependencies:** `vk_device`, list/dynarray utilities, c11 threads.
- **Integration role:** Shared ABI between common runtime code and per-driver queue implementation.
- **Risks/hotspots:** Internal-only fields in `vk_queue_submit` are easy to misuse in drivers; comments indicate they should be ignored.
- **Study notes:** The comments here are critical to understanding why queue mode can diverge from `vk_device::submit_mode`.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_render_pass.c`

- **Purpose:** Common render pass runtime, including:
  - Legacy `CreateRenderPass` translation to `CreateRenderPass2`
  - Internal render pass object construction
  - Emulation of render pass/subpass behavior on top of dynamic rendering
  - Attachment layout transitions, load/store handling, and dependency barriers.
- **Important symbols/config:**
  - Creation/conversion: `vk_common_CreateRenderPass`, `vk_common_CreateRenderPass2`
  - Begin/end/next wrappers: `vk_common_CmdBeginRenderPass2`, `vk_common_CmdNextSubpass2`, `vk_common_CmdEndRenderPass2`
  - Transition/barrier helpers: `transition_attachment`, `transition_image_range`, `stage_access_for_layout`
  - Pipeline/CB inheritance adapters: `vk_get_pipeline_rendering_create_info`, `vk_get_command_buffer_inheritance_rendering_info`, etc.
  - Sample locations cloning and propagation: `clone_rp_sample_locations`
- **Dependencies:** Command buffer/framebuffer/image/image view state, device dispatch table (`CmdBeginRendering`, `CmdPipelineBarrier2`, etc.), Vulkan extension structs (multiview, FSR/FDM, MRTSS, depth-stencil resolve, rendering attachment flags).
- **Integration role:** Bridges classic render-pass-based applications to render-pass-free driver backends while preserving Vulkan ordering/layout semantics.
- **Risks/hotspots:**
  - Complex multiview + 3D image special handling for automatic transitions.
  - Implicit external dependency insertion correctness.
  - Stack-array sizing tied to computed max barrier counts.
  - `TODO` on preserve attachments indicates potential performance/behavior gaps on tilers.
- **Study notes:** Focus first on `begin_subpass` and `end_subpass`; most correctness logic lives there.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_render_pass.h`

- **Purpose:** Internal render pass representation and helper API for translating render-pass constructs into dynamic rendering-compatible metadata.
- **Important symbols/config:**
  - Core structs: `vk_render_pass`, `vk_subpass`, `vk_subpass_attachment`, `vk_render_pass_attachment`, `vk_subpass_dependency`
  - Helper query APIs for pipeline creation and command buffer inheritance
  - `vk_subpass_dependency_is_fb_local` utility for framebuffer-local dependency detection
  - `VK_GCBIARR_DATA_SIZE` sizing macro for stack scratch data.
- **Dependencies:** Vulkan object/type headers, limits/constants, command-buffer/image forward declarations.
- **Integration role:** Shared schema consumed by `vk_render_pass.c` and potentially drivers implementing render-pass-free paths.
- **Risks/hotspots:** View-mask semantics (`1` for non-multiview) are non-obvious and easy to mishandle if code assumes Vulkan’s raw `0` convention.
- **Study notes:** The inline documentation is dense and highly useful; read comments on `view_mask`, `ial`, and pipeline/inheritance info first.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_sampler.c`

- **Purpose:** Common sampler state parsing/normalization and object lifecycle (`create/init/destroy`).
- **Important symbols/config:**
  - Border color helpers: `vk_border_color_value`, `vk_border_color_is_int`, `vk_sampler_border_color_value`
  - State parsing: `vk_sampler_state_init` processes core fields and `pNext` extensions
  - Object lifecycle: `vk_sampler_init/finish/create/destroy`
- **Dependencies:** Device allocator/object framework, format utilities, YCbCr conversion object/state.
- **Integration role:** Produces canonical, driver-friendly sampler state (including reduction mode, custom border color, component mapping, optional YCbCr conversion linkage).
- **Risks/hotspots:**
  - Custom border color path assumes extension struct presence for custom enums.
  - Android external-format case handled carefully to avoid treating non-YCbCr as YCbCr.
- **Study notes:** Compare `vk_sampler_state` (value-copy, hash-friendly) vs `vk_sampler` (runtime object pointers) to understand separation of concerns.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_sampler.h`

- **Purpose:** Sampler type definitions and APIs for runtime and drivers.
- **Important symbols/config:**
  - `vk_sampler_state` packed/hashable mem-comparable configuration blob (`-Wpadded` guarded)
  - `vk_sampler` runtime object with minimal retained fields + optional conversion pointer
  - `vk_border_color_is_custom` inline helper
- **Dependencies:** Vulkan object system and YCbCr conversion headers.
- **Integration role:** Provides common sampler ABI and canonical state layout for caching/hashing scenarios.
- **Risks/hotspots:** Hash/mem-compare assumption means field ordering/padding changes are correctness-sensitive.
- **Study notes:** `vk_sampler_state` is the key structure for pipeline/resource cache keys.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_semaphore.c`

- **Purpose:** Common semaphore implementation covering creation, timeline wait/signal, external handle capability queries, and platform-specific import/export (FD or Win32).
- **Important symbols/config:**
  - Sync-type selection: `get_semaphore_sync_type`, handle-type filters (`vk_sync_semaphore_*_types`)
  - Creation/destruction: `vk_common_CreateSemaphore`, `vk_common_DestroySemaphore`
  - Timeline APIs: `vk_common_GetSemaphoreCounterValue`, `vk_common_WaitSemaphores`, `vk_common_SignalSemaphore`
  - External interop: `Import/GetSemaphoreFdKHR` or Win32 equivalents
  - Temporary payload handling: `vk_semaphore_reset_temporary`
- **Dependencies:** `vk_sync` backend capabilities, physical-device-supported sync type list, queue submit mode behavior (deferred/threaded interactions), OS APIs (`close`, Win32 handle APIs).
- **Integration role:** Maps Vulkan semaphore semantics to backend sync primitives while enforcing temporary/permanent payload rules and external-handle constraints.
- **Risks/hotspots:**
  - Temporary import semantics and restoration rules are subtle.
  - Sync-FD export on binary semaphores performs reset-like side effects.
  - Compatibility filtering for opaque handle types depends on selected sync backend identity.
- **Study notes:** Read the spec-quoted comments around SYNC_FD export/import and threaded submit interactions; they explain why blocking waits/moves are intentionally placed.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_semaphore.h`

- **Purpose:** Semaphore object layout and active-payload accessor.
- **Important symbols/config:**
  - `struct vk_semaphore` with `type`, `temporary`, and trailing `permanent` `vk_sync`
  - `vk_semaphore_get_active_sync()` chooses temporary if present, else permanent.
- **Dependencies:** Vulkan object base and `vk_sync`.
- **Integration role:** Small but critical abstraction used broadly by queue submission and semaphore APIs.
- **Risks/hotspots:** `permanent` must remain last/8-byte aligned due to overlapping allocation strategy used at creation.
- **Study notes:** Pair this header with `vk_common_CreateSemaphore` allocation logic to understand the struct layout contract.

