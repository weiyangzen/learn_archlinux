# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/layers/anv_doom64.c

Source group: `group-021580-60f101617d04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/vulkan_hasvk/layers/anv_doom64.c`

### Purpose
Implements a targeted Vulkan layer workaround for DOOM 64 texture atlas corruption on Intel ANV/HASVK.  
It intercepts specific `vkCmdPipelineBarrier` image layout transitions and rewrites repeated `UNDEFINED -> TRANSFER_DST_OPTIMAL` transitions to preserve existing image contents (by substituting old layout with `SHADER_READ_ONLY_OPTIMAL` after first use per image).

### Important Symbols / Configuration
- `doom64_CmdPipelineBarrier(...)`
  - Core workaround hook.
  - Applies only when:
    - `imageMemoryBarrierCount == 1`
    - barrier exists
    - `oldLayout == VK_IMAGE_LAYOUT_UNDEFINED`
    - `newLayout == VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL`
  - Tracks whether image has already been “defined”.
  - First match: records image in set.
  - Subsequent matches: copies barrier to local `fixed_barrier`, changes `oldLayout` to `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`, then forwards.
- `doom64_CreateImage(...)`
  - Lazily initializes `device->workarounds.doom64_images` with `_mesa_pointer_set_create(NULL)`.
  - Returns `VK_ERROR_OUT_OF_HOST_MEMORY` on set allocation failure.
  - Delegates actual image creation to `anv_CreateImage`.
- `doom64_DestroyImage(...)`
  - Removes destroyed image from tracking set.
  - If set becomes empty (`!defined_images->entries`), destroys set and clears pointer.
  - Delegates actual destruction to `anv_DestroyImage`.
- Data path:
  - `device->workarounds.doom64_images` is the per-device pointer set used for layout-tracking state.

### Dependencies
- Mesa utility set API: `util/set.h`
  - `_mesa_pointer_set_create`, `_mesa_set_search`, `_mesa_set_add`, `_mesa_set_remove_key`, `_mesa_set_destroy`.
- ANV internal types/macros: `anv_private.h`
  - `ANV_FROM_HANDLE`, `anv_cmd_buffer`, `anv_device`, `anv_image`.
- Vulkan common entrypoint forwarding: `vk_common_entrypoints.h`
  - `vk_common_CmdPipelineBarrier`.
- Standard `memcpy`/`assert` usage via included headers transitively.

### Integration Role
- Acts as a thin compatibility shim layer around standard ANV entrypoints:
  - pre-processes selected barrier calls,
  - manages minimal per-image state lifetime via image create/destroy hooks,
  - forwards all normal behavior to underlying ANV/common Vulkan functions.
- Scope is intentionally narrow: only a known bad application pattern is patched.

### Risks / Edge Cases
- Heuristic is very specific (`single image barrier` case only); multi-barrier patterns are not corrected.
- State tracking keyed by image pointer identity; assumes stable handle-to-object mapping.
- Uses coarse “defined once” semantics, not full per-subresource/per-layout tracking.
- Potential false positives if unrelated apps exhibit same barrier pattern.
- Empty-set detection relies on `defined_images->entries`; correctness depends on Mesa set internals contract.

### Study Notes
- This is an app-specific spec-violation mitigation: game relies on content preservation after `UNDEFINED` layout, which Vulkan does not guarantee.
- Design intentionally avoids full layout tracker complexity; minimal interception reduces overhead/risk surface.
- Good follow-up reading: where this layer is conditionally enabled (app detection / workaround toggles) and lifecycle of `device->workarounds` in ANV device init/teardown.

