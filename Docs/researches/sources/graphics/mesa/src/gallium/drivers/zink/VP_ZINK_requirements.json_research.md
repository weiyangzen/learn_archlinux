# Research: sources/graphics/mesa/src/gallium/drivers/zink/VP_ZINK_requirements.json

Source group: `group-021163-c2b9f3817e03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/VP_ZINK_requirements.json`
- **Purpose:** Vulkan Profile definition for Zink’s OpenGL feature levels (GL 2.1 through 4.6), including baseline, optimal, and optional capability sets.
- **Important symbols/config:**  
  - `capabilities`: named requirement blocks (extensions/features/properties/formats).  
  - `profiles`: composed capability stacks like `VP_ZINK_gl46_baseline` and `VP_ZINK_gl46_optimal`.  
  - Alternative capability groups are expressed as arrays-of-arrays (e.g., Vulkan 1.0 extension path vs Vulkan 1.2+ core feature path).
- **Dependencies:** Khronos Vulkan Profile schema (`profiles-0.8.2-326.json`), Vulkan extension/feature/property names, format feature checks.
- **Integration role:** Serves as contract for device support gating and tooling (`check_requirements` path in build), mapping OpenGL requirements onto Vulkan capabilities for Zink.
- **Risks:** Capability drift as Vulkan evolves (many maintenance/ext versions), incorrect OR-grouping interpretation, and strict format/property thresholds causing false negatives on borderline drivers.
- **Study notes:** Start from `VP_ZINK_gl46_optimal` to understand full superset; then compare to `gl46_baseline` and earlier profiles to see incremental GL-level deltas.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/driinfo_zink.h`
- **Purpose:** Zink-specific DRI configuration options exposed to users.
- **Important symbols/config:**  
  - Debug: `dual_color_blend_by_location`, `radeonsi_inline_uniforms`.  
  - Performance: `mesa_glthread_driver`, `zink_shader_object_enable`.  
  - Quality: `zink_emulate_point_smooth`.
- **Dependencies:** DRI option macros from Mesa’s driconf system.
- **Integration role:** Runtime feature toggles influencing shader behavior, threading, and compatibility workarounds.
- **Risks:** Options can enable non-default paths (shader object / point smooth emulation) that may have perf or correctness tradeoffs depending on driver.
- **Study notes:** Track where each option is read in Zink to understand real behavioral impact.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/meson.build`
- **Purpose:** Build definition for libzink sources, generated files, tests, and optional tools.
- **Important symbols/config:**  
  - `files_libzink`: main compilation units.  
  - `custom_target` generators: `zink_device_info`, `zink_instance`, `zink_nir_algebraic.c`.  
  - Darwin/MoltenVK include probing and Obj-C compile mode adjustments.
- **Dependencies:** Python generator scripts, Vulkan XML (`vk_api_xml`), NIR tooling, Gallium/Mesa utility deps, Vulkan WSI deps.
- **Integration role:** Produces static `libzink`, exports `driver_zink` dependency, wires in requirement checker (`subdir('check_requirements')`) when tools include zink.
- **Risks:** Platform-specific include discovery for MoltenVK is fragile; generator failures block build early.
- **Study notes:** If editing Vulkan entrypoints/features, inspect generator scripts and generated headers first.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_batch.c`
- **Purpose:** Core batch lifecycle and submission engine (batch-state allocation/reset/reuse, resource tracking, queue submission, synchronization).
- **Important symbols/config:**  
  - State lifecycle: `create_batch_state`, `zink_start_batch`, `zink_end_batch`, `zink_reset_batch_state`, `zink_batch_reset_all`.  
  - Submission worker: `submit_queue` builds multi-stage `VkSubmitInfo` chain (acquire waits, fd waits, cmdbufs, internal/user signals).  
  - Tracking: resource/program references, hash-assisted lookup (`buffer_indices_hashlist`), OOM heuristic (`check_oom_flush`), usage/fence wait helpers.
- **Dependencies:** Vulkan command pools/buffers/semaphores/timeline sync, Zink resource/query/program/descriptor/fence systems, util dynarray/set/atomics/locks.
- **Integration role:** Central coordinator connecting command recording, synchronization, deferred destruction, and cross-context batch reuse.
- **Risks:** High synchronization complexity (lock ordering + cross-context waits), potential stalls/deadlocks in unflushed multi-context waits, and subtle hazards around unordered/reordered command buffers.
- **Study notes:** Follow one full frame path: `zink_start_batch` -> resource/program refs -> `zink_end_batch` -> `submit_queue` -> `reset_batch_state_internal`.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_batch.h`
- **Purpose:** Public batch API and inline helpers for batch usage tracking.
- **Important symbols/config:**  
  - Lifecycle APIs (`zink_start_batch`, `zink_end_batch`, reset/destroy).  
  - Usage helpers (`zink_batch_usage_set/unset/matches/exists`, wait/check functions).  
  - List utility `zink_batch_state_append`.
- **Dependencies:** `zink_types.h`, Vulkan core types, util containers, `zink_fence.h`.
- **Integration role:** Contract layer used by resources/BOs/programs and higher-level context operations for synchronization and lifetime.
- **Risks:** Inline usage semantics rely on `submit_count` discipline across producers/consumers; misuse can create stale-usage false positives/negatives.
- **Study notes:** Read alongside `zink_bo.h` usage helpers; they share the same submit-count consistency model.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_blit.c`
- **Purpose:** Blit/resolve implementation and path selection across Vulkan native operations, copy-region fast path, and util_blitter fallback.
- **Important symbols/config:**  
  - Fast paths: `blit_resolve`, `blit_native`, `try_copy_region`.  
  - Fallback orchestration: `zink_blit_begin`, `util_blitter_blit`, stencil fallback logic.  
  - Hazard management: `apply_dst_clears`, `zink_blit_barriers`, swapchain readback via Kopper, unordered blitting on reordered cmdbuf.
- **Dependencies:** Zink clear/resource/screen/query/kopper helpers; util blitter/format/rect APIs; Vulkan image blit/resolve commands.
- **Integration role:** Converts Gallium blit requests into best available backend path while preserving pending clears, renderpass state, and synchronization correctness.
- **Risks:** Many conditional gates (formats/aspects/samples/layouts) make regression surface large; unordered path state-save/restore is particularly sensitive.
- **Study notes:** Build a decision table from `zink_blit` entry: resolve vs copy vs native blit vs blitter fallback, and include swapchain/readback cases.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_bo.c`
- **Purpose:** Buffer object allocator/manager for Zink, including slab suballocation, reusable cache, sparse backing management, mapping, and dmabuf/KMS interop.
- **Important symbols/config:**  
  - Allocation paths: `zink_bo_create` -> slab / sparse / direct allocation (`bo_create_internal`).  
  - Sparse memory: commitment/backing chunk management (`sparse_backing_alloc/free`, `zink_bo_commit`).  
  - Lifetime/cache: `bo_destroy_or_cache`, `pb_cache`, slab reclaim callbacks.  
  - CPU mapping: `zink_bo_map` / `zink_bo_unmap` with refcounted map_count.
- **Dependencies:** Vulkan memory APIs, Mesa `pb_*` slab/cache managers, screen heap maps/memory props, optional libdrm for dma-buf handle translation.
- **Integration role:** Underpins all resource memory behavior and strongly influences performance, fragmentation, and synchronization behavior.
- **Risks:** Sparse commit/uncommit logic is complex and leak-prone on allocation/metadata failures; lock interactions with queue lock can stall if misused; cache/suballoc heuristics are workload-sensitive.
- **Study notes:** Trace each BO class separately (slab-backed, real cached, sparse) to avoid conflating code paths.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_bo.h`
- **Purpose:** BO interface + inline policy helpers for heap/type mapping and usage synchronization checks.
- **Important symbols/config:**  
  - Heap/domain mapping: `zink_alloc_flags_from_heap`, `vk_domain_from_heap`, `zink_heap_from_domain_flags`, `zink_mem_type_idx_from_types`.  
  - Usage helpers: `zink_bo_has_usage`, `zink_bo_usage_matches`, completion/wait wrappers, `zink_bo_usage_set/unset`.
- **Dependencies:** `zink_types.h`, `zink_batch.h`.
- **Integration role:** Shared utility surface used by resource/batch layers to enforce consistent BO memory and synchronization semantics.
- **Risks:** Inline usage logic depends on subtle `submit_count` comparisons; incorrect caller assumptions can cause premature reuse or unnecessary stalls.
- **Study notes:** Validate all usage-check callsites with read/write access flags and expected batch ownership.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_clear.c`
- **Purpose:** Clear handling for framebuffer, texture, and buffer paths, including deferred clear tracking and explicit clear emission.
- **Important symbols/config:**  
  - Immediate in-renderpass clear: `clear_in_rp`.  
  - Deferred clear bookkeeping: `zink_fb_clears_*`, clear arrays per attachment, scissor/conditional metadata.  
  - Specialized paths: `zink_clear_texture_dynamic`, `zink_clear_buffer`, render-target/depth-stencil clear wrappers.
- **Dependencies:** Zink batch/blit/surface/context helpers, util blitter/format/framebuffer helpers, Vulkan dynamic rendering + clear commands.
- **Integration role:** Bridges Gallium clear semantics to Vulkan loadOp/clear commands while minimizing bandwidth via deferred clears and discard logic.
- **Risks:** Deferred-clear merging/discard logic is correctness-sensitive (especially partial/scissored clears and layer mismatches); recursive clear flows can be hard to reason about.
- **Study notes:** Track state bits (`clears_enabled`, `rp_clears_enabled`, `rp_loadop_changed`, conditional flags) through a sequence of partial clears then blits.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_clear.h`
- **Purpose:** Public interface for clear operations and framebuffer-clear helper utilities.
- **Important symbols/config:**  
  - API entry points: `zink_clear`, `zink_clear_texture_dynamic`, `zink_clear_buffer`, `zink_clear_render_target`, `zink_clear_depth_stencil`.  
  - Deferred-clear helpers/inlines: clear element access/count, explicitness checks, full-clear existence.
- **Dependencies:** `zink_types.h`, `zink_screen.h`, util rect/dynarray-backed clear storage.
- **Integration role:** Defines callable clear contract used by blit and general render paths.
- **Risks:** Header inlines encode behavior assumptions (e.g., explicit clear criteria) that must stay synchronized with `zink_clear.c`.
- **Study notes:** Treat this header as semantic index; implementation details and corner cases live in `zink_clear.c`.

