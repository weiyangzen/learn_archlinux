# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/videotexturecache-vulkan.mm

Source group: `group-024532-a46d86209428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/metal-helpers.h`
- **Purpose:** Declares Metal/Vulkan interop helpers used by AppleMedia texture/memory paths.
- **Important symbols/config:** `metal_format_to_vulkan()`, `video_info_to_metal_format()`, `_create_vulkan_memory()`.
- **Dependencies:** GStreamer core/video (`gst/gst.h`, `GstVideoInfo`), Apple pixel buffer wrapper (`GstAppleCoreVideoPixelBuffer`), texture cache abstraction (`GstVideoTextureCache`), Vulkan `VkFormat`.
- **Integration role:** Public bridge API shared between Vulkan texture-cache code and upstream buffer wrapping code.
- **Risks:** Mapping helpers assert on unsupported formats in implementation; callers must ensure negotiated formats are limited.
- **Study notes:** Track where `_create_vulkan_memory()` is invoked to understand actual Vulkan memory ownership flow.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/plugin.m`
- **Purpose:** AppleMedia plugin entrypoint; initializes shared memory subsystems and registers Apple-specific elements/providers.
- **Important symbols/config:** `plugin_init()`, `GST_PLUGIN_DEFINE`, platform gates via `TARGET_OS_*`.
- **Dependencies:** CoreVideo memory init, optional iOS GL memory init, AVFoundation source/sink elements, VT decoder/encoder registration.
- **Integration role:** Central plugin wiring layer controlling feature availability per Apple platform.
- **Risks:** Registration matrix is highly platform-conditional; behavior differs significantly across iOS/tvOS/watchOS/macOS/visionOS builds.
- **Study notes:** This file is the fastest place to see which elements are expected in a given target build.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/videotexturecache-gl.h`
- **Purpose:** Declares GL-specific subclass of `GstVideoTextureCache`.
- **Important symbols/config:** `GstVideoTextureCacheGL`, `gst_video_texture_cache_gl_new()`, type macros.
- **Dependencies:** GStreamer GL (`GstGLContext`), CoreVideo texture cache refs (`CVOpenGLESTextureCacheRef` on iOS/tvOS), base texture-cache API.
- **Integration role:** Holds GL context/cache state used for wrapping decoded CoreVideo pixel buffers as GL memory.
- **Risks:** Different storage members by platform (`cache` vs `pool`) imply divergent implementation maturity.
- **Study notes:** Check matching `.m` for supported formats and thread/context constraints.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/videotexturecache-gl.m`
- **Purpose:** Implements GL texture-cache object and memory creation from `CVPixelBuffer`.
- **Important symbols/config:** class lifecycle (`constructed/finalize`), `create_memory` vfunc override, iOS `_do_create_memory()` path, `TextureWrapper` finalizer.
- **Dependencies:** CoreVideo/CoreMedia wrappers, `gst_gl_context_thread_add`, iOS GL memory wrapper (`gst_ios_gl_memory_new_wrapped`), optional iOSurface GL init on macOS.
- **Integration role:** Enables `vtdec` GL output caps (`memory:GLMemory`) by converting decoded planes (NV12/BGRA) into GL textures.
- **Risks:** iOS/tvOS path is implemented; macOS creation path is effectively stubbed (`#if 0`/no texture creation here). Unsupported formats hit `g_warn_if_reached`.
- **Study notes:** Format handling is strict (`BGRA`, `NV12` only); align with `vtdec` caps restrictions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/videotexturecache-vulkan.h`
- **Purpose:** Declares Vulkan-specific texture-cache subclass.
- **Important symbols/config:** `GstVideoTextureCacheVulkan`, `device` field, `gst_video_texture_cache_vulkan_new()`.
- **Dependencies:** GStreamer Vulkan device API + base texture-cache abstraction.
- **Integration role:** Carries Vulkan device context for Apple IOSurface-backed Vulkan memory wrapping.
- **Risks:** Header is thin; real behavior depends on `.mm` and external IOSurface Vulkan memory implementation.
- **Study notes:** Pair with `metal-helpers.h`/`.mm` for format mapping and Metal bridge details.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/videotexturecache-vulkan.mm`
- **Purpose:** Implements Vulkan texture cache plus Metal↔Vulkan format/memory interop helpers.
- **Important symbols/config:** `gst_video_texture_cache_vulkan_create_memory()`, `metal_format_to_vulkan()`, `video_info_to_metal_format()`, `_create_vulkan_memory()`.
- **Dependencies:** MoltenVK private APIs (`vkGetMTLDeviceMVK`), Metal texture creation from IOSurface, Gst IOSurface Vulkan memory wrapper.
- **Integration role:** Supplies Vulkan-image output path for decoded frames under `APPLEMEDIA_MOLTENVK`.
- **Risks:** `create_memory` vfunc currently returns `(GstMemory*) gpixbuf` (placeholder-like), while real wrapping is in `_create_vulkan_memory`; integration relies on external call sites using the helper correctly.
- **Study notes:** Verify end-to-end call graph from `gst_core_video_buffer_new()` to confirm which path is authoritative.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/videotexturecache.h`
- **Purpose:** Defines abstract texture-cache base class used by GL/Vulkan variants.
- **Important symbols/config:** `GstVideoTextureCache` fields (`input_info`, `output_info`, caps), vfuncs `set_format` and `create_memory`.
- **Dependencies:** GObject, GStreamer video info/caps, Apple CoreVideo pixel-buffer wrapper type.
- **Integration role:** Common contract for wrapping CV pixel buffer planes into backend-specific `GstMemory`.
- **Risks:** `create_memory` is mandatory for subclasses; callers will fail if backend doesn’t implement it.
- **Study notes:** Base class only models format/caps bookkeeping; backend resource lifecycle is subclass-owned.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/videotexturecache.m`
- **Purpose:** Implements base `GstVideoTextureCache` behavior.
- **Important symbols/config:** default `set_format` clones out caps and derives input caps by replacing `format`; public wrappers dispatch to class vfuncs.
- **Dependencies:** GStreamer caps/video-info APIs.
- **Integration role:** Shared negotiation helper so backend caches are configured consistently before memory creation.
- **Risks:** Assumes fixed caps; invalid/non-fixed caps trigger early returns.
- **Study notes:** No default `create_memory`; backends must override before use.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/vtdec.c`
- **Purpose:** Main VideoToolbox decoder element (`vtdec`) and HW-only variant (`vtdec_hw`) with async output queue, negotiation, and codec-specific handling.
- **Important symbols/config:**  
  - Capability macros: native/GL/Vulkan src caps, format subsets (`NV12`, `BGRA` for Vulkan).  
  - Session lifecycle: `gst_vtdec_create_session`, `gst_vtdec_invalidate_session`, reset on malfunction/invalid session.  
  - Async threading: `reorder_queue`, `queue_mutex/cond`, output task loop.  
  - Codec-specific logic: H264/HEVC DPB sizing, HEVC alpha detection, VP9 `vpcc` atom generation, AV1 delayed init via sequence-header OBU extraction.  
  - MoltenVK warning path for argument-buffer issue (`MVK_CONFIG_USE_METAL_ARGUMENT_BUFFERS=0` workaround warning).
- **Dependencies:** GstVideoDecoder, VideoToolbox/CoreMedia/CoreVideo, GStreamer codec parsers (H264/H265/AV1), optional GL context helper and optional Vulkan/MoltenVK stack.
- **Integration role:** Core Apple decode backend; bridges compressed elementary streams to system memory, GL textures, or Vulkan images based on downstream caps/features.
- **Risks:**  
  - Complex lock/task choreography (stream lock + queue lock + async callbacks) is deadlock-sensitive.  
  - Many platform/version/availability branches can cause behavior skew.  
  - Format support is intentionally limited for GL/Vulkan paths; unsupported formats assert/warn.  
  - Recoverable VT errors trigger resets; repeated resets can degrade stability/throughput.
- **Study notes:** Prioritize tracing `set_format -> negotiate -> create_session -> output_callback` and texture-cache selection logic for debugging most issues.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/vtdec.h`
- **Purpose:** Declares decoder object state and registration API.
- **Important symbols/config:** `GstVtdec` fields for session, format description, texture cache, reorder queue, drain/flush flags, atomic reset flag, optional Vulkan instance/device, AV1 sequence header storage.
- **Dependencies:** GstVideoDecoder, VideoToolbox/CoreMedia, GL context helper, optional Vulkan headers.
- **Integration role:** Shared state contract for `vtdec.c` runtime behavior and element registration.
- **Risks:** Concurrency semantics are split across mutex/stream-lock/atomic fields; misuse in future edits can introduce races.
- **Study notes:** Comments on lock ownership are important and should be preserved during refactors.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/vtenc.c`
- **Purpose:** VideoToolbox encoder framework backing `vtenc_h264`, `vtenc_h265`, `vtenc_h265a`, `vtenc_prores`, plus macOS HW-only variants.
- **Important symbols/config:**  
  - Rich property model: bitrate, rate-control (`ABR/CBR`), keyframe intervals, realtime, quality, ProRes alpha preservation, data-rate-limits, max-frame-delay.  
  - Session lifecycle and reconfiguration: `require_restart`, `require_reconfigure`, restart/reconfigure on next encode.  
  - Async output queue + task loop mirroring decoder pattern.  
  - Dynamic per-codec type registration via `GType` + `GstVTEncoderDetails`.  
  - macOS/iOS-specific pixel-buffer conversion paths and HEVC-with-alpha throttling workaround.
- **Dependencies:** GstVideoEncoder, VideoToolbox session/property APIs, CoreMedia/CoreVideo wrappers, codec-utils, sysctl (macOS-specific runtime gating).
- **Integration role:** Central Apple hardware/software encoding path and format/profile negotiation bridge between Gst caps and VT session configuration.
- **Risks:**  
  - Locking/order between stream lock, queue lock, object lock, and VT callbacks is intricate.  
  - Property live-reconfigure paths can fail/lag until pending frames drain.  
  - Platform- and OS-version-specific quirks are handled via workarounds; regressions likely if guards are changed.
- **Study notes:** For issue triage, inspect `gst_vtenc_create_session`, `gst_vtenc_encode_frame`, callback/output-loop, and downstream negotiation from first sample buffer.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/vtenc.h`
- **Purpose:** Declares encoder type, per-instance state, and plugin registration symbols.
- **Important symbols/config:** `GstVtencRateControl`, `GstVTEncoderDetails`, state fields for session/config/runtime queues/restart flags/DTS offset handling.
- **Dependencies:** Gst core/video/base queue array, H264 parser type, VideoToolbox.
- **Integration role:** ABI contract shared by dynamic encoder subtype registrations in `vtenc.c`.
- **Risks:** Many runtime flags are coordination-critical (`require_restart`, `require_reconfigure`, `is_flushing`, `dts_offset`); incorrect updates can break timing/order.
- **Study notes:** `GST_VTENC_CLASS_GET_CODEC_DETAILS` qdata pattern is key to understanding how one base implementation serves many element names.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/vtutil.c`
- **Purpose:** Utility layer for CoreFoundation conversions, CF dictionary helpers, ProRes variant mapping, caps format augmentation, supplemental decoder registration.
- **Important symbols/config:** `gst_vtutil_dict_set_*`, `gst_vtutil_codec_type_from/to_prores_variant`, `gst_vtutil_caps_append_video_format`, `gst_vtutil_register_supplemental_decoder`.
- **Dependencies:** CoreFoundation/CoreMedia/VideoToolbox, `dlsym` fallback for supplemental decoder API on toolchains lacking symbols.
- **Integration role:** Shared low-level helper used by both `vtdec` and `vtenc` for CF/VT interop and capability shaping.
- **Risks:** Supplemental decoder registration depends on SDK/runtime availability and symbol resolution; behavior can differ by build toolchain.
- **Study notes:** The conditional compilation around iOS/tvOS/visionOS SDK version (`26.2`) is important for future compatibility updates.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/vtutil.h`
- **Purpose:** Public declarations for `vtutil.c` helpers and shared ProRes pseudo-codec constant.
- **Important symbols/config:** `GST_kCMVideoCodecType_Some_AppleProRes`, CF dictionary helper prototypes, ProRes mapping APIs, caps append utility, supplemental decoder registration API.
- **Dependencies:** GLib, GStreamer, CoreFoundation/CoreMedia types.
- **Integration role:** Common include used across AppleMedia codec sources to avoid duplicated CF/VT glue code.
- **Risks:** Exposes low-level helper surface broadly; signature changes can have wide impact.
- **Study notes:** The pseudo-codec constant is intentional plumbing to select ProRes variants at runtime instead of separate element classes.

