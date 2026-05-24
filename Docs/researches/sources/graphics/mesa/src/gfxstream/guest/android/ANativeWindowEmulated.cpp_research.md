# Research: sources/graphics/mesa/src/gfxstream/guest/android/ANativeWindowEmulated.cpp

Source group: `group-021397-76d1e8a5beb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gfxstream/guest/android/ANativeWindowAndroid.cpp`
- **Purpose**: Android-specific `ANativeWindowHelper` implementation bridging EGL-native handles (`EGLNativeWindowType`, `EGLClientBuffer`) to platform `ANativeWindow` / `ANativeWindowBuffer` operations.
- **Important symbols/config**:
  - `ANativeWindowHelperAndroid::*` methods for validation, refcount, geometry, format/host-handle lookup, queue/dequeue/cancel.
  - `DETECT_OS_ANDROID` gates all real behavior; non-Android path returns failures/sentinels.
  - Validation checks `common.magic`, `common.version`, and non-null `handle`.
- **Dependencies**:
  - Android headers: `<android/native_window.h>`, `<system/window.h>`.
  - `Gralloc` interface for `getFormat()` / `getHostHandle()`.
- **Integration role**: Concrete platform backend selected via `createPlatformANativeWindowHelper()`, used by guest rendering path to interact with Android window/buffer lifecycle and swap chain.
- **Risks**:
  - Heavy `reinterpret_cast` use; wrong handle type can crash/UB.
  - `cancelBuffer` hardcodes fence `-1`; synchronization assumptions may be fragile.
  - Non-Android stubs silently return `-1`/`false`, so caller error handling must be robust.
- **Study notes**: Compare with emulated helper to understand platform abstraction boundaries and expected `ANativeWindowHelper` contract semantics.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/ANativeWindowAndroid.h`
- **Purpose**: Declares Android concrete subclass `ANativeWindowHelperAndroid`.
- **Important symbols/config**:
  - Full override surface: validity checks, acquire/release for window and buffer, usage/size/format, queue lifecycle, `getHostHandle`.
  - Constructor is trivial (`= default`), no local state.
- **Dependencies**:
  - EGL types (`egl.h`, `eglext.h`).
  - Base interface `gfxstream/guest/ANativeWindow.h`.
- **Integration role**: Defines Android backend API shape consumed by factory and higher-level guest code.
- **Risks**:
  - In header, methods are non-`override`; mismatch with base virtual signatures would be easier to miss at compile time.
- **Study notes**: Cross-check with base class declaration to confirm exact virtual signature compatibility.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/ANativeWindowEmulated.cpp`
- **Purpose**: Non-Android/emulator-side `ANativeWindow` emulation with queue semantics and testing window creation.
- **Important symbols/config**:
  - `EmulatedANativeWindow`: owns buffer pool (`mBuffers`) and queue (`mBufferQueue`), manual refcount.
  - `EmulatedANativeWindowHelper`: backend implementing `ANativeWindowHelper` on top of emulated objects.
  - `createNativeWindowForTesting()` allocates triple-buffered RGBA8 AHBs via `Gralloc`.
- **Dependencies**:
  - `GrallocEmulated`/`EmulatedAHardwareBuffer`.
  - `mesa_loge` for unimplemented/error logging.
- **Integration role**: Host/non-Android fallback backend used by Meson non-Android build path; supports testability without system `ANativeWindow`.
- **Risks**:
  - `isValid()` always returns `true`; no registry/type guard.
  - `dequeueBuffer()` assumes queue non-empty (no check).
  - Manual refcounting, no atomic/thread safety.
  - `setSwapInterval` unimplemented.
- **Study notes**: Inspect callers for queue underflow protection and single-thread assumptions.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/ANativeWindowEmulated.h`
- **Purpose**: Declares emulated window object and helper backend.
- **Important symbols/config**:
  - `EmulatedANativeWindow` state: width/height/format, owned AHB vector, `std::deque<QueuedAHB>`.
  - `EmulatedANativeWindowHelper` overrides full `ANativeWindowHelper` interface plus `createNativeWindowForTesting`.
- **Dependencies**:
  - `GrallocEmulated.h`, base `ANativeWindow.h`.
  - STL containers (`vector`, `deque`, etc.).
- **Integration role**: Interface counterpart for non-Android implementation used by factory in emulated builds.
- **Risks**:
  - Header includes several containers not all obviously used in declarations (`optional`, `queue`, `unordered_map`) -> potential include bloat.
- **Study notes**: Useful reference for expected minimum behavior of platform helper during tests.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/GfxStreamGralloc.cpp`
- **Purpose**: Android-side gralloc backend factory selection.
- **Important symbols/config**:
  - `createPlatformGralloc(int32_t descriptor)`.
  - Runtime property gate: `ro.hardware.gralloc == "minigbm"` selects `MinigbmGralloc`; otherwise `GoldfishGralloc`.
  - Entire translation unit active only under `DETECT_OS_ANDROID`.
- **Dependencies**:
  - `android::base::GetProperty`.
  - `GrallocGoldfish.h`, `GrallocMinigbm.h`.
- **Integration role**: Central runtime switch controlling which concrete gralloc implementation guest graphics uses on Android.
- **Risks**:
  - Binary fallback (only minigbm vs goldfish); unknown property values silently map to goldfish.
- **Study notes**: Track deployment environments to ensure property values align with expected backend capabilities.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/GrallocEmulated.cpp`
- **Purpose**: Emulated `Gralloc` + `AHardwareBuffer` implementation backed by virtgpu resources for non-Android builds/testing.
- **Important symbols/config**:
  - Format translation helpers: `GlFormatToDrmFormat`, `AhbToDrmFormat`.
  - Format metadata table: `GetDrmFormatInfoMap()` with per-plane alignment/subsampling/bpp plus virgl/android format mapping.
  - `EmulatedAHardwareBuffer`: refcount, mapping lifecycle (`lock`, `lockPlanes`, `unlock`), host transfer calls.
  - `EmulatedGralloc`: allocation, handle/format/size/id queries, host-handle mapping.
  - Special handling:
    - NV12: synthesize third plane view for V from interleaved UV.
    - YV12: swap U/V order to return Y,U,V contract.
- **Dependencies**:
  - `VirtGpu` device/resource APIs.
  - DRM fourcc (`drm_fourcc.h`), virgl constants, logging.
- **Integration role**: Non-Android gralloc backend selected by build; enables gfxstream guest path without platform gralloc while preserving multi-format behavior.
- **Risks**:
  - Manual lifetime/refcount and raw casts.
  - Lock/unlock sync cost (`transferFromHost`/`transferToHost` + `wait`) can be high.
  - `getAllocatedSize` unimplemented (returns 0), potential feature gaps.
  - `createColorBuffer` returns `-1` via unsigned `uint32_t` on failure (wraparound).
- **Study notes**: This is the key file for format/plane semantics; validate map entries when adding new AHB/DRM formats.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/GrallocEmulated.h`
- **Purpose**: Declarations for emulated AHB wrapper and `Gralloc` backend.
- **Important symbols/config**:
  - `EmulatedAHardwareBuffer` API: conversion adapters (`asAHardwareBuffer`, `asBufferHandle`, `asEglClientBuffer`), lock APIs, format/size getters.
  - `EmulatedGralloc` overrides full `Gralloc` interface and owns `VirtGpuDevice` + owned AHB list.
- **Dependencies**:
  - `VirtGpu.h`, `gfxstream/guest/GfxStreamGralloc.h`.
- **Integration role**: Defines non-Android backend object model used by `GrallocEmulated.cpp` and emulated native window path.
- **Risks**:
  - `using EGLClientBuffer = void*;` local alias can drift from EGL headers if assumptions change.
- **Study notes**: Pair with cpp to map ownership model (`mOwned` vs external acquire/release expectations).

---

### `sources/graphics/mesa/src/gfxstream/guest/android/GrallocGoldfish.cpp`
- **Purpose**: Goldfish gralloc backend implementation using Android AHardwareBuffer and goldfish handle metadata.
- **Important symbols/config**:
  - `getGrallocType() -> GRALLOC_TYPE_GOLDFISH`.
  - `allocate/lock/unlock` wrappers over `AHardwareBuffer_*`.
  - Handle introspection via `cb_handle_t` (`hostHandle`, `format`, `drmformat`, `allocatedSize`).
  - API-level gated `getId` (`AHardwareBuffer_getId` on API >=31).
  - `treatBlobAsImage() -> true`.
- **Dependencies**:
  - `<gralloc_cb_bp.h>`, `<vndk/hardware_buffer.h>`.
- **Integration role**: Default Android gralloc fallback (when minigbm property not set), likely emulator/goldfish pipeline.
- **Risks**:
  - `createColorBuffer()` stub returns `0` (non-functional path if called).
  - `lockPlanes()` unimplemented (`-1`), callers need fallback path.
  - Minimal null/validation around `cb_handle_t::from`.
- **Study notes**: Check where `createColorBuffer` is consumed; behavior divergence vs minigbm/emulated backends may matter.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/GrallocGoldfish.h`
- **Purpose**: Declares `GoldfishGralloc` concrete backend.
- **Important symbols/config**:
  - Full `Gralloc` virtual surface plus `treatBlobAsImage()` specialization.
- **Dependencies**:
  - `gfxstream/guest/GfxStreamGralloc.h`.
- **Integration role**: Compile-time type used by Android factory.
- **Risks**:
  - Interface promises methods that are partial/stubbed in implementation (`createColorBuffer`, `lockPlanes`).
- **Study notes**: Use as quick checklist against cpp for completeness of backend capabilities.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/GrallocMinigbm.cpp`
- **Purpose**: Minigbm gralloc backend with virtgpu import/create logic.
- **Important symbols/config**:
  - Constructor creates `VirtGpuDevice`.
  - `createColorBuffer()` creates virgl RGBA resource regardless of requested GL format (logs coercion).
  - `getHostHandle()`/`getAllocatedSize()` import dma-buf (`dup(fd)`) into virtgpu blob to query resource handle/size.
  - Format/size/ID/dataspace queries from `cros_gralloc_handle` / AHB.
  - API-level gated `getId` (>=31) and `getDataspace` (>=35).
- **Dependencies**:
  - Cros gralloc handle headers, vndk AHB, VirtGpu, logging.
- **Integration role**: Android backend used when `ro.hardware.gralloc=minigbm`; bridges minigbm dma-buf handles to host virtgpu resources.
- **Risks**:
  - `lockPlanes()` unimplemented.
  - `dup()` usage lacks explicit close in this file; relies on downstream ownership in import path.
  - Format coercion to RGBA in `createColorBuffer` may hide caller assumptions.
- **Study notes**: Investigate `importBlob` ownership/FD lifecycle to confirm no descriptor leak.

---

### `sources/graphics/mesa/src/gfxstream/guest/android/GrallocMinigbm.h`
- **Purpose**: Declares `MinigbmGralloc` backend.
- **Important symbols/config**:
  - Full `Gralloc` overrides plus `getDataspace`.
  - Holds `std::unique_ptr<VirtGpuDevice> mDevice`.
- **Dependencies**:
  - `VirtGpu.h`, `GfxStreamGralloc.h`.
- **Integration role**: Factory-selected runtime backend for minigbm systems.
- **Risks**:
  - Inline empty destructor; fine but unnecessary custom definition.
- **Study notes**: Compare with goldfish header to see backend-specific capability additions (`getDataspace` only here).

---

### `sources/graphics/mesa/src/gfxstream/guest/android/meson.build`
- **Purpose**: Build wiring for `gfxstream_guest_android` static library with OS-dependent source/backend selection.
- **Important symbols/config**:
  - `host_machine.system() == 'android'`:
    - Sources: `ANativeWindowAndroid.cpp`, `GfxStreamGralloc.cpp`, `GrallocGoldfish.cpp`, `GrallocMinigbm.cpp`.
    - Adds deps: `android-minigbm-headers`, `android-nativebase-headers`, `android-aemu-gralloc-headers`.
  - Non-Android:
    - Sources: `ANativeWindowEmulated.cpp`, `GrallocEmulated.cpp`.
  - Always links `libplatform_virtgpu`; declares dependency `idep_gfxstream_guest_android`; appends to `gfxstream_deps`.
- **Dependencies**:
  - `android-utils` baseline dep and `dep_android`.
- **Integration role**: Primary switch deciding platform-vs-emulated codepaths and transitive include/link exposure.
- **Risks**:
  - Build-time OS split means behavior diverges substantially; CI must cover both branches.
- **Study notes**: For debugging missing symbols, first confirm which branch Meson selected and corresponding source set.

