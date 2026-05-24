## Chunk Notes: `sources/graphics/vulkan-loader/loader/generated/vk_loader_extensions.c` (chunk 2/4)

### Purpose
This chunk is generated Vulkan loader glue for extension commands. It does two main jobs:

1. **Name-to-function resolution** (top of chunk): maps extension command names to function pointers in a dispatch table, with platform guards.
2. **Trampolines/terminators**: forwards API calls from app/layer-visible handles to the correct layer dispatch or ICD dispatch.

### Important symbols and patterns
- **Dispatch lookup**
  - `loader_get_dispatch(...)` for device/queue/command-buffer level calls.
  - `loader_get_instance_layer_dispatch(...)` for instance/physical-device path.
- **Physical device unwrapping**
  - `loader_unwrap_physical_device(...)` before instance-level dispatch calls.
- **Terminator path (ICD call-down)**
  - `struct loader_physical_device_term`, `struct loader_icd_term`
  - calls `icd_term->dispatch.<Func>` after capability checks.
- **Validation/error behavior**
  - On invalid handles or missing required function ptrs: `loader_log(...)` + `abort()`.
  - Many messages include Vulkan VUID text.
- **Special object remapping logic**
  - In `DebugMarker*` and `DebugUtils*` functions:
    - rewrites object handles for physical device / instance / sometimes surface.
    - uses `wsi_unwrap_icd_surface(...)` for `VK_*_SURFACE_KHR` objects.
    - some optional debug funcs return `VK_SUCCESS` if driver lacks support.

### Configuration / platform gates
- Compile-time guards throughout:
  - `VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_ANDROID_KHR`, `VK_USE_PLATFORM_DIRECTFB_EXT`, `VK_USE_PLATFORM_SCREEN_QNX`, `VK_USE_PLATFORM_OHOS`, `VK_USE_PLATFORM_UBM_SEC`.
  - `VK_ENABLE_BETA_EXTENSIONS` for AMDX shader enqueue path.
- Extension families covered in this chunk include KHR/EXT/NV/AMD/INTEL/ARM domains (video, sync, memory import/export, debug, ray tracing, performance, descriptor heap, presentation timing, etc.).

### Dependencies
- Internal loader types/utilities:
  - dispatch table structs, loader device/instance/ICD structs, logging, handle unwrap helpers.
- Vulkan extension struct/type definitions for every forwarded command.
- WSI surface unwrap helper for cross-loader/ICD surface translation.

### Integration role
This file is the generated ABI bridge between Vulkan entry points and per-layer/per-ICD function tables. It enforces handle translation rules and guarantees each extension symbol routes to the correct backend implementation.

### Risks / maintenance concerns
- **Hard-fail strategy** (`abort`) can terminate host apps on misuse or driver mismatch.
- **Large generated surface area**: easy to miss generator regressions; manual edits are brittle.
- **Inconsistent optional-function handling**: some paths abort on missing pointers, debug paths sometimes return success.
- **Handle remap correctness is critical** in debug/surface cases; mistakes can silently misroute object identity.

### Study notes
- Treat as **generated code**: investigate generator templates/scripts for real changes.
- For debugging call flow: follow `vkXxx` trampoline -> dispatch lookup -> terminator (if applicable) -> `icd_term->dispatch`.
- Chunk ends mid-function (`CmdSetCullModeEXT`), so this is a partial view; remaining extension blocks continue in later chunks.
