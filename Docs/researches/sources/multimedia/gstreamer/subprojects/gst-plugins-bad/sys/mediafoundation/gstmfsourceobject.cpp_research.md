# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfsourceobject.cpp

Source group: `group-024574-e3aaa51906d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfsourceobject.cpp`
- **Purpose:** Abstract `GstObject` base for Media Foundation capture backends; centralizes lifecycle (`start/stop`), data pull APIs (`fill/create/get_sample`), caps API, and backend selection.
- **Important symbols/config:** `GstMFSourceType`, construct-only properties (`device-path`, `device-name`, `device-index`, `source-type`), `gst_mf_source_object_new()`, `gst_mf_source_object_enumerate()`, `GST_USE_MF_WINRT_CAPTURE` env toggle when both WinRT/Desktop APIs are built.
- **Dependencies:** GStreamer core, GLib object/property system, conditional backend deps (`gstmfcapturewinrt`, `gstmfsourcereader`).
- **Integration role:** Facade used by `mfvideosrc` and enumeration paths to hide backend-specific implementation differences.
- **Risks:** Relies on subclass virtuals with `g_assert` (hard failure if incomplete impl); `get_running_time()` uses weak-ref client clock/base-time assumptions; caps sorting is heuristic (raw > compressed, lexicographic raw format, then resolution/fps).
- **Study notes:** Backend choice is compile-time + optional env override; good entry point to understand source backend dispatch.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfsourceobject.h`
- **Purpose:** Public contract for Media Foundation source backends.
- **Important symbols/config:** `GstMFSourceObject` fields (`source_state`, device identity, weak `client`), class vfunc table (`start/stop/fill/create/get_sample/unlock/unlock_stop/get_caps/set_caps`), `GstMFSourceResult`.
- **Dependencies:** `gst/gst.h`, local utils.
- **Integration role:** Shared ABI between `mfvideosrc` and concrete backends (`sourcereader`, WinRT, DShow fallback path).
- **Risks:** Single `GstMFSourceType` enum value (`VIDEO`) suggests future expansion points but current narrow scope.
- **Study notes:** Comments clarify intended data path differences: raw via `fill`, compressed via `create`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfsourcereader.cpp`
- **Purpose:** Desktop Media Foundation capture backend using `IMFSourceReader`.
- **Important symbols/config:** `GstMFSourceReader`, worker COM thread (`COINIT_MULTITHREADED`), device enumeration (`MFEnumDeviceSources`), media type probing/sorting, sample queue (`GstVecDeque`), data extraction via `fill/create`.
- **Dependencies:** MF COM interfaces, WRL `ComPtr`, GStreamer base/video APIs, shared utils (`gst_mf_media_type_to_caps`, stride update).
- **Integration role:** Default backend for desktop capture path; exposes caps negotiation and frame/sample production through base object vfuncs.
- **Risks:** Only first video stream is considered; only first buffer of `IMFSample` is used; timestamp is derived from pipeline running-time instead of MF sample timestamps; potential subtle threading assumptions around queue/flushing coordination.
- **Study notes:** Bottom-up RGB handling and stride normalization are key for correct raw frame copies.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfsourcereader.h`
- **Purpose:** Final-type declaration and constructor/enumeration APIs for source-reader backend.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, `gst_mf_source_reader_new()`, `gst_mf_source_reader_enumerate()`.
- **Dependencies:** `gstmfsourceobject.h`.
- **Integration role:** Used by source-object factory and enumeration fallback.
- **Risks:** Minimal header; behavior complexity is entirely in `.cpp`.
- **Study notes:** Good boundary file for caller-facing usage.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmftransform.cpp`
- **Purpose:** Generic wrapper around `IMFTransform` (MFT) lifecycle, threading, async event handling, input/output processing, flush/drain, and codec API access.
- **Important symbols/config:** `GstMFTransform`, `GstMFTransformAsyncCallback`, `gst_mf_transform_open/flush/drain/process_input/get_output`, enum params (`MFTEnumEx`/`GstMFTEnum2` path), async event handling (`METransformNeedInput/HaveOutput/DrainComplete`).
- **Dependencies:** MF transform/event COM interfaces, GLib threading/loop primitives, platform loader (`gstmfplatloader`), codec API interface.
- **Integration role:** Core engine reused by MF encoders (and potentially decoders elsewhere) for uniform MFT control.
- **Risks:** Likely stream-ID mixups in calls (`ProcessInput` uses `output_id`; output type enumeration uses `input_id`); async callback `QueryInterface` returns `E_NOTIMPL` (works if only direct callback usage is needed, but atypical COM behavior); lock/condition sequencing is non-trivial.
- **Study notes:** Understand this file before debugging any MF encoder runtime behavior; async vs sync MFT split is central.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmftransform.h`
- **Purpose:** Public API/types for `GstMFTransform`.
- **Important symbols/config:** `GstMFTransformEnumParams`, helper GUID defines for older SDK targets, `GST_MF_TRANSFORM_FLOW_NEED_DATA`, codec-api setter helpers.
- **Dependencies:** MF headers + custom `gststrmif.h` for `ICodecAPI`.
- **Integration role:** Stable interface layer consumed by higher-level codec elements.
- **Risks:** GUID compatibility defines must stay in sync with Windows SDK behavior.
- **Study notes:** Header documents intended runtime contract clearly (open first, then type setup/process/drain).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfutils.cpp`
- **Purpose:** MF↔GStreamer conversion and diagnostics utility layer.
- **Important symbols/config:** video/audio subtype maps, `gst_mf_media_type_to_caps()`, `gst_mf_update_video_info_with_stride()`, `_gst_mf_result()` error logger, attribute dump utilities.
- **Dependencies:** MF attributes/types, GStreamer video/audio APIs, Win32 error string helpers.
- **Integration role:** Shared conversion glue used across source and encoder modules.
- **Risks:** Format map coverage is finite; unknown/partial media attributes can degrade negotiation; default audio channel-mask fallback is heuristic; stride update supports only listed formats.
- **Study notes:** This file explains most caps negotiation behavior and many “unsupported format” outcomes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfutils.h`
- **Purpose:** Public declarations/macros for MF utility helpers.
- **Important symbols/config:** `GST_MF_VIDEO_FORMATS`, `gst_mf_result`/`gst_mf_dump_attributes` debug macros, conversion and stride APIs.
- **Dependencies:** Windows MF headers, GStreamer video/audio headers.
- **Integration role:** Shared include for all MF plugin components.
- **Risks:** Macro-based logging depends on correct `GST_CAT_DEFAULT` setup in each translation unit.
- **Study notes:** `GST_MF_VIDEO_FORMATS` drives advertised raw format set in multiple elements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvideobuffer.cpp`
- **Purpose:** Custom COM buffer implementing `IMFMediaBuffer` + `IMF2DBuffer` for GStreamer video memory interop.
- **Important symbols/config:** `IGstMFVideoBuffer`, wrapped vs owned memory modes, contiguous-copy helpers, user-data destroy hook for tying MF buffer lifetime to mapped `GstVideoFrame`.
- **Dependencies:** MF buffer interfaces, `GstVideoInfo`, C++ mutex.
- **Integration role:** Enables zero-copy-ish path when upstream layout matches MF expectations; otherwise performs explicit repacking.
- **Risks:** Lock semantics are permissive (re-lock behavior may hide caller misuse); copy paths depend on plane/stride assumptions; wrapped memory lifetime correctness depends on user-data callback setup.
- **Study notes:** Critical for understanding performance and lifetime correctness in encoder input path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvideobuffer.h`
- **Purpose:** C++ interface declaration for custom MF video buffer.
- **Important symbols/config:** `IID_IGstMFVideoBuffer`, `CreateInstance`/`CreateInstanceWrapped`, `SetUserData`, full `IMFMediaBuffer`/`IMF2DBuffer` method set.
- **Dependencies:** MF headers, GStreamer video headers, C++ runtime.
- **Integration role:** Consumed by encoder to wrap mapped GStreamer frame memory.
- **Risks:** Explicitly not C API; callers must respect COM lifetime and lock API constraints.
- **Study notes:** Comments clearly describe when copies are forced.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvideoencoder.cpp`
- **Purpose:** Abstract `GstVideoEncoder` base for MF encoders (device enumeration, MFT open/configure, frame ingestion, output mapping, drain/flush, D3D11 interop, dynamic element registration).
- **Important symbols/config:** `gst_mf_video_encoder_init_mft()`, `gst_mf_video_encoder_handle_frame()`, async callback integration (`gst_mf_video_on_new_sample`), timestamp reconciliation for reorder/B-frames, D3D11 sample allocator path, runtime registration (`gst_mf_video_encoder_register`).
- **Dependencies:** `GstMFTransform`, `IGstMFVideoBuffer`, optional D3D11 stack, codec API GUIDs, GStreamer video encoder base class.
- **Integration role:** Shared implementation used by concrete codec elements (e.g., VP9/H264/H265 encoder frontends).
- **Risks:** Timestamp-to-frame matching is heuristic when exact MF metadata mapping is unavailable; reconfigure path can be expensive; D3D11 path has adapter and sync constraints; one logging line reports wrong variable (`ret` vs `last_ret`) in error message context.
- **Study notes:** This is the architectural hub for all MF video encoder elements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvideoencoder.h`
- **Purpose:** Type definitions for MF encoder base class and per-device capability schema.
- **Important symbols/config:** `GstMFVideoEncoderDeviceCaps` (fine-grained codec API support flags), class hooks (`set_option`, `set_src_caps`, `check_reconfigure`), D3D11 interop fields.
- **Dependencies:** GStreamer video encoder API, MF transform/util headers, optional D3D11.
- **Integration role:** Contract for codec-specific subclasses and dynamic class-data setup.
- **Risks:** Macro typo risk in `GST_IS_MF_VIDEO_ENCODER_CLASS` definition (parameter/name mismatch) can cause misuse or compile issues if invoked.
- **Study notes:** Cap flags directly control which GObject properties concrete encoders expose.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvideosrc.cpp`
- **Purpose:** `mfvideosrc` element implementation (`GstPushSrc`) for webcam/video capture via MF source object (and optional DShow fallback).
- **Important symbols/config:** properties (`device-path`, `device-name`, `device-index`, conditional `dispatcher`), caps template (`GST_MF_VIDEO_FORMATS` + optional JPEG), lazy start in `create()`, latency query handling.
- **Dependencies:** `GstMFSourceObject`, GStreamer base/push source APIs, optional DShow backend on desktop.
- **Integration role:** User-facing capture source element in plugin.
- **Risks:** `dispatcher` property is stored but `gst_mf_source_object_new()` is called with `nullptr` in shown path; fixate policy prefers max width/height/fps (can over-select heavy modes); DShow fallback behavior may diverge from MF semantics.
- **Study notes:** Good place to trace negotiation/startup and live-source timing behavior end-to-end.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvideosrc.h`
- **Purpose:** Final-type declaration for `mfvideosrc`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE (GstMFVideoSrc, ...)`.
- **Dependencies:** GStreamer base/video headers.
- **Integration role:** Public type exposure for plugin element.
- **Risks:** None beyond standard element-type declaration concerns.
- **Study notes:** Thin header; logic lives in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvp9enc.cpp`
- **Purpose:** Concrete VP9 encoder element built on `GstMFVideoEncoder`.
- **Important symbols/config:** VP9-specific properties (`bitrate`, `rc-mode`, `max-bitrate`, `quality-vs-speed`, `gop-size`, `threads`, `content-type`, `low-latency`), codec API mappings, dynamic property exposure gated by device caps.
- **Dependencies:** Base MF encoder class, MF codec API enums, WRL.
- **Integration role:** User-facing `mfvp9enc` plugin frontend; translates GObject props into MF output type + codec API settings.
- **Risks:** Many option sets are best-effort warnings (not hard-fail); property changes trigger reconfigure path; minor documentation/string inconsistencies (`pcvbr` text vs enum naming).
- **Study notes:** Illustrates the pattern expected for other MF codec elements (property gating by probed device caps).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfvp9enc.h`
- **Purpose:** VP9 encoder plugin init declaration.
- **Important symbols/config:** `gst_mf_vp9_enc_plugin_init()`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Entry point called during plugin initialization to register VP9 encoder variants.
- **Risks:** None in header itself.
- **Study notes:** Registration wiring is delegated to shared base registration logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gststrmif.h`
- **Purpose:** Compatibility shim re-declaring `ICodecAPI` when platform headers hide it (notably non-desktop family partitions).
- **Important symbols/config:** Guarded `ICodecAPI` C++ and C-style declarations, `IID_ICodecAPI`.
- **Dependencies:** Windows `strmif.h`, COM types.
- **Integration role:** Enables codec API usage uniformly across desktop/UWP build targets for this plugin codebase.
- **Risks:** Local interface copy must remain ABI-compatible with Windows declarations; divergence would be high impact.
- **Study notes:** Necessary portability hack for cross-partition MF encoder property control.

