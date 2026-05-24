# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkallocator_libva.h

Source group: `group-024576-9310178fba4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdk.c`
- **Purpose:** Plugin entrypoint; initializes debug categories and registers all MSDK encoder/decoder/VPP elements.
- **Key symbols/config:** `plugin_init`, `_register_encoder/_decoder`, static codec lists, `MFX_VERSION >= 2000` dynamic capability path, codec feature flags (`USE_MSDK_VP9_*`, `USE_MSDK_AV1_*`).
- **Dependencies:** GStreamer plugin API, per-codec register functions, `gstmsdkcaps*` capability builders, `GstMsdkContext`.
- **Integration role:** Central registry glue between detected MediaSDK/oneVPL capabilities and exposed element factories.
- **Risks:** Returns `TRUE` when context creation fails (avoids blacklist but silently disables features); encoder/decoder registration loops appear to skip `gst_caps_unref()` on some failure `continue` paths (possible caps leaks).
- **Study notes:** Understand fallback model: dynamic caps via impl description first, static caps second; this file controls what shows up in `gst-inspect`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkallocator.c`
- **Purpose:** System-memory import helper to wrap `GstBuffer` as `mfxFrameSurface1`.
- **Key symbols/config:** `map_data`, `gst_msdk_import_sys_mem_to_msdk_surface`, `gst_msdk_frame_surface_quark_get`.
- **Dependencies:** `GstVideoFrame` mapping, MediaSDK frame layout (`mfxFrameData` fields), format-specific plane mapping.
- **Integration role:** Bridge path when hardware-native memory is unavailable and system memory must be fed into MSDK surfaces.
- **Risks:** `GST_VIDEO_FORMAT_Y412_LE` mapping uses `mfx_surface->Data.Y` before initialization (likely pointer bug); surface pointers are derived from mapped frame memory assumptions.
- **Study notes:** Compare per-format pointer arithmetic with libva/d3d variants to verify consistency.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkallocator.h`
- **Purpose:** Shared allocator API and memory/surface structs for Linux VA and Windows D3D11 backends.
- **Key symbols/config:** `GstMsdkMemoryID`, `GstMsdkSurface`, frame allocator callbacks (`gst_msdk_frame_alloc/free/lock/unlock/get_hdl`), import helpers.
- **Dependencies:** `msdk.h`, `gstmsdkcontext.h`, VA structs on Linux / D3D11 texture handles on Windows.
- **Integration role:** Contract layer used by codec/VPP components when binding external frame allocators to MSDK sessions.
- **Risks:** Platform-specific struct members require strict build-path separation; misuse of `MemId` casting can corrupt memory.
- **Study notes:** This header is the ABI seam for both allocator implementations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkallocator_d3d.c`
- **Purpose:** D3D11-backed external frame allocator and buffer-to-surface import on Windows.
- **Key symbols/config:** `gst_msdk_frame_alloc/free/get_hdl`, `gst_msdk_import_to_msdk_surface`, `GST_MAP_D3D11`, allocator installed via `gst_msdk_set_frame_allocator`.
- **Dependencies:** `gst/d3d11`, `GstBufferPool`, D3D11 allocation params/bind flags, context cached allocation response APIs.
- **Integration role:** Provides GPU memory surfaces (`ID3D11Texture2D + subresource`) to MSDK encoder/decoder/VPP pipelines.
- **Risks:** Potential null dereference if `gst_msdk_import_to_msdk_surface()` fails but code still accesses `msdk_surface->surface`; lock/unlock are stubs (`MFX_ERR_NONE`) so CPU access semantics are minimal.
- **Study notes:** Qdata caching on `GstMemory` avoids re-wrapping surfaces; audit lifetime rules when buffers are recycled.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkallocator_libva.c`
- **Purpose:** VA-API-backed allocator, lock/unlock mapping, dmabuf export/import utilities.
- **Key symbols/config:** `gst_msdk_frame_alloc/free/lock/unlock/get_hdl`, `gst_msdk_export_dmabuf_to_vasurface`, `gst_msdk_replace_mfx_memid`, modifier query helpers.
- **Dependencies:** `libva`, DRM formats/modifiers, `gst/va` allocators/display helpers, MSDK status conversion helpers.
- **Integration role:** Core Linux hardware-memory path for decode/encode/VPP interoperability and dmabuf workflows.
- **Risks:** `MFX_FOURCC_P8` allocation branch stores pointers to a stack `GstMsdkMemoryID` (`mids[i] = &msdk_mid`) which is lifetime-unsafe; `VA_FOURCC_UYVY` lock mapping uses `data->U = data->U + 1` (likely typo, should derive from `Y`); `gst_msdk_replace_mfx_memid` explicitly non-thread-safe.
- **Study notes:** Modifier handling (`gst_msdk_get_supported_modifiers`) is important for zero-copy negotiation quality.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkallocator_libva.h`
- **Purpose:** Public declarations for libva-specific allocator utility APIs.
- **Key symbols/config:** dmabuf info/export helpers, memid replacement, modifier discovery.
- **Dependencies:** `gstmsdkallocator.h`, VA types (`VASurfaceID`).
- **Integration role:** Used by other MSDK components to bridge dmabuf and VA surfaces.
- **Risks:** APIs expose low-level surface mutation (`replace_mfx_memid`), so misuse can break synchronization/lifetime guarantees.
- **Study notes:** Good index for Linux-only advanced interop entry points.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkav1dec.c`
- **Purpose:** AV1 decoder element class registration and decoder-specific parameter setup.
- **Key symbols/config:** `gst_msdkav1dec_configure`, `gst_msdkav1dec_preinit_decoder`, `gst_msdkav1dec_register`, documented caps strings (raw + DMABuf/VAMemory/D3D11Memory).
- **Dependencies:** Base class `GstMsdkDec`, MFX codec ID/constants, caps template utility.
- **Integration role:** Thin codec specialization on top of common MSDK decode base.
- **Risks:** Assumes supported profile/format space is handled upstream by caps; little runtime fallback logic in this class.
- **Study notes:** Minimal logic file; most behavior is inherited from `gstmsdkdec`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkav1dec.h`
- **Purpose:** AV1 decoder type declarations and registration prototype.
- **Key symbols/config:** `GstMsdkAV1Dec` extends `GstMsdkDec`.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** Header used by plugin registrar and decoder implementation.
- **Risks:** None beyond normal GObject subtype boilerplate.
- **Study notes:** Confirms AV1 decoder has no extra instance state.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkav1enc.c`
- **Purpose:** AV1 encoder element specialization (properties, caps negotiation, MFX ext-buffer configuration).
- **Key symbols/config:** properties `num-tile-rows`, `num-tile-cols`, `b-pyramid`, `p-pyramid`, optional `palette`/`intrabc` (`MFX_VERSION >= 2013`); ext buffers (`MFX_EXTBUFF_AV1_*`).
- **Dependencies:** Base `GstMsdkEnc`, downstream caps negotiation, MFX AV1 extension structs.
- **Integration role:** Codec-specific policy layer over common MSDK encode engine.
- **Risks:** Uses `g_assert_not_reached()` for unsupported profile/format paths (can hard-abort in debug builds); profile handling is effectively `main`-only in shown logic.
- **Study notes:** Good file for mapping GObject properties to MFX ext options.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkav1enc.h`
- **Purpose:** AV1 encoder type/state declaration.
- **Key symbols/config:** instance fields for profile, tile/pyramid flags, SCC flags, and attached AV1 ext-param structs.
- **Dependencies:** `gstmsdkenc.h`, AV1 parser header, MFX AV1 ext types.
- **Integration role:** Defines persistent encoder instance state consumed by `gstmsdkav1enc.c`.
- **Risks:** Field defaults/meaning must match property install and configure logic exactly.
- **Study notes:** Helpful to inspect before debugging property-to-bitstream behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkcaps.c`
- **Purpose:** Capability discovery/generation for encoder, decoder, and VPP (dynamic query-based and static fallback).
- **Key symbols/config:** profile maps (`codec_profs`), format/fourcc mapping, dynamic creators (`gst_msdkcaps_*_create_caps`), static creators, DMA_DRM modifier helpers (Linux), pad template helpers.
- **Dependencies:** MFX query APIs (`MFXVideoENCODE/DECODE/VPP_Query`), `GstVideoInfo`, `gst/va` DRM format/modifier helpers, allocator modifier API.
- **Integration role:** Negotiation backbone that determines which formats/profiles/resolutions and memory features are advertised to the pipeline.
- **Risks:** `_get_smaller_res_width/_height` use unsigned loop `for (; i >= 0; i--)` (underflow/out-of-bounds risk); dynamic probing can still miss edge HW constraints; static caps may over-advertise vs actual runtime support.
- **Study notes:** Most important file for “why caps negotiation succeeded/failed”; trace here first for interop bugs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkcaps.h`
- **Purpose:** Public API for caps creation, pad template setup, and caps/video-info conversions.
- **Key symbols/config:** dynamic/static caps builders, `gst_msdkcaps_set_strings`, `gst_msdkcaps_video_info_from_caps`, Linux DRM helpers.
- **Dependencies:** `msdk.h`, `gstmsdkcontext.h`, codec extension headers.
- **Integration role:** Shared interface used by plugin init and codec elements during registration/negotiation.
- **Risks:** API consumers must pair with platform-specific memory-feature expectations (VAMemory/D3D11/DMABuf).
- **Study notes:** High-level map of caps utility surface area.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkcontext.c`
- **Purpose:** Creates/manages MSDK sessions, device/display binding, child sessions, allocation-response cache, and allocator installation.
- **Key symbols/config:** `gst_msdk_context_new*`, `gst_msdk_context_open`, device selection via env (`GST_MSDK_DRM_DEVICE` Linux, `GST_MSDK_DEVICE` Windows), cached alloc response helpers.
- **Dependencies:** Linux (`gudev`, DRM, VA display), Windows (DXGI/D3D11), MFX session APIs (`MFXVideoCORE_SetHandle`, `MFXJoinSession`, etc.).
- **Integration role:** Central runtime context object shared by enc/dec/vpp instances and allocators.
- **Risks:** Cache/list operations are mostly unlocked (thread-safety concern under concurrent allocator use); parent-context finalize path skips some cleanup fields by design but deserves lifecycle review.
- **Study notes:** Essential for debugging multi-element sharing and hardware-device selection behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkcontext.h`
- **Purpose:** `GstMsdkContext` type/API definition plus allocation-response cache structs.
- **Key symbols/config:** `GstMsdkContextJobType` flags (`DECODER`, `ENCODER`, `VPP`), session/display/device getters, alloc-pool and frame-allocator APIs.
- **Dependencies:** platform VA or D3D11 forward headers.
- **Integration role:** Contract consumed by almost all MSDK subsystem files.
- **Risks:** Ownership conventions (returned refs vs borrowed pointers) must be respected by callers to avoid leaks/UAF.
- **Study notes:** Useful reference for context lifecycle and cross-module method availability.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkcontextutil.c`
- **Purpose:** GStreamer context discovery/propagation helpers for MSDK and underlying display/device contexts.
- **Key symbols/config:** `gst_msdk_context_find`, `gst_msdk_ensure_new_context`, external display/device conversion helpers, `gst_msdk_handle_context_query`.
- **Dependencies:** GStreamer context/query/message APIs, `gst_va_context_query` on Linux or manual pad query walk on Windows.
- **Integration role:** Negotiates shared context across pipeline neighbors and application via `need-context`/`have-context`.
- **Risks:** Context races are possible in complex pipelines; behavior depends on surrounding elements correctly answering context queries.
- **Study notes:** Key file when MSDK elements fail to share VA/D3D11 resources and fall back unexpectedly.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkcontextutil.h`
- **Purpose:** Declarations for context utility operations and context type name constant.
- **Key symbols/config:** `GST_MSDK_CONTEXT_TYPE_NAME`, find/ensure/get/convert/query-handler APIs.
- **Dependencies:** `gstmsdkcontext.h`, platform headers.
- **Integration role:** Public helper surface used by MSDK elements during `set_context`, query handling, and startup.
- **Risks:** Incorrect job type/hardware flags passed here propagate into misconfigured contexts.
- **Study notes:** Start from this header when tracing context plumbing call chains.

