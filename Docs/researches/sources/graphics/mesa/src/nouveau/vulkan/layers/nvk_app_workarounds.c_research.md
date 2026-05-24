# Research: sources/graphics/mesa/src/nouveau/vulkan/layers/nvk_app_workarounds.c

Source group: `group-021709-5e7cb2151fdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/vulkan/layers/nvk_app_workarounds.c`

### Purpose
Implements a Vulkan layer-side application workaround (WA) for a known game bug in **Metro Exodus** so the bug is handled outside NVK core logic.

### Important symbols / configuration
- `metro_exodus_GetSemaphoreCounterValue(...)`
  - Layer override for `vkGetSemaphoreCounterValue`.
  - Special-cases `_semaphore == VK_NULL_HANDLE`:
    - Logs to `stderr`.
    - Returns `VK_SUCCESS` instead of faulting/failing.
  - Otherwise forwards call through layer dispatch:
    - `device->layer_dispatch.app.GetSemaphoreCounterValue(...)`.
- `VK_FROM_HANDLE(nvk_device, device, _device)`
  - Converts Vulkan handle to internal NVK device struct for dispatch access.
- Inline reference comment to Mesa issue `#5119` documents rationale.

### Dependencies
- Vulkan / Mesa headers:
  - `vk_framebuffer.h`
  - `nvk_cmd_buffer.h`
  - `nvk_device.h`
  - `nvk_entrypoints.h`
  - `nvk_image_view.h`
  - `layers/nvk_app_workarounds.h`
- Relies on NVK layer dispatch table shape (`device->layer_dispatch.app.*`).

### Integration role
Acts as a per-application shim in the NVK Vulkan layer stack:
- Intercepts one Vulkan entrypoint for a specific title.
- Keeps workaround policy isolated from core driver behavior.
- Preserves normal behavior by forwarding non-buggy calls to underlying implementation.

### Risks
- Returning `VK_SUCCESS` on invalid input may hide app bugs beyond intended title scope if hook is applied too broadly.
- `stderr` logging can be noisy in repeated call paths.
- Safety depends on correct dispatch setup; misconfigured dispatch could recurse or call wrong target.

### Study notes
- This is a minimal, targeted WA pattern: guard condition + log + success return + dispatch fallback.
- Useful template for adding future game-specific entrypoint workarounds in layer code.
- Check where this function is wired into entrypoint/layer registration to confirm scope (game-specific vs global interception).

---

## `sources/graphics/mesa/src/nouveau/vulkan/layers/nvk_app_workarounds.h`

### Purpose
Declares public prototype(s) for NVK application workaround entrypoints used by the layer implementation.

### Important symbols / configuration
- Include guard: `NVK_APP_WORKAROUNDS_H`
- Declared function:
  - `metro_exodus_GetSemaphoreCounterValue(VkDevice, VkSemaphore, uint64_t *)`
- Uses Vulkan ABI macros:
  - `VKAPI_ATTR`, `VKAPI_CALL`

### Dependencies
- `<vulkan/vulkan.h>` for Vulkan types/macros and ABI compatibility.

### Integration role
Provides shared declaration so layer code and any registration/dispatch wiring can reference the workaround entrypoint consistently.

### Risks
- Prototype drift risk if implementation signature changes.
- No per-title gating metadata here; scoping must be enforced elsewhere in layer hookup.

### Study notes
- Header intentionally minimal: one WA symbol, no extra policy.
- Confirms workaround approach is function-level interception rather than broad feature flags.

