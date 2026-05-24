# Research: sources/graphics/mesa/include/android_stub/vndk/hardware_buffer.h

Source group: `group-020657-d2fbc8a042de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/include/android_stub/vndk/hardware_buffer.h`

- **Purpose**
  - VNDK-facing extension header for `AHardwareBuffer` APIs, layered on top of `<android/hardware_buffer.h>`.
  - Adds vendor/system-level entry points and constants not limited to baseline NDK surface.

- **Important symbols/config**
  - `AHardwareBuffer_getNativeHandle(const AHardwareBuffer*)`: exposes underlying `native_handle_t`.
  - `AHardwareBuffer_createFromHandle(...)` + `CreateFromHandleMethod`:
    - `REGISTER` (2): import/register original handle, buffer takes ownership.
    - `CLONE` (3): clone+register, buffer owns clone only.
  - Extra format constants (`AHARDWAREBUFFER_FORMAT_*`) and camera usage flags (`AHARDWAREBUFFER_USAGE_CAMERA_*`) marked to stay in sync with platform HAL headers.
  - `AHardwareBufferLongOptions` + `AHardwareBuffer_allocateWithOptions(...)` for extendable key/value allocation options.
  - `AHardwareBufferStatus` maps to negative errno (`-ENOMEM`, `-EINVAL`, `-ENOSYS`) plus unknown sentinel.
  - Dataspace APIs: `AHardwareBuffer_getDataSpace`, `AHardwareBuffer_setDataSpace`, gated by `__INTRODUCED_IN(__ANDROID_API_V__)`.

- **Dependencies**
  - `<android/hardware_buffer.h>` (base types/APIs), `<cutils/native_handle.h>` (native handle type), `<errno.h>` (status mapping), NDK-style nullability and API-level macros.

- **Integration role**
  - Compatibility surface for graphics stacks (Mesa/vendor components) that need direct handle import/export and advanced allocation behavior when targeting Android VNDK.

- **Risks**
  - **Sync drift risk**: hardcoded enum values must match `system/graphics-base.h` and `hardware/gralloc.h`.
  - **Ownership pitfalls**: incorrect `REGISTER`/`CLONE` use can cause double-free/leak/invalid handle lifecycle.
  - **API level fragility**: `__ANDROID_API_V__` symbols may be unavailable on older platform targets.

- **Study notes**
  - Verify corresponding implementation points in Android native window/graphics libs for exact failure behavior.
  - Track where callers choose `method` and who owns/duplicates `native_handle_t` in each path.

---

### `sources/graphics/mesa/include/android_stub/vndk/window.h`

- **Purpose**
  - VNDK-facing `ANativeWindow` extension header over `<android/native_window.h>`.
  - Exposes lower-level producer-side controls used by EGL/GL and system graphics integrations.

- **Important symbols/config**
  - Buffer interop: `ANativeWindowBuffer_getHardwareBuffer`.
  - OEM slots: `ANativeWindow_OemStorageSet/Get` (4 indexed slots: 0..3).
  - Query interface:
    - `ANativeWindow_query`, `ANativeWindow_queryf`.
    - `ANativeWindowQuery` constants: undequeued minimum, default size, transform hint, buffer age, swap interval bounds, DPI.
  - Buffer lifecycle hooks:
    - `ANativeWindow_dequeueBuffer`, `queueBuffer`, `cancelBuffer`.
    - Explicit sync fence FD contract (`-1` = ready now; otherwise caller/impl close rules differ by API).
  - Runtime configuration:
    - `setUsage`, `setBufferCount`, `setBuffersDimensions`, `setBuffersFormat`, `setBuffersTimestamp`,
      `setSharedBufferMode`, `setAutoRefresh`, `setAutoPrerotation`.

- **Dependencies**
  - `<nativebase/nativebase.h>`, `<android/native_window.h>`, plus transitive `AHardwareBuffer`/native window types.

- **Integration role**
  - Central producer API boundary between rendering clients (e.g., Mesa/EGL) and Android buffer queue consumers/compositor.

- **Risks**
  - **Fence FD handling errors** can leak or double-close descriptors, or break synchronization.
  - **Threading hazard** explicitly noted between `dequeue` and `cancel` if not externally synchronized.
  - **Behavioral shifts on reconfig** (`setUsage`, dimensions/format/count) can trigger reallocations and crop reset.
  - **Transform hint misuse**: it is advisory; assuming it is exact can cause wrong pre-rotation logic.

- **Study notes**
  - Follow call chains where Mesa sets usage/format/dimensions to understand allocation strategy changes.
  - Confirm consumer-driven sizing + `setAutoPrerotation` interactions in rotation-heavy display paths.

