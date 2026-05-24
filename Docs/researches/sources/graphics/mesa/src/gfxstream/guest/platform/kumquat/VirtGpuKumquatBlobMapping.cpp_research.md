# Research: sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquatBlobMapping.cpp

Source group: `group-021406-f8b58a1fe4f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquat.h`
- **Purpose**: Declares Kumquat-backed implementations of the `VirtGpu` abstraction: resource object, resource mapping object, and device object.
- **Important symbols/configuration**:
  - `VirtGpuKumquatResource`: owns blob/resource handles and size; supports map/export/wait/transfer.
  - `VirtGpuKumquatResourceMapping`: RAII mapping wrapper for either direct map pointer or Vulkan external-memory mapping (`VulkanMapperData`).
  - `VirtGpuKumquatDevice`: initializes Kumquat connection/caps/context; creates/imports resources and submits exec buffers.
  - Raw `virtgpu_kumquat*` stored as non-owning pointers in resource/mapping classes.
- **Dependencies**: `VirtGpu.h` interfaces, `GfxStreamVulkanMapper.h`, and C FFI `virtgpu_kumquat_ffi.h`.
- **Integration role**: Contract boundary between gfxstream guest platform code and Kumquat FFI backend.
- **Risks**:
  - Lifetime coupling via non-owning `mVirtGpu`; assumes singleton/device outlives resources.
  - Correctness depends on destructor paths for unref/unmap.
- **Study notes**: Read with corresponding `.cpp` files to understand when Vulkan mapper path is chosen and how fence handles are propagated.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquatBlob.cpp`
- **Purpose**: Implements `VirtGpuKumquatResource` behavior (lifecycle, mapping, export, sync wait, host transfers).
- **Important symbols/configuration**:
  - Destructor sends `drm_kumquat_resource_unref` using `bo_handle`.
  - `createMapping()` branches:
    - Vulkan path when `info.vulkan_info.device_id.device_uuid[0]` is set: export OS handle, map through `GfxStreamVulkanMapper`.
    - Fallback path: `virtgpu_kumquat_resource_map` to CPU pointer.
  - `exportBlob()` fills `VirtGpuExternalHandle` (`osHandle`, `type`).
  - `wait()` uses `virtgpu_kumquat_wait`.
  - `transferToHost` / `transferFromHost` use box structs with `d=1`.
- **Dependencies**: Kumquat FFI map/export/info/wait/transfer calls, Vulkan mapper singleton, `mesa_loge`.
- **Integration role**: Core resource I/O bridge for command/data exchange between guest and host GPU emulation.
- **Risks**:
  - `virtgpu_kumquat_resource_info` return value is overwritten later; no immediate failure gate before reading `info`.
  - Vulkan path relies on handle export/map success; error logs but no retries/fallback once chosen.
  - Error handling is mostly log-and-return; caller must enforce cleanup flow.
- **Study notes**: Verify FFI guarantees for `resource_info` population and whether UUID-first-byte check is robust feature detection.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquatBlobMapping.cpp`
- **Purpose**: Implements RAII unmap for mapped Kumquat resources.
- **Important symbols/configuration**:
  - Two constructors map to two modes: raw mapped pointer vs Vulkan-mapper-backed pointer.
  - Destructor:
    - Vulkan mode: `GfxStreamVulkanMapper::unmap`.
    - Non-Vulkan mode: `virtgpu_kumquat_resource_unmap(mVirtGpu, mBlob->getBlobHandle())`.
  - `asRawPtr()` exposes mapped byte pointer.
- **Dependencies**: `VirtGpuKumquat.h`, `GfxStreamVulkanMapper`, Kumquat unmap FFI.
- **Integration role**: Ensures mapping cleanup is tied to C++ object lifetime.
- **Risks**:
  - Mode detection is heuristic (`mVulkanData.ptr && mVulkanData.memory != VK_NULL_HANDLE`); malformed state could choose wrong unmap path.
  - Unmap failures only logged.
- **Study notes**: Confirm Vulkan mapper always populates both `ptr` and `memory` consistently.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquatDevice.cpp`
- **Purpose**: Implements Kumquat device bootstrap, capability query, context init, resource creation/import, and execbuffer submission.
- **Important symbols/configuration**:
  - `align_up` helper present but unused in this file.
  - Constructor probes multiple params (`VIRTGPU_KUMQUAT_PARAM_*`) into `mCaps.params`.
  - Capset query handles Vulkan/GLES/Composer capsets; failures are non-fatal.
  - Forces default `blobAlignment=4096` if absent.
  - Context init sets:
    - `NUM_RINGS=2`.
    - optional `CAPSET_ID`.
    - optional `DEBUG_NAME` when supported.
  - `createResource()` uses `drm_kumquat_resource_create_3d`.
  - `createBlob()` uses blob create fields from `VirtGpuCreateBlob`.
  - `importBlob()` imports external handles.
  - `execBuffer()` sends one optional BO handle and returns fence FD when `kFenceOut` is set.
- **Dependencies**: Kumquat FFI init/getparam/get_caps/context_init/resource/exec APIs, `VirtGpu` types, `mesa_log`.
- **Integration role**: Main factory + submission path used by gfxstream guest to talk to Kumquat transport (`/tmp/kumquat-gpu-*`).
- **Risks**:
  - Partial-init model: constructor may return after init failure, leaving object with null backend but still destructible.
  - Socket path convention hardcoded (`/tmp/kumquat-gpu-{descriptor|0}`).
  - `execBuffer()` only supports single BO handle here.
- **Study notes**: Follow callsites of `kumquatCreateVirtGpuDevice` to see how failures are detected and whether null/invalid device state is guarded.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquatStub.cpp`
- **Purpose**: Fallback stub when Kumquat backend is disabled.
- **Important symbols/configuration**:
  - `kumquatCreateVirtGpuDevice(...)` logs error and returns `nullptr`.
  - `gfxstream::kumquatCreateSyncHelper()` returns `nullptr`.
- **Dependencies**: `Sync.h`, `VirtGpu.h`, logging util.
- **Integration role**: Build-time disabled path to satisfy symbols without functional backend.
- **Risks**:
  - Callers must null-check both device and sync helper.
- **Study notes**: Useful for understanding expected failure behavior when `with_virtgpu_kumquat` is off.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquatSync.cpp`
- **Purpose**: Kumquat sync helper implementation over file-descriptor primitives.
- **Important symbols/configuration**:
  - `wait(syncFd, timeoutMs)` ignores timeout and performs eventfd-style `read` then `write` of `uint64_t count`.
  - `dup` and `close` forward to POSIX calls.
  - Factory `kumquatCreateSyncHelper()` returns new helper.
- **Dependencies**: `VirtGpuKumquatSync.h`, `unistd.h`.
- **Integration role**: Sync abstraction for fence/event signaling in Kumquat path.
- **Risks**:
  - Timeout parameter is currently unused.
  - Assumes sync FDs are eventfds; comment notes this may change.
  - Blocking semantics depend on FD state/mode.
- **Study notes**: If Kumquat sync primitives evolve beyond eventfd, this file is a likely compatibility hotspot.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/VirtGpuKumquatSync.h`
- **Purpose**: Declares `VirtGpuKumquatSyncHelper` implementing `SyncHelper` interface.
- **Important symbols/configuration**:
  - Overrides `wait`, `debugPrint`, `dup`, `close`.
- **Dependencies**: `Sync.h`.
- **Integration role**: Header contract for Kumquat-specific sync helper used by platform factory.
- **Risks**:
  - None beyond implementation constraints in `.cpp`.
- **Study notes**: Minimal interface layer; behavior is entirely in implementation.

### `sources/graphics/mesa/src/gfxstream/guest/platform/kumquat/meson.build`
- **Purpose**: Build wiring for Kumquat platform library and conditional stub/real implementation selection.
- **Important symbols/configuration**:
  - Guard: `if with_virtgpu_kumquat`.
  - Enabled path builds:
    - `VirtGpuKumquatBlob.cpp`
    - `VirtGpuKumquatBlobMapping.cpp`
    - `VirtGpuKumquatDevice.cpp`
    - `VirtGpuKumquatSync.cpp`
    - plus `subdir('vulkan-mapper')`.
  - Disabled path uses `VirtGpuKumquatStub.cpp` and sets `dep_gfxstream_vulkan_mapper = null_dep`.
  - Creates static lib `platform_virtgpu_kumquat` with required include dirs and deps (`dep_virtgpu_kumquat_ffi`, mapper dep, Mesa util deps).
- **Dependencies**: Meson options/variables (`with_virtgpu_kumquat`, include/dependency vars from parent build).
- **Integration role**: Compile-time switch that determines whether runtime supports real Kumquat backend.
- **Risks**:
  - Misconfigured `with_virtgpu_kumquat` silently flips to stub behavior if callers do not validate returned pointers.
- **Study notes**: This file is the canonical source for feature gating and linkage expectations.

