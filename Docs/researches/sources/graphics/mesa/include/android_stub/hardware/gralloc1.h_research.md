# Research: sources/graphics/mesa/include/android_stub/hardware/gralloc1.h

Source group: `group-020652-ead7726e95ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/include/android_stub/hardware/fb.h`
- **Purpose**: Declares legacy Android framebuffer HAL interface (`framebuffer_device_t`) and helpers to open/close `fb0`.
- **Important symbols/config**:
  - `GRALLOC_HARDWARE_FB0` device id.
  - `framebuffer_device_t` fields for display geometry/format (`width`, `height`, `stride`, `format`, `xdpi/ydpi/fps`) and swap limits.
  - Function pointers: `setSwapInterval`, optional `setUpdateRect`, `post`, `compositionComplete`, optional `dump`, `enableScreen`.
  - Inline wrappers: `framebuffer_open`, `framebuffer_close`.
- **Dependencies**: `hardware/hardware.h` (`hw_module_t`, `hw_device_t`, open/close contract), `cutils/native_handle.h` (`buffer_handle_t`), libc headers.
- **Integration role**: Defines how gralloc-allocated FB buffers are posted to display; ties SurfaceFlinger-style composition flow to vendor framebuffer HAL.
- **Risks**:
  - ABI-sensitive struct layout (`common` must stay first).
  - Optional hooks require null-checks.
  - Sync/blocking behavior around `post`/locking can cause stalls if implementation is wrong.
  - Legacy HAL path; may diverge from modern composer paths.
- **Study notes**: Track ownership and fence/swap semantics between `post`, gralloc lock/unlock, and compositor timing.

### `sources/graphics/mesa/include/android_stub/hardware/gralloc.h`
- **Purpose**: Declares Android Gralloc HAL v0.x module/device interfaces for graphics buffer allocation, registration, CPU mapping, and sync-aware lock/unlock.
- **Important symbols/config**:
  - Module/device versions: `GRALLOC_MODULE_API_VERSION_0_1..0_3`, `GRALLOC_DEVICE_API_VERSION_0_1`.
  - IDs: `GRALLOC_HARDWARE_MODULE_ID`, `GRALLOC_HARDWARE_GPU0`.
  - Large usage flag bitmask set (`GRALLOC_USAGE_*`) and masks (`*_MASK`, `GRALLOC_USAGE_ALLOC_MASK`).
  - Core structs: `gralloc_module_t` (`registerBuffer`, `lock[_ycbcr]`, `lockAsync`, `unlockAsync`, `getTransportSize`, `validateBufferSize`) and `alloc_device_t` (`alloc`, `free`, optional `dump`).
  - Utility: `map_usage_to_memtrack()`.
- **Dependencies**: `system/graphics.h` (pixel/YUV layouts), `hardware/hardware.h`, `hardware/fb.h`, `cutils/native_handle.h`.
- **Integration role**: Central contract between allocators, producers/consumers, SurfaceFlinger/HWC/camera/video pipelines, and CPU access paths.
- **Risks**:
  - Flag misuse leads to invalid allocations or `-EINVAL`.
  - Cross-process handles require correct `registerBuffer`/`unregisterBuffer` lifecycle.
  - Fence ownership rules in async APIs are easy to leak/mis-handle.
  - Backward compatibility across 0.1/0.2/0.3 features must be gated by module version.
- **Study notes**: Build a matrix of usage flags vs expected lock path (`lock`, `lock_ycbcr`, async variants) and ownership responsibilities.

### `sources/graphics/mesa/include/android_stub/hardware/gralloc1.h`
- **Purpose**: Declares Gralloc1 (module API 1.0) function-descriptor-based HAL with explicit capabilities, descriptor lifecycle, allocation, query, lock/flex-lock, and release semantics.
- **Important symbols/config**:
  - `GRALLOC_MODULE_API_VERSION_1_0`, `GRALLOC_HARDWARE_MODULE_ID`.
  - Enums: `gralloc1_capability_t`, `gralloc1_function_descriptor_t`, `gralloc1_error_t`, producer/consumer 64-bit usage flags.
  - `gralloc1_device_t` with `getCapabilities` and `getFunction` dispatch.
  - Extensive PFN typedefs (`GRALLOC1_PFN_*`) for descriptor ops, allocation/import/retain/release, metadata queries, lock/unlock/fence flow.
  - `gralloc1_buffer_descriptor_info_t`, `gralloc1_rect_t`.
- **Dependencies**: `hardware/hardware.h`, `cutils/native_handle.h`, plus implied `system/graphics.h` types via referenced comments/types.
- **Integration role**: Transitional/modernized HAL layer separating function discovery from struct ABI growth; supports richer buffer metadata and transport validation.
- **Risks**:
  - Dynamic function lookup means missing/NULL PFNs must be handled robustly.
  - Capability-dependent behavior (`TEST_ALLOCATE`, layered buffers, release-implies-delete) can break callers if assumptions are hardcoded.
  - Complex reference/import semantics can cause leaks or premature frees.
  - Many APIs allow `UNSUPPORTED`; caller fallback paths are required.
- **Study notes**: Map mandatory vs optional function descriptors and capability gates; verify fence FD ownership at each lock/unlock boundary.

### `sources/graphics/mesa/include/android_stub/hardware/hardware.h`
- **Purpose**: Base Android HAL ABI definitions shared by all hardware modules/devices.
- **Important symbols/config**:
  - Tag/version macros: `HARDWARE_MODULE_TAG`, `HARDWARE_DEVICE_TAG`, `HARDWARE_*_API_VERSION*`.
  - Core structs: `hw_module_t`, `hw_module_methods_t` (`open`), `hw_device_t` (`close`), plus reserved padding for ABI stability.
  - Cast helper `TO_HW_DEVICE_T_OPEN`.
  - Loader symbols/APIs: `HAL_MODULE_INFO_SYM`, `hw_get_module`, `hw_get_module_by_class`.
- **Dependencies**: `cutils/native_handle.h`, `system/graphics.h`, standard integer/cdefs headers.
- **Integration role**: Foundation ABI that gralloc/fb/hwvulkan structs embed as first member; enables module discovery and uniform open/close behavior.
- **Risks**:
  - Any layout/order changes are ABI-breaking.
  - Version fields are often misinterpreted (`module_api_version` vs `hal_api_version`); compatibility checks can be wrong.
  - 32/64-bit reserved sizing must remain consistent.
- **Study notes**: Treat this header as ABI contract; verify every derived HAL struct keeps `common` first and uses correct API version macros.

### `sources/graphics/mesa/include/android_stub/hardware/hwvulkan.h`
- **Purpose**: Declares Android Vulkan HAL module/device interface (`vulkan` HAL), including dispatch handle convention expected by Android loader.
- **Important symbols/config**:
  - IDs/versions: `HWVULKAN_HARDWARE_MODULE_ID`, `HWVULKAN_MODULE_API_VERSION_0_1`, `HWVULKAN_DEVICE_API_VERSION_0_1`, `HWVULKAN_DEVICE_0`.
  - `hwvulkan_dispatch_t` union and `HWVULKAN_DISPATCH_MAGIC` contract for dispatchable handles.
  - `hwvulkan_device_t` methods: `EnumerateInstanceExtensionProperties`, `CreateInstance`, `GetInstanceProcAddr`.
- **Dependencies**: `hardware/hardware.h`, `vulkan/vulkan.h`.
- **Integration role**: Bridges Android HAL loader to Vulkan ICD-like entry points used per process when Vulkan is first initialized.
- **Risks**:
  - Dispatch magic/layout mismatch with loader expectations causes hard runtime failures.
  - Early heavy resource allocation in device open path can hurt startup; comments explicitly discourage it.
  - Only single device id (`vk0`) assumed.
- **Study notes**: Validate handle initialization path and loader overwrite of `vtbl`; compare with platform loader expectations when debugging bring-up.

