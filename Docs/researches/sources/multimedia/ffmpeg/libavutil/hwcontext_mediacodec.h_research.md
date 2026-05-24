# Research: sources/multimedia/ffmpeg/libavutil/hwcontext_mediacodec.h

Source group: `group-023585-f03eb43c549c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_drm.c`
- **Purpose:** Implements FFmpeg `AV_HWDEVICE_TYPE_DRM` runtime: device open/close, frame buffer acquisition, CPU mapping/unmapping of DRM PRIME frames, and SW<->HW transfers.
- **Important symbols/configuration:** `drm_device_create`, `drm_get_buffer`, `drm_map_frame`, `drm_transfer_data_to/from`, `drm_map_from`, `ff_hwcontext_type_drm`; conditional DMA-BUF sync via `HAVE_LINUX_DMA_BUF_H`.
- **Dependencies:** Linux syscalls (`open`, `mmap`, `ioctl`, `munmap`), libdrm (`drmGetVersion`), FFmpeg hwframe internals (`ff_hwframe_map_create`), `AVDRMFrameDescriptor`.
- **Integration role:** Bridges DRM PRIME objects (`AV_PIX_FMT_DRM_PRIME`) to CPU-accessible memory and hooks into generic HWContext dispatch table.
- **Risks:** Sync ioctl errors are intentionally ignored (compatibility choice), so cache/coherency bugs may be platform-specific; assumes descriptor plane/object layout validity (guarded mostly by asserts); mmap failure path must stay correct to avoid leaks.
- **Study notes:** Follow `drm_map_frame` lifecycle carefully: mmap objects -> build plane pointers -> register unmap callback -> optional DMA_BUF sync start/end.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_drm.h`
- **Purpose:** Public API structs for DRM hwcontext and DRM PRIME frame descriptors.
- **Important symbols/configuration:** `AV_DRM_MAX_PLANES`, `AVDRMObjectDescriptor`, `AVDRMPlaneDescriptor`, `AVDRMLayerDescriptor`, `AVDRMFrameDescriptor`, `AVDRMDeviceContext`.
- **Dependencies:** Generic C types + DRM modifier semantics (`DRM_FORMAT_MOD_*`) expected by importers.
- **Integration role:** Shared contract between producers/consumers of `AV_PIX_FMT_DRM_PRIME`, including EGL dma-buf import style metadata.
- **Risks:** Descriptor correctness is caller-owned; bad `object_index/offset/pitch` can break mapping/import paths.
- **Study notes:** Plane ordering rule (layer-major then plane-major) is important for compatibility with software-format pointer ordering.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_dxva2.c`
- **Purpose:** Full DXVA2 backend: D3D device manager creation, surface pool management, mapping/transfer, and registration as `AV_HWDEVICE_TYPE_DXVA2`.
- **Important symbols/configuration:** `DXVA2FramesContext`, `DXVA2DevicePriv`, `supported_formats[]`, `dxva2_init_pool`, `dxva2_map_frame`, `dxva2_device_create(9/9ex)`, `ff_hwcontext_type_dxva2`.
- **Dependencies:** Windows COM APIs (`d3d9`, `dxva2`), dynamic loading (`dlopen/dlsym` compat layer), FFmpeg image copy helpers and map descriptors.
- **Integration role:** Supplies `AV_PIX_FMT_DXVA2_VLD` frames and conversion/mapping to software formats, and serves as an interop source for OpenCL/QSV derivations.
- **Risks:** COM lifetime/handle lifecycle is complex; wrong pool assumptions (fixed-size expectations) can fail late; format mapping table limits supported SW formats.
- **Study notes:** Internal pool alloc returns wrapper refs over pre-created `IDirect3DSurface9*`; actual surface lifetime is owned by frames uninit path, not per-buffer free callback.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_dxva2.h`
- **Purpose:** Public DXVA2 device/frames context definitions.
- **Important symbols/configuration:** `AVDXVA2DeviceContext.devmgr`, `AVDXVA2FramesContext.surface_type/surfaces/nb_surfaces/decoder_to_release`.
- **Dependencies:** D3D9 and DXVA2 headers/types.
- **Integration role:** Caller-populated configuration surface for FFmpeg DXVA2 backend and external pools.
- **Risks:** Caller must set correct `surface_type`; incorrect decoder/surface ownership can trigger driver-specific teardown issues.
- **Study notes:** Header explicitly documents fixed-size pool behavior and external pool contract (`data` points to `IDirect3DSurface9*`).

## `sources/multimedia/ffmpeg/libavutil/hwcontext_internal.h`
- **Purpose:** Internal abstraction layer for all hardware backends.
- **Important symbols/configuration:** `HWContextType` function table; `FFHWFramesContext` private wrapper; `HWMapDescriptor`; `ff_hwframe_map_create`/`ff_hwframe_map_replace`; extern backend registrations.
- **Dependencies:** Core FFmpeg buffer/frame/hwcontext types.
- **Integration role:** Central polymorphic dispatch used by backend implementations (`drm`, `dxva2`, `opencl`, `qsv`, etc.).
- **Risks:** Contract mismatches in callbacks (map/unmap, derive, transfer) can cause cross-backend regressions.
- **Study notes:** Understanding this file is key before modifying any backend; it defines lifecycle and mapping semantics used everywhere.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_mediacodec.c`
- **Purpose:** Android MediaCodec hwdevice backend with optional auto-creation of persistent input surface.
- **Important symbols/configuration:** `MediaCodecDeviceContext`, `mc_device_create/init/uninit`, option key `"create_window"`, registration `ff_hwcontext_type_mediacodec`.
- **Dependencies:** Android NDK (`ANativeWindow`, `NdkMediaCodec`), runtime loading of `libmediandk.so`.
- **Integration role:** Provides `AV_HWDEVICE_TYPE_MEDIACODEC` device context used by codecs expecting `AV_PIX_FMT_MEDIACODEC`.
- **Risks:** Dynamic symbol lookup failures return generic errors; silent no-op behavior when no surface and `create_window=0` may hide setup mistakes.
- **Study notes:** Backward-compatibility behavior intentionally tolerates “dummy” contexts without actual surface handles.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_mediacodec.h`
- **Purpose:** Public MediaCodec device context fields for surface/native window control.
- **Important symbols/configuration:** `AVMediaCodecDeviceContext.surface`, `.native_window`, `.create_window`.
- **Dependencies:** Opaque pointer-level API (Java `Surface` / `ANativeWindow` ownership handled externally).
- **Integration role:** Caller-facing configuration object consumed by `hwcontext_mediacodec.c`.
- **Risks:** Ambiguous pointer ownership/lifetime across Java/native boundaries; misuse can leak or dangle windows.
- **Study notes:** Option parity with CLI is documented (`-init_hw_device mediacodec=...,create_window=1`).

## `sources/multimedia/ffmpeg/libavutil/hwcontext_oh.c`
- **Purpose:** Minimal OpenHarmony codec hwdevice backend scaffold.
- **Important symbols/configuration:** `oh_device_create`, `ff_hwcontext_type_oh`.
- **Dependencies:** OpenHarmony multimedia header (`native_avcodec_base.h`) plus generic hwcontext internals.
- **Integration role:** Registers `AV_HWDEVICE_TYPE_OHCODEC` with pixel format `AV_PIX_FMT_OHCODEC`.
- **Risks:** Very limited validation/initialization; currently only rejects explicit device selection.
- **Study notes:** This backend is intentionally thin and likely expected to grow in future revisions.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_oh.h`
- **Purpose:** Public OpenHarmony device context structure.
- **Important symbols/configuration:** `AVOHCodecDeviceContext.native_window`.
- **Dependencies:** Opaque pointer to `OHNativeWindow`.
- **Integration role:** Data carrier for `ohcodec` backend configuration.
- **Risks:** No lifecycle helpers here; user/backend coordination must manage native window lifetime safely.
- **Study notes:** API mirrors MediaCodec-style design with opaque native window pointer.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_opencl.c`
- **Purpose:** Comprehensive OpenCL backend: device discovery/filtering, context/queue setup, pool allocation, transfer/map operations, and multi-backend interop (DRM/VAAPI/QSV/DXVA2/D3D11/VideoToolbox).
- **Important symbols/configuration:** `OpenCLDeviceContext`, `OpenCLFramesContext`, `OpenCLDeviceSelector`, `opencl_device_create_internal`, `opencl_frames_get_constraints`, `opencl_map_to/from`, `opencl_frames_derive_to`, `ff_hwcontext_type_opencl`; numerous `HAVE_OPENCL_*` feature gates.
- **Dependencies:** OpenCL core APIs plus optional extension headers/functions (Intel VAAPI/Beignet, DX9 media sharing, D3D11 sharing, ARM import memory, Apple IOSurface interop), and dependent FFmpeg hwcontext headers.
- **Integration role:** Acts as both standalone compute frame backend (`AV_PIX_FMT_OPENCL`) and interop hub for zero-copy/low-copy pipelines across several HW APIs.
- **Risks:** High conditional complexity and extension/runtime capability matrix; subtle sync/acquire/release ordering bugs can corrupt data; partial event-error handling paths can mask failures.
- **Study notes:** Trace in layers: generic OpenCL path first (device/pool/map/transfer), then per-interop branch (derive + map + unmap) guarded by compile/runtime capability flags.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_opencl.h`
- **Purpose:** Public OpenCL hwdevice/hwframes structs and frame descriptor contract.
- **Important symbols/configuration:** `AVOpenCLFrameDescriptor`, `AVOpenCLDeviceContext(device_id/context/command_queue)`, `AVOpenCLFramesContext.command_queue`.
- **Dependencies:** OpenCL headers (`cl.h`) and FFmpeg frame constants.
- **Integration role:** Defines user-provided pool descriptor format and optional queue injection points.
- **Risks:** If external pool descriptors do not match expected plane layout, map/transfer behavior breaks.
- **Study notes:** Internal pools are described as dynamic and mainly for OpenCL-native usage; interop usually prefers deriving from foreign HW contexts.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_qsv.c`
- **Purpose:** Intel QSV backend implementation spanning oneVPL/MediaSDK session management, pool creation (fixed/dynamic), child-device interop (VAAPI/D3D11/DXVA2), frame mapping, and upload/download transfer via VPP.
- **Important symbols/configuration:** `QSVDeviceContext`, `QSVFramesContext`, `supported_pixel_formats[]`, `qsv_create_mfx_session` (oneVPL vs legacy paths), `qsv_init_child_ctx`, `qsv_transfer_data_to/from`, `qsv_frames_derive_to/from`, `qsv_map_to/from`, `ff_hwcontext_type_qsv`.
- **Dependencies:** Intel Media SDK / oneVPL (`mfxvideo.h`, optional `mfxdispatcher.h`), OS graphics backends, FFmpeg hwcontext helpers, optional pthread synchronization.
- **Integration role:** Provides `AV_PIX_FMT_QSV` frame management and interop bridge to platform-native surfaces; central for Intel HW accelerated decode/encode/VPP pipelines.
- **Risks:** Very high lifecycle complexity (sessions, loaders, child contexts, dynamic pool paths); alignment/padding rules are strict; behavior differs by runtime version, backend, and compile flags.
- **Study notes:** Distinguish three axes: session creation path (oneVPL vs MediaSDK), pool mode (fixed vs dynamic), and child backend type (VAAPI/D3D11/DXVA2). Most bugs sit at their intersections.

## `sources/multimedia/ffmpeg/libavutil/hwcontext_qsv.h`
- **Purpose:** Public QSV device/frames context API.
- **Important symbols/configuration:** `AVQSVDeviceContext.session/loader`, `AVQSVFramesContext.surfaces/nb_surfaces/frame_type/info`.
- **Dependencies:** `mfxvideo.h` types.
- **Integration role:** User-visible configuration/results for QSV sessions and frame pools.
- **Risks:** Misinterpreting `nb_surfaces==0` (dynamic pool mode) vs fixed pool can break allocation assumptions; loader ownership differs for oneVPL vs non-oneVPL.
- **Study notes:** Header comments encode key operational constraints (dynamic pool support only for newer oneVPL GPU runtimes on specific backends).

## `sources/multimedia/ffmpeg/libavutil/hwcontext_stub.c`
- **Purpose:** Build-time stub for Vulkan helper symbols when `CONFIG_VULKAN` is disabled.
- **Important symbols/configuration:** `av_vkfmt_from_pixfmt`, `av_vk_frame_alloc` return `NULL` under `#if !CONFIG_VULKAN`.
- **Dependencies:** Minimal (`pixfmt.h` and forward typedefs).
- **Integration role:** Keeps link-time symbol availability without Vulkan backend enabled.
- **Risks:** Callers must handle NULL returns; otherwise runtime failures can occur in optional Vulkan code paths.
- **Study notes:** This is a compatibility shim, not functional backend logic.

