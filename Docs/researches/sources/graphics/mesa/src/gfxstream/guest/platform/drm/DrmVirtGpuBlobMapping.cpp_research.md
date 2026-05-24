# Research: sources/graphics/mesa/src/gfxstream/guest/platform/drm/DrmVirtGpuBlobMapping.cpp

Source group: `group-021403-1abad731fe9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gfxstream/guest/platform/drm/DrmSync.cpp`
- **Purpose**: Linux DRM/sync-file implementation of `SyncHelper` for waiting on and inspecting fence FDs.
- **Important symbols/config**:
  - `DrmSyncHelper::wait` delegates to `sync_wait(syncFd, timeoutMilliseconds)`.
  - `debugPrint` uses `sync_file_info()` and iterates `sync_fence_info` entries.
  - Timestamp conversion: `DIV_ROUND_UP(timestamp_ns, 1e6)` to milliseconds.
  - `osCreateSyncHelper()` is the platform factory hook.
- **Dependencies**:
  - Mesa/util: `util/libsync.h`, `util/log.h`, `util/macros.h`, `util/u_process.h`.
  - POSIX: `dup`, `close`.
- **Integration role**: Bridges generic gfxstream sync abstraction to Linux sync_file fences used by virtgpu/drm execution paths.
- **Risks**:
  - `debugPrint` is diagnostic-only but assumes `info->sync_fence_info` layout; ABI drift in libsync structs would be fragile.
  - Logging per fence may be noisy under heavy workloads.
- **Study notes**:
  - Good entry point for understanding fence lifecycle from `execBuffer(...kFenceOut)` to wait/debug.
  - Check where `SyncHelper` is consumed to trace sync FD ownership and closure discipline.

---

### `sources/graphics/mesa/src/gfxstream/guest/platform/drm/DrmSync.h`
- **Purpose**: Declares DRM-backed `SyncHelper` implementation.
- **Important symbols/config**:
  - `class DrmSyncHelper : public SyncHelper` overrides `wait`, `debugPrint`, `dup`, `close`.
- **Dependencies**:
  - `Sync.h` interface contract.
- **Integration role**: Compile-time platform binding surface; implementation lives in `DrmSync.cpp`.
- **Risks**:
  - None visible in header; behavior/risk is in implementation and callers’ FD ownership semantics.
- **Study notes**:
  - Compare with non-DRM platform `SyncHelper` variants for API consistency.

---

### `sources/graphics/mesa/src/gfxstream/guest/platform/drm/DrmVirtGpu.h`
- **Purpose**: Declares DRM-based virtgpu device/resource/mapping classes implementing generic `VirtGpu*` interfaces.
- **Important symbols/config**:
  - `DrmVirtGpuResource`: handle wrappers (`blob`, `resource`), map/export/wait/transfer APIs.
  - `DrmVirtGpuResourceMapping`: RAII mmap wrapper.
  - `DrmVirtGpuDevice`: device init, capability query, blob/resource creation/import, execbuffer, DRM/PCI info export.
  - Device metadata fields: primary/render major/minor, bus type, PCI bus info.
- **Dependencies**:
  - `VirtGpu.h` abstraction layer.
  - `xf86drm.h` types and bus info.
- **Integration role**: Core platform implementation used by guest gfxstream to talk to virtio-gpu via DRM ioctls.
- **Risks**:
  - `mDeviceHandle` comment notes non-owned semantics in resource object; lifetime coupling with singleton device is assumed.
- **Study notes**:
  - Read alongside `VirtGpu.h` to map each override to interface expectations (especially ownership and threading).

---

### `sources/graphics/mesa/src/gfxstream/guest/platform/drm/DrmVirtGpuBlob.cpp`
- **Purpose**: Implements `DrmVirtGpuResource` lifecycle and resource operations (map/export/wait/transfers).
- **Important symbols/config**:
  - Global GEM-handle refcounting:
    - `static std::mutex sDrmObjectRefMutex`
    - `static std::unordered_map<uint32_t, int> sDrmObjectRefMap`
  - Destructor closes GEM handle via `DRM_IOCTL_GEM_CLOSE` only when internal refcount drops to zero.
  - `createMapping`: `DRM_IOCTL_VIRTGPU_MAP` + `mmap(MAP_SHARED)`.
  - `exportBlob`: `drmPrimeHandleToFD(..., DRM_CLOEXEC, &fd)` and marks handle type `kMemHandleDmabuf`.
  - `wait`: loops `DRM_IOCTL_VIRTGPU_WAIT` on `EBUSY`.
  - Transfers: `DRM_IOCTL_VIRTGPU_TRANSFER_TO_HOST` / `_FROM_HOST`.
- **Dependencies**:
  - libdrm ioctl helpers (`drmIoctl`, `drmPrimeHandleToFD`), virtgpu uapi structs.
  - Mesa logging.
- **Integration role**: Implements concrete memory/object operations behind higher-level renderer and Vulkan/GLES sharing paths.
- **Risks**:
  - Process-global ref map can become a contention point; correctness depends on all handle paths going through this class.
  - `wait()` has unbounded retry loop on persistent `EBUSY` (can stall indefinitely).
  - `intoRaw()` disables destructor cleanup intentionally; misuse could leak handles.
- **Study notes**:
  - Validate handle-ownership transitions around export/import paths and `intoRaw()` callers.
  - Investigate whether timeout-based wait exists elsewhere and why not used here.

---

### `sources/graphics/mesa/src/gfxstream/guest/platform/drm/DrmVirtGpuBlobMapping.cpp`
- **Purpose**: Implements mmap mapping wrapper for a virtgpu resource.
- **Important symbols/config**:
  - Constructor stores resource shared_ptr + mapped pointer + size.
  - Destructor `munmap(mPtr, mSize)` (RAII unmap).
  - `asRawPtr()` exposes mapped byte pointer.
- **Dependencies**:
  - POSIX `munmap`.
  - `VirtGpuResourceMapping` interface contract.
- **Integration role**: Ensures mapped blob memory is unmapped when mapping object lifetime ends while keeping backing blob alive via `shared_ptr`.
- **Risks**:
  - No null/failed-pointer guard in destructor; assumes constructor only receives valid `mmap` result.
- **Study notes**:
  - Pair with `createMapping()` to confirm all `MAP_FAILED` paths are filtered before object creation.

---

### `sources/graphics/mesa/src/gfxstream/guest/platform/drm/DrmVirtGpuDevice.cpp`
- **Purpose**: Implements DRM virtgpu device discovery/init, capability/context setup, resource/blob creation/import, command submission, and node metadata reporting.
- **Important symbols/config**:
  - Device selection:
    - Enumerates via `drmGetDevices2`.
    - Accepts PCI virtio-gpu (`vendor 0x1af4`, `device 0x1050`) or platform bus.
    - Requires render node.
    - Verifies driver name `"virtio_gpu"` and major version `0`.
  - Params queried via `DRM_IOCTL_VIRTGPU_GETPARAM` into `mCaps.params[]`, including:
    - `VIRTGPU_PARAM_RESOURCE_BLOB`, `..._CREATE_FENCE_PASSING`, `..._CREATE_GUEST_HANDLE`, etc.
  - Non-Android hard gate: must support `VIRTGPU_DRM_CAPSET_GFXSTREAM_VULKAN`.
  - Capset fetch via `DRM_IOCTL_VIRTGPU_GET_CAPS`; fallback logs but does not hard fail.
  - Blob alignment normalized to max(guest page size, reported alignment), default 4096.
  - Context init:
    - always sets `VIRTGPU_CONTEXT_PARAM_NUM_RINGS=2`
    - optional capset ID
    - optional debug process name when supported.
  - Resource APIs:
    - `DRM_IOCTL_VIRTGPU_RESOURCE_CREATE`
    - `DRM_IOCTL_VIRTGPU_RESOURCE_CREATE_BLOB`
    - import via `drmPrimeFDToHandle` + `DRM_IOCTL_VIRTGPU_RESOURCE_INFO`.
  - Command submission:
    - `DRM_IOCTL_VIRTGPU_EXECBUFFER`
    - returns sync fence FD when `kFenceOut` flag set.
- **Dependencies**:
  - libdrm (`xf86drm.h`), virtgpu uapi headers.
  - Mesa utils (`detect_os`, `log`, `os_misc`).
  - Linux stat/major/minor macros.
- **Integration role**: Primary backend that turns gfxstream’s abstract virtgpu operations into kernel DRM ioctls; central to guest GPU command/data path.
- **Risks**:
  - `openDevice()` exits on first candidate open/version failure (`goto out`) instead of trying remaining devices; may skip usable later devices.
  - Destructor unconditionally `close(mDeviceHandle)`; assumes valid/non-shared FD semantics.
  - Capability fetch failure is non-fatal; callers must tolerate partially populated caps.
  - Android/non-Android init behavior differs (SELinux workaround path), which can diverge in diagnostics and capability handling.
- **Study notes**:
  - Audit `kParamMax` ordering vs local `params[]` ordering to ensure index consistency.
  - Trace `execbuffer.flags` definitions to understand fence behavior and ring selection assumptions.
  - Compare with host expectations for `NUM_RINGS=2` and capset requirements.

---

### `sources/graphics/mesa/src/gfxstream/guest/platform/drm/meson.build`
- **Purpose**: Builds DRM virtgpu guest platform code as a static library.
- **Important symbols/config**:
  - Source set: `DrmSync.cpp`, `DrmVirtGpuBlob.cpp`, `DrmVirtGpuBlobMapping.cpp`, `DrmVirtGpuDevice.cpp`.
  - Target: `static_library('platform_virtgpu_drm', ...)`.
  - Include dirs: `inc_platform_virtgpu`, `inc_src`, `inc_include`.
  - Dependencies: `dep_libdrm`, `idep_mesautil`.
- **Dependencies**:
  - Meson build graph for gfxstream guest.
- **Integration role**: Compilation/linkage boundary for DRM-specific guest backend.
- **Risks**:
  - Static library inclusion depends on higher-level Meson conditionals (not shown); feature gating may be elsewhere.
- **Study notes**:
  - Inspect parent Meson files to see when this backend is selected versus alternates/platform stubs.

