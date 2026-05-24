# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_resource.h

Source group: `group-021168-dc4c65391ca6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_resource.c`

**Purpose**
- Core Zink resource lifecycle and data-path implementation: create/destroy buffers/images, memory allocation/binding, external handle import/export, map/unmap/subdata, copy-region tracking, and Gallium `pipe_screen`/`pipe_context` resource hooks.

**Important symbols and configuration**
- Creation pipeline:
  - `resource_create()` -> `resource_object_create()` -> `create_buffer()` / `create_image()` -> `allocate_bo()`.
  - Image capability negotiation: `init_ici()`, `set_image_usage()`, `eval_ici()`, `check_ici()`, `double_check_ici()`.
- External/share paths:
  - `get_export_flags()`, `zink_resource_get_handle()`, `zink_resource_from_handle()`, `zink_memobj_*`, `zink_resource_from_memobj()`.
  - DMABUF and modifiers are heavily gated by `EXT_image_drm_format_modifier` and external memory extensions.
- Mapping/transfer paths:
  - Buffer map logic: `zink_buffer_map()` with invalidate/discard/staging/uploader fallback and usage wait logic.
  - Image map logic: `zink_image_map()` with staging buffer fallback for non-linear/non-host-visible images.
  - Subdata fast path with host image copy: `zink_image_subdata()` and `zink_resource_image_hic_transition()`.
- Copy/barrier tracking:
  - `zink_resource_copy_box_intersects()`, `zink_resource_copy_box_add()`, `zink_resource_copies_reset()`.
- Platform/feature conditionals:
  - `ZINK_USE_DMABUF` (non-Apple), Win32 vs FD handle paths, MoltenVK-specific guards (`MVK_VERSION`), host image copy extension handling.

**Dependencies**
- Tight coupling with:
  - BO/memory usage tracking (`zink_bo.*`, `zink_batch.*`).
  - Context and sync/fence behavior (`zink_context.*`, `zink_fence.*`).
  - Format/property helpers (`zink_format.*`, `vk_format`, `util/format`).
  - Kopper swapchain/displaytarget integration (`zink_kopper.*`).
  - Gallium transfer helper API (`u_transfer_helper`).

**Integration role**
- This is the main bridge between Gallium resource semantics and Vulkan resource/memory rules in Zink.
- It wires screen/context callbacks (`zink_screen_resource_init`, `zink_context_resource_init`) and enforces compatibility for modifiers, mutable formats, sparse resources, host-visible mapping, and external sharing.

**Risks / sharp edges**
- Extremely branch-heavy capability negotiation (`pNext` chains, tiling/modifier retries) is fragile and hard to reason about.
- Non-coherent memory maintenance is subtle; incorrect flush/invalidate direction or range choice can cause stale data or perf regressions.
- Rebind/copy-on-bind upgrade path (`add_resource_bind`) can be expensive and synchronization-sensitive.
- External handle lifecycle (dup/close, import/export type matching) is platform-specific and easy to break.
- Copy-box tracking can grow large (`>100` warning), suggesting potential barrier/perf pathologies under heavy copy workloads.

**Study notes**
- Follow one end-to-end flow first: `resource_create` for a 2D image with dmabuf modifier, then map/unmap path.
- Then study buffer map invalidation path (`PIPE_MAP_DISCARD_*`) to understand Zink’s CPU/GPU sync strategy.
- Keep Vulkan extension matrix nearby while reading (`EXT_host_image_copy`, `EXT_image_drm_format_modifier`, external memory extensions).

---

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_resource.h`

**Purpose**
- Public/internal resource API surface for Zink resource operations, plus critical inline helpers for BO usage/synchronization tracking.

**Important symbols and configuration**
- Driver-private bind/map bits:
  - `ZINK_BIND_DESCRIPTOR`, `ZINK_BIND_MUTABLE`, `ZINK_BIND_DMABUF`, `ZINK_BIND_TRANSIENT`, `ZINK_BIND_VIDEO`.
  - `ZINK_MAP_TEMPORARY`, `ZINK_MAP_QBO`.
- Lifecycle and integration entry points:
  - `zink_screen_resource_init()`, `zink_context_resource_init()`, `zink_destroy_resource_object()`.
- Synchronization/usage helpers:
  - Inline wrappers around `zink_bo_*` and batch tracking, e.g. `zink_resource_usage_wait`, `zink_batch_resource_usage_set`.
- Utility interfaces:
  - Transfer layout setup, depth/stencil split helpers, copy-box tracking APIs, BDA getter.

**Dependencies**
- Depends on Zink core types and BO/batch/kopper headers.
- Exposes helpers used across command submission, renderpass load-op decisions, dmabuf export tracking, and swapchain acquire submission.

**Integration role**
- Serves as the contract used by other Zink modules to interact with resources without reimplementing synchronization policy.
- Encodes shared invariants: resource validity updates, usage marking, exportable resource tracking, and swapchain acquire handling in batch usage setup.

**Risks / sharp edges**
- Many important behaviors are in `static inline` code, so semantic changes here have broad, non-obvious cross-module impact.
- Usage APIs assume `res->obj->bo` exists; special objects (display-target dummy BO, aux/import cases) require care.
- Private bind-bit namespace is near upper bit range; misuse can collide with external expectations if not consistently handled.

**Study notes**
- Read this header together with `zink_bo.h`/`zink_batch.h` to understand actual synchronization semantics.
- Focus on `zink_batch_resource_usage_set()` to see where resource validity and export bookkeeping are coupled to batch submission.

