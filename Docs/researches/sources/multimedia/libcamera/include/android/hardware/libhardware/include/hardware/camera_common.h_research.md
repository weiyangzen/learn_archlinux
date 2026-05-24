# Research: sources/multimedia/libcamera/include/android/hardware/libhardware/include/hardware/camera_common.h

Source group: `group-025353-da00aa9d8bf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/include/android/hardware/libhardware/include/hardware/camera3.h`

- **Purpose:** Defines the Android Camera HAL3 device contract (up to `CAMERA_DEVICE_API_VERSION_3_5`), including stream negotiation, request/result lifecycle, callbacks, error semantics, and strict sequencing/performance requirements.
- **Important symbols/configuration:**  
  - Versioning and behavior gates around `CAMERA_DEVICE_API_VERSION_3_0` … `3_5`.  
  - Core types: `camera3_stream_t`, `camera3_stream_configuration_t`, `camera3_capture_request_t`, `camera3_capture_result_t`, `camera3_stream_buffer_t`.  
  - Callback/ops interfaces: `camera3_callback_ops_t` (`process_capture_result`, `notify`) and `camera3_device_ops_t` (`initialize`, `configure_streams`, `process_capture_request`, `flush`, etc.).  
  - Message/error enums: `CAMERA3_MSG_SHUTTER`, `CAMERA3_MSG_ERROR_*`.  
  - Reprocessing and high-speed mode controls via stream types and `operation_mode`.
- **Dependencies:** `system/camera_metadata.h` for metadata ABI and `camera_common.h` for module/device version constants and module-level contracts.
- **Integration role:** Main ABI boundary between Android framework camera service and vendor HAL implementation; libcamera’s Android integration must map pipeline state, stream configuration, fences, and metadata to this exact API behavior.
- **Risks:**  
  - Version-gated fields (`data_space`, `rotation`, physical-camera fields, session parameters) are easy to misuse on older API levels.  
  - Fence ownership/ordering rules are strict; violations can cause deadlocks, leaks, or buffer corruption.  
  - `flush()` and partial-result/error paths are complex and common bug sources.  
  - Performance deadlines (ms/frame-interval limits) are explicit and nontrivial to meet.
- **Study notes:** Start with S2/S6/S10 (sequence, errors, reprocessing), then map each `camera3_device_ops_t` method to required pre/postconditions and per-version behavior differences.

---

## `sources/multimedia/libcamera/include/android/hardware/libhardware/include/hardware/camera_common.h`

- **Purpose:** Defines camera module-level HAL API (discovery, static info, callbacks, torch/external camera behavior) and camera module/device version constants used by camera HAL implementations.
- **Important symbols/configuration:**  
  - Module IDs and version macros: `CAMERA_HARDWARE_MODULE_ID`, `CAMERA_MODULE_API_VERSION_*`, `CAMERA_DEVICE_API_VERSION_*`.  
  - `camera_info_t` static characteristics plus arbitration fields (`resource_cost`, `conflicting_devices`).  
  - Status enums: `camera_device_status_t`, `torch_mode_status_t`.  
  - Callback table `camera_module_callbacks_t`.  
  - Module vtable `camera_module_t` (`get_number_of_cameras`, `get_camera_info`, `set_callbacks`, `open_legacy`, `set_torch_mode`, `init`).
- **Dependencies:** Base HAL ABI from `hardware/hardware.h`; vendor tag APIs via `system/camera_vendor_tags.h`; graphics/camera system headers.
- **Integration role:** Governs camera module registration and dynamic camera/torch state reporting before per-device HAL3 operations begin.
- **Risks:**  
  - Subtle versioned validity rules (especially 2.4 external camera semantics) can break framework expectations.  
  - Incorrect `resource_cost`/`conflicting_devices` can cause unstable multi-camera arbitration.  
  - Torch callbacks must reflect resource conflicts precisely.
- **Study notes:** Treat `camera_module_t` as the control plane and `camera3.h` as the data plane; verify version-dependent field validity when implementing `get_camera_info`.

---

## `sources/multimedia/libcamera/include/android/hardware/libhardware/include/hardware/fb.h`

- **Purpose:** Legacy framebuffer HAL device interface for posting buffers to display and controlling swap/update behavior.
- **Important symbols/configuration:**  
  - Device ID `GRALLOC_HARDWARE_FB0`.  
  - `framebuffer_device_t` fields describing panel geometry/format/timing and hooks: `setSwapInterval`, `setUpdateRect` (optional), `post`, `compositionComplete`, `dump`, `enableScreen`.  
  - Inline helpers `framebuffer_open`/`framebuffer_close`.
- **Dependencies:** Uses core HAL types from `hardware/hardware.h` and `buffer_handle_t` from `cutils/native_handle.h`.
- **Integration role:** Historically linked gralloc buffers to display output path (SurfaceFlinger-era legacy path), with explicit posting semantics.
- **Risks:**  
  - It is an old interface; modern stacks may use HWC paths, so assumptions about availability can be wrong.  
  - `post()` synchronization semantics (re-post blocking, buffer lock behavior) are strict and easy to mis-handle.
- **Study notes:** Useful mainly for understanding legacy Android display plumbing and old gralloc/framebuffer coupling.

---

## `sources/multimedia/libcamera/include/android/hardware/libhardware/include/hardware/gralloc.h`

- **Purpose:** Defines legacy gralloc module/device APIs for graphics buffer allocation, registration, CPU/YUV locking, and usage flags.
- **Important symbols/configuration:**  
  - Module/device IDs and version macros (`GRALLOC_MODULE_API_VERSION_0_1..0_3`, `GRALLOC_HARDWARE_MODULE_ID`, `GRALLOC_HARDWARE_GPU0`).  
  - Usage bitmask constants (`GRALLOC_USAGE_SW_*`, `HW_*`, camera/video/protected/private flags).  
  - `gralloc_module_t` hooks: `registerBuffer`, `lock`, `unlock`, `lock_ycbcr`, async fence variants.  
  - `alloc_device_t` hooks: `alloc`, `free`, optional `dump`.  
  - Helper `map_usage_to_memtrack()` for usage-to-tag classification.
- **Dependencies:** Base HAL ABI (`hardware.h`), pixel formats/layout (`system/graphics.h`), and framebuffer header (`fb.h`).
- **Integration role:** Memory/buffer substrate used by camera/display/media HAL paths; camera3 stream `usage` negotiation ultimately feeds gralloc allocation behavior.
- **Risks:**  
  - Usage-flag combinations are compatibility-critical; bad flags cause format mismatch or allocation failures.  
  - Locking/threading/fence semantics are nuanced; misuse can cause races or stalls.  
  - API is legacy relative to newer mapper/allocator stacks.
- **Study notes:** Trace from camera stream `usage`/format to gralloc `alloc` and lock/unlock flow; pay attention to `HAL_PIXEL_FORMAT_YCbCr_420_888` special lock requirements.

---

## `sources/multimedia/libcamera/include/android/hardware/libhardware/include/hardware/hardware.h`

- **Purpose:** Foundational libhardware ABI definitions shared by HAL modules/devices (module/device structs, version encoding, module discovery APIs).
- **Important symbols/configuration:**  
  - Tag/version macros (`HARDWARE_MODULE_TAG`, `HARDWARE_DEVICE_TAG`, `HARDWARE_MODULE_API_VERSION`, `HARDWARE_DEVICE_API_VERSION`, v2 variants).  
  - Base structs: `hw_module_t`, `hw_module_methods_t`, `hw_device_t`.  
  - Cast helper `TO_HW_DEVICE_T_OPEN`.  
  - Module symbol macros `HAL_MODULE_INFO_SYM*`.  
  - Loader APIs: `hw_get_module`, `hw_get_module_by_class`.
- **Dependencies:** Low-level shared types (`native_handle`, `graphics`), C ABI guards.
- **Integration role:** Common contract that camera/gralloc/framebuffer headers build on; all module-specific HALs embed these base structs first for polymorphic casting.
- **Risks:**  
  - Struct layout/order is ABI-critical; incorrect embedding breaks runtime casting/loading.  
  - Misinterpreting `module_api_version` vs `hal_api_version` can cause wrong compatibility checks.
- **Study notes:** Read this first when analyzing any HAL header in this tree; it explains the common open/close/versioning model every specialized header inherits.

