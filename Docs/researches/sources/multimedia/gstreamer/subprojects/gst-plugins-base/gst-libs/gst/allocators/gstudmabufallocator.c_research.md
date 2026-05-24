# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstudmabufallocator.c

Source group: `group-024736-b43c5a7792a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/allocators-prelude.h`
- Purpose: Shared prelude for `gst-allocators` public headers; centralizes symbol visibility macro setup.
- Important symbols/configuration: `GST_ALLOCATORS_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_ALLOCATORS` is set, else `GST_API_IMPORT`.
- Dependencies: Includes `<gst/gst.h>` for core GStreamer API/export macros.
- Integration role: Ensures all allocator APIs have consistent DLL/so export/import annotations.
- Risks: Wrong `BUILDING_GST_ALLOCATORS` definition can break symbol visibility/linking on shared-library builds.
- Study notes: This is infrastructure-only; behavior is controlled by Meson `-DBUILDING_GST_ALLOCATORS`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/allocators.h`
- Purpose: Umbrella include for allocator subsystem public API.
- Important symbols/configuration: Pulls prelude plus `gstdmabuf`, `gstfdmemory`, `gstphysmemory`, `gstdrmdumb`, `gstshmallocator`, `gstudmabufallocator`.
- Dependencies: Depends on all listed allocator headers.
- Integration role: Single entry point for downstream code and GIR c-include target.
- Risks: Header ordering matters for visibility macros and transitive type declarations.
- Study notes: Treat as package surface definition for `gstreamer-allocators-1.0`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstdmabuf.c`
- Purpose: Implements `GstDmaBufAllocator` on top of `GstFdAllocator`.
- Important symbols/configuration: `G_DEFINE_TYPE_WITH_CODE(..., GST_TYPE_FD_ALLOCATOR, ...)`; overrides `mem_map_full`/`mem_unmap_full`; allocator `mem_type = GST_ALLOCATOR_DMABUF`.
- Dependencies: `gstfdmemory` for FD wrapping; optional `<linux/dma-buf.h>` and `ioctl(DMA_BUF_IOCTL_SYNC)` when `HAVE_LINUX_DMA_BUF_H`.
- Integration role: Common dmabuf wrapper used by other allocators (notably DRM dumb export and UDMABUF paths).
- Risks: Without Linux dma-buf sync header, unmap logs warning and synchronization is skipped; potential cache-coherency hazards across devices/CPU.
- Study notes: `gst_dmabuf_allocator_alloc_with_flags()` passes through fd ownership behavior via `GstFdMemoryFlags`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstdmabuf.h`
- Purpose: Public type/API for dmabuf-backed memory and allocator.
- Important symbols/configuration: `GST_CAPS_FEATURE_MEMORY_DMABUF`, `GST_ALLOCATOR_DMABUF`, allocator/type macros, alloc/get-fd/is-dmabuf functions.
- Dependencies: Core GStreamer plus `gstfdmemory.h`; visibility via `GST_ALLOCATORS_API`.
- Integration role: Negotiation guidance for when to use dmabuf caps feature vs regular mappable dmabuf fast path; runtime checks via `gst_is_dmabuf_memory()`.
- Risks: Docs explicitly warn against abusing caps feature as allocator-selection mechanism; misuse can force passthrough unnecessarily.
- Study notes: API design keeps fd ownership in `GstMemory`; callers dup fd if needed beyond memory lifetime.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstdrmdumb.c`
- Purpose: Implements `GstDRMDumbAllocator` for DRM dumb buffers with optional dmabuf export.
- Important symbols/configuration: `GST_DRM_DUMB_MEMORY_TYPE`; construct-only properties `drm-fd` and `drm-device-path`; custom memory struct tracks `handle`, `ptr`, `size`, map refcount.
- Dependencies: Requires `HAVE_LIBDRM` for functional paths (`drmIoctl`, `drmGetCap`, `drmPrimeHandleToFD`, mmap); depends on `gstdmabuf` for export wrapper.
- Integration role: Provides KMS/DRM-native buffer allocation and mapping; bridges to dmabuf for cross-component sharing.
- Risks: Capability checks gate creation; mapping/unmapping/refcount logic is manual; failure paths rely on fd validity and can return NULL in many environments.
- Study notes: Format-aware helpers convert `drm_fourcc` into bpp/effective height, since dumb API itself is pixel-format agnostic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstdrmdumb.h`
- Purpose: Public final-type declaration and API for DRM dumb allocator/memory helpers.
- Important symbols/configuration: `GST_TYPE_DRM_DUMB_ALLOCATOR`; constructors by fd/path; alloc API accepts `drm_fourcc`, `width`, `height`, outputs `pitch`.
- Dependencies: Core GStreamer + allocators prelude; implementation requires libdrm at build/runtime.
- Integration role: External entry points for creating allocator and probing/exporting allocated DRM memory.
- Risks: API availability does not guarantee runtime support; callers must handle nullable returns and capability-dependent behavior.
- Study notes: Memory introspection helpers (`gst_is_drm_dumb_memory`, `get_handle`, `export_dmabuf`) are key integration hooks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstfdmemory.c`
- Purpose: Base fd-backed memory implementation (`GstFdAllocator` + `GstFdMemory` internals).
- Important symbols/configuration: mmap-based `mem_map`/`mem_unmap`; `GST_FD_MEMORY_FLAG_KEEP_MAPPED`, `MAP_PRIVATE`, `DONT_CLOSE`; share/span support.
- Dependencies: `HAVE_MMAP` gates almost all functionality; uses `mmap`, `mprotect`, `munmap`, `close`, `GMutex`.
- Integration role: Foundation for dmabuf/shm/udmabuf allocators; centralizes fd lifecycle and mapping semantics.
- Risks: No-mmap builds return NULL/FALSE paths; map-protection transitions with `KEEP_MAPPED` are subtle; free warns if still mapped.
- Study notes: Parent/sub-memory sharing preserves fd and read-only subviews; span detection requires same fd and contiguous offsets.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstfdmemory.h`
- Purpose: Public API/types for fd allocator.
- Important symbols/configuration: `GST_ALLOCATOR_FD`; `GstFdMemoryFlags`; alloc/alloc_full/is_fd/get_fd APIs.
- Dependencies: Core GStreamer + allocators prelude.
- Integration role: Stable base contract used by higher-level allocators to wrap existing fds and control ownership/mapping policy.
- Risks: `DONT_CLOSE`/default-close semantics are easy to misuse at ownership boundaries.
- Study notes: `alloc_full` (since 1.28) exposes explicit `maxsize/offset/size` for subregion modeling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstphysmemory.c`
- Purpose: Implements interface registration/helpers for physical-address-capable allocators.
- Important symbols/configuration: `G_DEFINE_INTERFACE(GstPhysMemoryAllocator, ...)`; helpers `gst_is_phys_memory()` and `gst_phys_memory_get_phys_addr()`.
- Dependencies: GObject type system + `GstAllocator` interface implementation contracts.
- Integration role: Marker/access path for downstream components that need physical addresses (DMA engines, specialized hardware paths).
- Risks: Interface method `get_phys_addr` must be implemented by concrete allocators; otherwise helper returns 0 after guard.
- Study notes: No allocator implementation here, only capability detection and vfunc dispatch.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstphysmemory.h`
- Purpose: Declares `GstPhysMemoryAllocator` interface API.
- Important symbols/configuration: `GST_TYPE_PHYS_MEMORY_ALLOCATOR`; interface struct with `get_phys_addr` vfunc.
- Dependencies: Core GStreamer + allocators prelude.
- Integration role: Public contract for allocators that can expose physical backing addresses.
- Risks: Physical-address assumptions are platform/security sensitive; API returns `0` when unavailable.
- Study notes: Typo in docs (“physicall”) is cosmetic; semantics are clear.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstshmallocator.c`
- Purpose: `GstShmAllocator` implementation allocating fd-backed shared memory via `memfd_create` or `shm_open`.
- Important symbols/configuration: subclass of `GstFdAllocator`; sets `mem_type = GST_ALLOCATOR_SHM`; marks allocator `GST_ALLOCATOR_FLAG_NO_COPY`; singleton registration/get APIs.
- Dependencies: Build-time `HAVE_MEMFD_CREATE` or `HAVE_SHM_OPEN`; runtime `ftruncate`, mmap-backed fd allocator behavior.
- Integration role: Provides shareable RAM-backed memory with fd transport, suitable for IPC/pools.
- Risks: Allocation has explicit performance cost (documented); unavailable on unsupported platforms; failure handling required for fd/map steps.
- Study notes: Alignment/prefix/padding logic mirrors sysmem patterns and zeroing flags; first map forced RW due to `KEEP_MAPPED`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstshmallocator.h`
- Purpose: Public type/API for shared-memory allocator.
- Important symbols/configuration: `GST_ALLOCATOR_SHM` name; derivable type from `GstFdAllocator`; `init_once` and `get` singleton access.
- Dependencies: `gstfdmemory.h` and allocators visibility macros.
- Integration role: Discover allocator via `gst_allocator_find("shm")` after registration.
- Risks: `gst_shm_allocator_get()` may return NULL if `init_once` not called first.
- Study notes: API intentionally centered on registry pattern rather than direct constructor.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstudmabufallocator.c`
- Purpose: `GstUdmabufAllocator` for creating dmabufs backed by virtual memory (`memfd` + `UDMABUF_CREATE`).
- Important symbols/configuration: subclass of `GstDmaBufAllocator`; `mem_type = GST_ALLOCATOR_UDMABUF`; opens `/dev/udmabuf`; singleton register/get.
- Dependencies: Requires both `HAVE_MEMFD_CREATE` and `HAVE_LINUX_UDMABUF_H`; uses `ioctl(UDMABUF_CREATE)`, seals, fd allocator semantics inherited from dmabuf/fd layers.
- Integration role: Linux-specific path to produce dmabufs from userspace-allocated memory while keeping dmabuf interoperability.
- Risks: Hard dependency on `/dev/udmabuf`; allocator silently unavailable if device/open fails; multiple size-overflow checks indicate high sensitivity to arithmetic correctness.
- Study notes: Uses checked-size arithmetic and optional page-size rounding; zero-prefix/padding handled by explicit writable map.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/gstudmabufallocator.h`
- Purpose: Public final type/API for udmabuf allocator.
- Important symbols/configuration: `GST_ALLOCATOR_UDMABUF`; final type declaration; `init_once` and `get`.
- Dependencies: Depends on `gstdmabuf.h` surface and allocator prelude export macros.
- Integration role: Entry points for runtime discovery of udmabuf capability through registry.
- Risks: Header availability does not imply feature availability; runtime may not register allocator.
- Study notes: Minimal API mirrors shm allocator pattern for consistency.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/allocators/meson.build`
- Purpose: Build/install/package definition for `gstallocators-<api_version>` library.
- Important symbols/configuration: Defines public headers/sources; sets `-DBUILDING_GST_ALLOCATORS`; conditionally adds `HAVE_MEMFD_CREATE`, `HAVE_SHM_OPEN`, `HAVE_GETPAGESIZE`, `_GNU_SOURCE`.
- Dependencies: Links against `gst_dep` and `libdrm_dep`; overrides Meson dependency name `gstreamer-allocators-1.0`.
- Integration role: Controls which allocator code paths compile and which features are exposed at runtime; generates pkg-config and optional GIR.
- Risks: Feature macros derive from host compiler function checks, so cross-build/runtime mismatches are possible if target environment differs.
- Study notes: GIR generation includes umbrella header `gst/allocators/allocators.h`, reinforcing that file as canonical public include.

