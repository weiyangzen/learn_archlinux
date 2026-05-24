# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfcapturedshow.cpp

Source group: `group-024573-44da43214ae7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/AsyncOperations.h`
- **Purpose:** Utility templates for WinRT async interop: attach completion lambdas (`StartAsyncThen`) and provide synchronous wait wrappers (`SyncWait`) over `IAsync*` operations.
- **Important symbols/config:** `StartAsyncThen<TDelegate,TOperation,TLambda>`, overloads for `IAsyncAction`, `IAsyncOperation`, etc.; `AsyncEventDelegate` uses `Event` + callback to signal completion; `SyncWait` wrappers block via `WaitForSingleObjectEx`.
- **Dependencies/integration:** WRL (`Microsoft::WRL::Callback`, `RuntimeClass`, `ComPtr`), WinRT async interfaces (`ABI::Windows::Foundation`), Win32 event APIs.
- **Risks/study notes:** Error propagation relies on `IAsyncInfo::get_ErrorCode`; sync wait can deadlock if called from sensitive threads; template overload `template <typename TResult> HRESULT SyncWait(IAsyncAction*)` has unused `TResult` and looks suspicious for maintainability.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaacdec.cpp`
- **Purpose:** Registers/implements `mfaacdec` (AAC -> PCM16) on top of `GstMFAudioDecoder`.
- **Important symbols/config:** Static pad templates (AAC raw framed input; PCM16 output), `AACWaveInfo` blob setup for `MF_MT_USER_DATA`, input type config (`MF_MT_AAC_*`), output-type selection constrained to `MFAudioFormat_PCM` + 16-bit.
- **Dependencies/integration:** GStreamer audio decoder base, MF media types/attributes, helper layer (`gst_mf_transform_*`, `gst_mf_media_type_to_caps`), AAC utilities (`gst_codec_utils_aac_get_*`).
- **Risks/study notes:** `codec_data` buffer is mapped but not unmapped in this function (resource/lifetime bug risk); failure path after `gst_audio_info_from_caps (&out_audio_info, out_caps)` does not return early, so uninitialized `out_audio_info` could be used.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaacdec.h`
- **Purpose:** Public init declaration for AAC decoder plugin registration.
- **Important symbols/config:** `gst_mf_aac_dec_plugin_init (GstPlugin*, guint rank)`.
- **Dependencies/integration:** Included by module/plugin registration unit; ties into Media Foundation plugin bootstrap.
- **Risks/study notes:** Thin declaration-only header; no local logic risk.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaacenc.cpp`
- **Purpose:** Registers/implements `mfaacenc` (PCM16 -> AAC raw) using `GstMFAudioEncoder`.
- **Important symbols/config:** Runtime `bitrate` property populated from enumerated MFT capabilities; output/input type filtering by channels/rate; default bitrate heuristic when property is `0`; extracts `AudioSpecificConfig` from `MF_MT_USER_DATA` offset `12` and writes `codec_data`.
- **Dependencies/integration:** MF transform enumeration and type negotiation helpers, GStreamer audio encoder base/caps negotiation, COM blob APIs (`GetAllocatedBlob`, `CoTaskMemFree`).
- **Risks/study notes:** Chooses first matching input type (may miss better precision/layout variants); bitrate selection uses nearest >= requested, potentially higher-than-requested output; capability-derived caps are intentionally flagged `MAY_BE_LEAKED` due to class-lifetime behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaacenc.h`
- **Purpose:** Public init declaration for AAC encoder plugin registration.
- **Important symbols/config:** `gst_mf_aac_enc_plugin_init (GstPlugin*, guint rank)`.
- **Dependencies/integration:** Used by plugin init aggregator.
- **Risks/study notes:** Declaration-only.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaudiodecoder.cpp`
- **Purpose:** Abstract MF audio decoder base (`GstMFAudioDecoder`) implementing common open/close/format/frame/drain/flush flow.
- **Important symbols/config:** Class virtual `set_format`; MFT creation from `codec_id/enum_flags/device_index`; input copy into `IMFSample`; output pull loop until `GST_MF_TRANSFORM_FLOW_NEED_DATA`.
- **Dependencies/integration:** Extends `GstAudioDecoder`; uses `GstMFTransform` wrapper and MF sample/buffer APIs.
- **Risks/study notes:** Always copies input/output buffers (CPU overhead); no zero-copy path; decoder output assumes single buffer index `0`; errors in `gst_mf_transform_*` directly surface as flow errors.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaudiodecoder.h`
- **Purpose:** Type/class contract for MF audio decoder subclasses.
- **Important symbols/config:** `GstMFAudioDecoder` with `transform`; class fields `codec_id`, `enum_flags`, `device_index`, and virtual `set_format`.
- **Dependencies/integration:** Depends on `gstmftransform.h`/`gstmfutils.h` and GStreamer audio base classes.
- **Risks/study notes:** Macro `GST_IS_MF_AUDIO_DECODER_CLASS` references `klass` instead of parameter name, suggesting a likely macro typo.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaudioencoder.cpp`
- **Purpose:** Abstract MF audio encoder base (`GstMFAudioEncoder`) for common negotiation, framing, timestamping, drain/flush.
- **Important symbols/config:** Virtuals `get_output_type`, `get_input_type`, `set_src_caps`; fixed frame sizing via `frame_samples`; MF sample timestamps in 100ns units (`sample_duration_in_mf`).
- **Dependencies/integration:** Extends `GstAudioEncoder`; consumes subclass codec-specific type selection; drives `GstMFTransform`.
- **Risks/study notes:** Strict fixed-frame assumption per codec; always copies buffers; timestamp progression uses internal sample counter and may drift if upstream framing assumptions are violated.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfaudioencoder.h`
- **Purpose:** Type/class contract for MF audio encoder subclasses.
- **Important symbols/config:** `GstMFAudioEncoder` state (`transform`, sample timing fields); class virtuals for input/output type selection and src caps setup; `frame_samples`.
- **Dependencies/integration:** Shared by AAC/MP3 encoder implementations.
- **Risks/study notes:** Macro `GST_IS_MF_AUDIO_ENCODER_CLASS` similarly appears to use `klass` typo pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfcapturedshow.cpp`
- **Purpose:** DirectShow-backed capture source object for video devices, including device enumeration, graph construction, sample-grabber callback, and frame delivery to GStreamer.
- **Important symbols/config:** Custom `ISampleGrabber`/`ISampleGrabberCB` interfaces + `IGstMFSampleGrabberCB`; `GstMFCaptureDShowInner` graph state; pin/media-type enumeration to caps; queue-based sample delivery with max queue length 30.
- **Dependencies/integration:** COM/DirectShow (`IFilterGraph`, `IAMStreamConfig`, monikers), GStreamer source-object abstraction and video buffer pools, caps conversion helpers.
- **Risks/study notes:** Heavy work and buffer copies occur under object lock in callback path; dynamic caps-change path appears to fetch pool config from `self->pool` while configuring a new pool (`pool`), which is easy to misuse; relies on legacy `SampleGrabber`/`NullRenderer` availability.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfcapturedshow.h`
- **Purpose:** Declares final `GstMFCaptureDShow` type and constructors/enumeration API.
- **Important symbols/config:** `gst_mf_capture_dshow_new`, `gst_mf_capture_dshow_enumerate`.
- **Dependencies/integration:** Implements one backend for `GstMFSourceObject` on desktop Win32.
- **Risks/study notes:** Interface-only; backend behavior/limitations are in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfcapturewinrt.cpp`
- **Purpose:** WinRT MediaCapture-backed video source object with async frame callback queue and pull-based `fill`.
- **Important symbols/config:** `MediaCaptureWrapper` callbacks (`frame_arrived`, `failed`), per-object thread/main-loop, `GstVecDeque` frame queue, optional `dispatcher` construct-only property.
- **Dependencies/integration:** WinRT COM APIs (`IMediaFrameReference`, `ISoftwareBitmap`, `IMemoryBufferByteAccess`), helper wrapper (`mediacapturewrapper.h`), GStreamer source-object/video frame mapping.
- **Risks/study notes:** Queue has no explicit bounded size (memory growth risk under downstream stall); per-frame software copy path only (no zero-copy); error/flush signaling is lock/cond based and must stay race-safe under callback concurrency.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfcapturewinrt.h`
- **Purpose:** Declares final `GstMFCaptureWinRT` type and constructor/enumeration API.
- **Important symbols/config:** `gst_mf_capture_winrt_new`, `gst_mf_capture_winrt_enumerate`, optional dispatcher argument.
- **Dependencies/integration:** WinRT capture backend for `GstMFSourceObject`.
- **Risks/study notes:** Declaration-only.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfdevice.cpp`
- **Purpose:** Implements `GstMFDevice` and `GstMFDeviceProvider` for Media Foundation camera discovery and hotplug updates.
- **Important symbols/config:** `device-path` construct-only property; provider `probe/start/stop`; platform split between Win32 watcher and WinRT watcher; re-probe diffing via `device.path`.
- **Dependencies/integration:** GStreamer device provider API, `gstmfsourceobject`/`gstmfcapturedshow` enumeration, platform watchers (`gstwin32devicewatcher`, `gstwinrtdevicewatcher`), Win32 DBT notifications.
- **Risks/study notes:** Hotplug handling re-probes all devices each event (potentially expensive); identity matching is case-insensitive path string compare; provider lock/cond used for WinRT initial enumeration completion.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfdevice.h`
- **Purpose:** Declares MF device and device-provider GTypes.
- **Important symbols/config:** `GST_TYPE_MF_DEVICE`, `GST_TYPE_MF_DEVICE_PROVIDER`, final type declarations.
- **Dependencies/integration:** Used by plugin registration code to expose source devices.
- **Risks/study notes:** Header-only API surface.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfh264enc.cpp`
- **Purpose:** H.264 encoder element (`mfh264enc`) with extensive device-capability-driven property surface and dynamic codec option programming.
- **Important symbols/config:** Many properties (`bitrate`, `rc-mode`, `gop-size`, `qp*`, `low-latency`, `ref`, etc.); enum mapping helpers to `CODECAPI_*`; src caps set to byte-stream/au with selected profile; runtime reconfigure via `prop_updated`.
- **Dependencies/integration:** Built atop `GstMFVideoEncoder`; MF codec APIs through `gst_mf_transform_set_codec_api_*`; optional D3D11 awareness reporting.
- **Risks/study notes:** Unsupported codec API calls only warn (silent capability degradation); property changes are mutex-protected but behavior depends on base class reconfigure timing; profile/level selection is constrained by downstream allowed caps and may default to `main`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfh264enc.h`
- **Purpose:** Declares H.264 encoder plugin init.
- **Important symbols/config:** `gst_mf_h264_enc_plugin_init (GstPlugin*, guint rank, GList *d3d11_device)`.
- **Dependencies/integration:** Registration entry for MF video encoder factory.
- **Risks/study notes:** Declaration-only.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfh265enc.cpp`
- **Purpose:** H.265/HEVC encoder element (`mfh265enc`) parallel to H.264 implementation, with capability-gated properties and codec API configuration.
- **Important symbols/config:** RC mode enum (CBR/QVBR), bitrate/GOP/B-frame/QP/ref/latency controls; profile selection from input format (`NV12` -> `main`, `P010_10LE` -> `main-10`); src caps set to byte-stream/au.
- **Dependencies/integration:** `GstMFVideoEncoder` base, MF `CODECAPI_*` setters, device capability metadata from registration.
- **Risks/study notes:** Same warning-only fallback on unsupported options; runtime updates rely on `prop_updated` flag; property docs/comments include H264 label leftovers (maintenance clarity issue).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfh265enc.h`
- **Purpose:** Declares H.265 encoder plugin init.
- **Important symbols/config:** `gst_mf_h265_enc_plugin_init (GstPlugin*, guint rank, GList *d3d11_device)`.
- **Dependencies/integration:** Plugin bootstrap.
- **Risks/study notes:** Declaration-only.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfmp3dec.cpp`
- **Purpose:** Registers/implements `mfmp3dec` (MP3 -> PCM16) using `GstMFAudioDecoder`.
- **Important symbols/config:** MP3 sink caps (MPEG1 Layer III), PCM16 src caps; MF input type with channels/rate from negotiated caps; output type filtered to PCM16.
- **Dependencies/integration:** Same MF transform/audio decoder framework as AAC decoder.
- **Risks/study notes:** Same pattern as AAC decoder where failure after `gst_audio_info_from_caps` does not return immediately; output type selection is strict (16-bit PCM only).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfmp3dec.h`
- **Purpose:** Public init declaration for MP3 decoder plugin.
- **Important symbols/config:** `gst_mf_mp3_dec_plugin_init`.
- **Dependencies/integration:** Plugin registration path.
- **Risks/study notes:** Declaration-only.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfmp3enc.cpp`
- **Purpose:** Registers/implements `mfmp3enc` (PCM16 -> MP3) using `GstMFAudioEncoder` with runtime-discovered capabilities.
- **Important symbols/config:** `bitrate` property with valid values from enumerated MFT rates; output/input type filtering by channels/rate; caps templates built per mono/stereo supported rates; frame size fixed at 1152 samples.
- **Dependencies/integration:** MF transform enumeration/type negotiation, GStreamer audio encoder, helper conversion APIs.
- **Risks/study notes:** Auto bitrate heuristic is coarse (mono 128k, stereo 320k) and may overshoot desired quality/size tradeoff; selects first matching input type; multiple device variants registered with reduced rank for non-default device.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfmp3enc.h`
- **Purpose:** Public init declaration for MP3 encoder plugin.
- **Important symbols/config:** `gst_mf_mp3_enc_plugin_init`.
- **Dependencies/integration:** Plugin bootstrap.
- **Risks/study notes:** Declaration-only.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfplatloader.cpp`
- **Purpose:** Lazy-loads selected `mfplat.dll` symbols into a private vtable and exposes wrapper functions.
- **Important symbols/config:** `gst_mf_plat_load_library`; vtable entries for `MFTEnum2`, `MFCreateDXGIDeviceManager`, `MFCreateVideoSampleAllocatorEx`; one-time init via `g_once_init_enter/leave`.
- **Dependencies/integration:** GLib `GModule`, Windows MF platform DLL, conditionally compiled under `GST_MF_HAVE_D3D11`.
- **Risks/study notes:** Wrappers `g_assert` function pointers are loaded; calling wrappers without successful loader init can abort; when D3D11 is disabled, loader intentionally never marks loaded.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstmfplatloader.h`
- **Purpose:** Declares MF platform dynamic-loader entry and exported wrapper signatures.
- **Important symbols/config:** `gst_mf_plat_load_library`, `GstMFTEnum2`, `GstMFCreateDXGIDeviceManager`, `GstMFCreateVideoSampleAllocatorEx`.
- **Dependencies/integration:** Includes Windows/MF headers and is consumed by MF transform/video code needing these APIs via indirection.
- **Risks/study notes:** API assumes caller performs/validates loader initialization before wrapper use.

