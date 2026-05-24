# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk_libva.c

Source group: `group-024579-20ad28ec77fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk.c`

- **Purpose**: Core utility/bridge layer between GStreamer video types and Intel Media SDK/oneVPL (`mfx*`) session/runtime behavior. Handles session open/close, format conversion, frame-info population, orientation mapping, and plugin load helper.
- **Important symbols/config**:
  - `gst_msdk_video_format_to_mfx_map[]`: central static map from `GstVideoFormat` to `MFX_CHROMAFORMAT_*` and `MFX_FOURCC_*`, gated by `MFX_VERSION`.
  - `msdk_status_to_string()`: maps `mfxStatus` codes to readable diagnostics.
  - `msdk_init_msdk_session()`: dual-path init.
    - `MFX_VERSION >= 2000`: oneVPL dispatcher path (`MFXLoad`, config filters, impl enumeration, `MFXCreateSession`).
    - `< 2000`: legacy Media SDK path (`MFXInitEx`).
  - `_set_pci_id()` (non-Windows): reads `VADisplayPCIID` and applies oneVPL filter key `mfxImplDescription.mfxDeviceDescription.DeviceID`.
  - `gst_msdk_set_mfx_frame_info_from_video_info()`: computes aligned surface geometry and bit-depth/shift from GStreamer info.
  - `gst_msdk_set_video_alignment()`: default 128-byte pitch alignment, 64-byte for BGRA/BGRx/BGR10A2/RGB16.
- **Dependencies**:
  - GStreamer core/video/allocator APIs.
  - Intel `mfxvideo.h`; oneVPL dispatcher (`mfxdispatcher.h`) for `>=2000`.
  - VA-API on non-Windows (via context/handle usage and PCI ID filtering).
- **Integration role**:
  - Shared backend helper used by MSDK encoder/decoder/VPP elements to normalize caps/format/session behavior.
  - Encapsulates runtime differences between legacy Media SDK and oneVPL so higher layers call stable helpers (`msdk_open_session`, format converters, etc.).
- **Risks / edge cases**:
  - Version-guarded mappings can diverge from actual runtime support; unsupported formats return `-1`/`UNKNOWN`.
  - `implementation_names[MFX_IMPL_BASETYPE(...)]` assumes base type index is in-range.
  - Session init may fail hard on PCI-ID filtering path (`_set_pci_id`) even when generic HW impl might exist.
  - Frame dimension derivation relies on stride/offset assumptions; unusual planar layouts could miscompute `Width/Height`.
  - `gst_msdk_load_plugin()` is effectively no-op on oneVPL (`>=2000`), which can surprise callers expecting explicit plugin load semantics.
- **Study notes**:
  - Track migration boundary: this file is where oneVPL vs Media SDK behavior is concentrated.
  - Start debugging pipeline init failures with `msdk_status_to_string()` logs and config filter setup in `msdk_init_msdk_session()`.
  - Format/caps issues should be investigated first via `gst_msdk_video_format_to_mfx_map[]` and frame-info setter.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk.h`

- **Purpose**: Public internal header for MSDK subsystem; defines session struct, compatibility macros, caps helpers, and function prototypes used across plugin sources.
- **Important symbols/config**:
  - `MsdkSession { impl_idx, session, loader }`: state carrier across oneVPL/legacy flows.
  - `MFX_API_SDK`: compile-time string selecting `"Intel(R) oneVPL"` vs `"Intel(R) Media SDK"`.
  - Caps macros: `GST_MSDK_CAPS_MAKE*`, with platform split:
    - non-Windows: plain + DMABuf + `memory:VAMemory`.
    - Windows: plain + `memory:D3D11Memory`.
  - For `MFX_VERSION < 2000`: `mfxLoader` typedef and `MFXUnload` macro alias (`GstMFXUnload`) to avoid symbol redefinition collisions.
- **Dependencies**:
  - GStreamer (`gst`, `video`, allocators).
  - Intel MFX headers (`mfxvideo.h`, plus `mfxplugin.h` or `mfxdispatcher.h` by version).
- **Integration role**:
  - Contract boundary consumed by multiple backend files (`msdk.c`, VA helpers, platform-specific pieces).
  - Centralizes compile-time portability decisions for Windows/Linux and oneVPL/MediaSDK eras.
- **Risks / edge cases**:
  - oneVPL compatibility shims (`mfxPluginUID` and plugin ID statics) are placeholder-like and may not map to true plugin model expectations.
  - Macro-based caps composition can hide feature mismatches if downstream expects different memory features.
- **Study notes**:
  - Read this first to understand which APIs are considered shared/stable versus file-local.
  - `MFX_VERSION` guards in this header define most conditional compilation topology for the subsystem.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk_d3d.c`

- **Purpose**: Windows/D3D-related translation unit placeholder; currently only includes `msdk.h`.
- **Important symbols/config**: None defined in this file.
- **Dependencies**: Indirectly depends on whatever `msdk.h` brings.
- **Integration role**:
  - Likely retained for build-system/platform partitioning or future D3D-specific implementations.
- **Risks / edge cases**:
  - Empty TU can indicate dead scaffold or missing implementation migrated elsewhere; maintainers may assume behavior exists here when it does not.
- **Study notes**:
  - Confirm with build files and other `msdk_*` sources where D3D logic actually lives before refactoring/removal.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk_libva.c`

- **Purpose**: VA-API interop conversion helpers for MSDK path: status translation and format mapping between MFX and VA namespaces.
- **Important symbols/config**:
  - `gst_msdk_fourcc_mfx_to_va[]`: bidirectional mapping table for surface fourcc values, with `MFX_VERSION`-gated modern formats (12-bit, RGB565, RGBP/BGRP).
  - `gst_msdk_rt_mfx_to_va[]`: chroma/render-target format map (`YUV420/422/444`).
  - `gst_msdk_get_mfx_status_from_va_status()`: maps selected `VAStatus` classes to coarse `mfxStatus`.
  - Lookup helpers:
    - `gst_msdk_get_va_fourcc_from_mfx_fourcc()`
    - `gst_msdk_get_mfx_fourcc_from_va_fourcc()`
    - `gst_msdk_get_va_rt_format_from_mfx_rt_format()`
    - `gst_msdk_get_mfx_rt_format_from_va_rt_format()`
- **Dependencies**:
  - VA-API headers (`va/va_drm.h`).
  - GStreamer types (`guint` etc.) and `mfxvideo.h`.
- **Integration role**:
  - Glue layer for Linux VA-backed memory/surfaces, enabling consistent format negotiation across MSDK and VA interfaces.
- **Risks / edge cases**:
  - Unknown mappings return `0`, which can silently propagate as invalid format if not validated by callers.
  - Status translation is lossy (many VA errors collapsed into `MFX_ERR_UNSUPPORTED`, `NOT_INITIALIZED`, or `UNKNOWN`).
  - Mapping coverage is compile-time-version-dependent; runtime driver capability may still differ.
- **Study notes**:
  - For VA negotiation bugs, inspect this table first, then validate corresponding entries in `msdk.c` GStreamer<->MFX map for end-to-end consistency.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk_libva.h`

- **Purpose**: Header declaration surface for VA interop conversion helpers implemented in `msdk_libva.c`.
- **Important symbols/config**:
  - Declares 5 conversion/status APIs; no additional state or structs.
  - Uses `G_BEGIN_DECLS` for C++ compatibility.
- **Dependencies**:
  - Includes `va/va.h`, GStreamer core header, and `mfxvideo.h`.
- **Integration role**:
  - Small, focused API boundary consumed by other MSDK components that need VA<->MFX translation.
- **Risks / edge cases**:
  - API shape returns primitive `guint`/`mfxStatus` only; no explicit error channel beyond sentinel `0`/mapped status.
- **Study notes**:
  - Treat as utility API; behavior details are entirely table-driven in the `.c` file.

