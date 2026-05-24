# Research: sources/graphics/mesa/src/intel/vulkan/layers/anv_android_layer.c

Source group: `group-021570-c4808859ad95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/vulkan/layers/anv_android_layer.c`
- **Purpose**: Android-specific ANV layer hook for `CreateImageView` that blocks unsupported ASTC usage on newer Intel gfx (>= 12.5) to prevent GPU hangs.
- **Important symbols/config**:
  - `anv_android_CreateImageView(...)`
  - `vk_format_description(...)` + `util_format_description.layout`
  - Guard: `UTIL_FORMAT_LAYOUT_ASTC`, `device->info->verx10 >= 125`, `has_astc_ldr`, `emu_astc_ldr`
- **Dependencies**: `anv_private.h` (device/physical structs, `anv_CreateImageView`, `vk_errorf`), Mesa util format metadata.
- **Integration role**: Thin wrapper before core `anv_CreateImageView`; enforces runtime capability policy in a layer-style entrypoint.
- **Risks**:
  - Uses `VK_ERROR_OUT_OF_HOST_MEMORY` for unsupported format; semantically odd and may mislead apps.
  - Gate is specific to ASTC + gfx125+, so other unsafe format paths depend on other checks.
- **Study notes**: Track where this entrypoint is enabled (Android/app-quirk selection) and whether error code choice is intentional ABI behavior.

### `sources/graphics/mesa/src/intel/vulkan/layers/anv_doom64.c`
- **Purpose**: Game-specific workaround for DOOM 64 invalid layout transitions that assume preserved content after `UNDEFINED`.
- **Important symbols/config**:
  - `anv_doom64_CmdPipelineBarrier(...)` rewrites `oldLayout` on repeated atlas updates.
  - Per-device tracking set: `device->workarounds.doom64_images` (`_mesa_pointer_set_create`, `_mesa_set_search/add/remove_key`).
  - Lifecycle hooks: `anv_doom64_CreateImage`, `anv_doom64_DestroyImage`.
- **Dependencies**: `util/set.h`, `anv_private.h`, `vk_common_entrypoints.h`, core `anv_CreateImage`/`anv_DestroyImage`/`vk_common_CmdPipelineBarrier`.
- **Integration role**: Intercepts image creation/destruction and pipeline barriers to maintain minimal image “defined” state across calls.
- **Risks**:
  - Very narrow pattern match (`imageMemoryBarrierCount == 1`, exact old/new layouts); misses variant command patterns.
  - Shared device set mutations appear unlocked; potential thread-safety concern with multithreaded command recording.
  - Behavior diverges from strict Vulkan semantics by forcing preservation path.
- **Study notes**: Verify enablement conditions (likely pre-Gen12 only), and confirm set lifetime/locking assumptions in ANV threading model.

### `sources/graphics/mesa/src/intel/vulkan/layers/anv_furmark.c`
- **Purpose**: Furmark-specific barrier workaround for invalid transition to present layout.
- **Important symbols/config**:
  - `anv_furmark_CmdPipelineBarrier2(...)`
  - Rewrites `oldLayout: UNDEFINED -> PRESENT_SRC_KHR` when `newLayout == PRESENT_SRC_KHR`.
  - Gen dispatch by `devinfo->verx10`: `gfx9_CmdPipelineBarrier2`, `gfx11_CmdPipelineBarrier2`.
- **Dependencies**: `anv_private.h`, `vk_common_entrypoints.h`, generation-specific barrier2 entrypoints.
- **Integration role**: Layered command hook that patches barrier payload before handing off to hardware-gen implementation.
- **Risks**:
  - Casts away `const` and mutates `pDependencyInfo` contents in place; unsafe if caller memory is immutable/shared.
  - `switch` only handles `90` and `110`; default `UNREACHABLE` means fragile if enabled on unexpected gens.
- **Study notes**: Check how this layer is gated to specific devices/apps and whether safer copy-on-write barrier handling exists elsewhere.

### `sources/graphics/mesa/src/intel/vulkan/layers/anv_hitman3.c`
- **Purpose**: Hitman 3 workaround rejecting problematic storage texel buffer view format.
- **Important symbols/config**:
  - `anv_hitman3_CreateBufferView(...)`
  - Condition: `VK_FORMAT_R32G32B32_SFLOAT` + `VK_BUFFER_USAGE_STORAGE_TEXEL_BUFFER_BIT`
  - Fails via `vk_errorf(..., VK_ERROR_UNKNOWN, "invalid image format requested for storage")`
- **Dependencies**: `anv_private.h`, `ANV_FROM_HANDLE` for buffer/device, `anv_CreateBufferView`.
- **Integration role**: Pre-validation layer that blocks a known bad app request before core driver creation.
- **Risks**:
  - Returns `VK_ERROR_UNKNOWN` (non-specific), which may affect app fallback logic or diagnostics.
  - Rule is hardcoded to one format/usage combo; may under/over-match future behavior changes.
- **Study notes**: Verify hardware scope and whether Vulkan-valid usage differs from ANV hardware constraints for this format path.

### `sources/graphics/mesa/src/intel/vulkan/layers/anv_rmv_layer.c`
- **Purpose**: RMV tracing hooks for present/memory-map/debug-name events, emitting RMV tokens when memory tracing is enabled.
- **Important symbols/config**:
  - Wrappers: `anv_rmv_QueuePresentKHR`, `anv_rmv_FlushMappedMemoryRanges`, `anv_rmv_InvalidateMappedMemoryRanges`, `anv_rmv_SetDebugUtilsObjectNameEXT`.
  - Trace gate: `device->vk.memory_trace_data.is_enabled`.
  - Token APIs: `vk_rmv_log_misc_token`, `vk_rmv_emit_token`, `vk_rmv_get_resource_id_locked`.
  - Object-name filter: only selected `VkObjectType` values produce userdata tokens.
- **Dependencies**: `rmv/vk_rmv_common.h`, `rmv/vk_rmv_tokens.h`, `anv_private.h`, `vk_common_entrypoints.h`, mutex/token infra in `vk.memory_trace_data`.
- **Integration role**: Side-band instrumentation layer around standard Vulkan calls; preserves core behavior then appends trace events.
- **Risks**:
  - `anv_rmv_QueuePresentKHR` converts successful/suboptimal results to `VK_SUCCESS`, potentially hiding `VK_SUBOPTIMAL_KHR`.
  - Assumes `vk_object_base_from_u64_handle(...)` yields valid object/name; robustness depends on upstream object lifetime validity.
  - Allocating duplicated names in tracing path can add overhead/pressure under heavy debug naming.
- **Study notes**: Confirm whether masking `VK_SUBOPTIMAL_KHR` is intentional for trace mode; inspect downstream RMV consumer expectations for token ordering and lock scope.

