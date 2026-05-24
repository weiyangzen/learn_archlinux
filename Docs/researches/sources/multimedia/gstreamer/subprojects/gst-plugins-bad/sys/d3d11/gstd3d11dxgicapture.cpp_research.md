# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11dxgicapture.cpp

Source group: `group-024536-25729e8e686f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11decoder.cpp`
- **Purpose:** Core reusable Direct3D11/DXVA decode engine used by codec-specific decoder elements (H264/H265/VP8/VP9/MPEG2/AV1 wrappers).
- **Important symbols/config:** codec-profile GUID tables; `GstD3D11Decoder` state struct; `IGstD3D11DecoderViewData` (private texture view index tagging for array textures); lifecycle (`configure/open/reset/dispose`); decode submit path (`begin_frame/get_decoder_buffer/submit/end_frame`); output policy (`can_direct_render`, crop/copy fallback, staging texture); capability helpers (`*_supports_format`, `*_supports_resolution`, legacy GPU detection); proxy class helpers for element registration.
- **Dependencies:** GStreamer video/codec/D3D11/DXVA APIs; D3D11 video interfaces (`ID3D11VideoDevice/Context/Decoder`); WinMM timer APIs (NVIDIA retry timing workaround).
- **Integration role:** Shared backend used by per-codec elements via proxy functions and class-data helpers; bridges DXVA bitstream args to D3D11 decoder buffers and downstream allocation negotiation.
- **Risks:** several vendor/driver heuristics (alignment, direct-render disable, high-precision timer); 20s retry loop on `E_PENDING`; crop/copy path assumes 4:2:0 layout; interlaced-alternate handling marked FIXME; array-of-texture view-id reuse (0..126) needs careful pool behavior.
- **Study notes:** follow end-to-end sequence: `configure -> negotiate/open -> decide_allocation -> new_picture/start/end_picture -> output_picture`; understand pool sizing (`dpb + downstream_min_buffers`) and when zero-copy is intentionally disabled.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11decoder.h`
- **Purpose:** Public interface and glue macros for D3D11 decoder wrappers.
- **Important symbols/config:** `GstD3D11DecoderSubClassData`; `GST_D3D11_DECODER_DEFINE_TYPE(_FULL)` macro (boilerplate for codec elements); exported API for configure/decode/output/negotiate/allocation/profile checks/proxy open/class init.
- **Dependencies:** GStreamer core/video, D3D11, `gstcodecpicture`, DXVA headers.
- **Integration role:** Contract between generic decoder core and codec-specific element implementations.
- **Risks:** macro-heavy pattern can hide control flow and make debugging/signature drift harder.
- **Study notes:** map each macro-declared callback to corresponding proxy/core function in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11deinterlace.cpp`
- **Purpose:** Hardware deinterlacing via `ID3D11VideoProcessor`; provides both per-device transform element and a wrapper bin (`d3d11deinterlace`).
- **Important symbols/config:** method flags enum (`blend/bob/adaptive/mocomp`); class/device caps (`supported_methods`, past/future refs); runtime state queues (`past_frame_queue`, `future_frame_queue`, `to_process`); `update_method`; caps transform/fixate for framerate/interlace changes; fallback input/output D3D11 pools; frame processing path (`submit_input_buffer -> generate_output -> transform(VideoProcessorBlt)`); drain-on-events; dynamic registration per adapter plus wrapper bin chain (`upload -> colorconvert -> deinterlace -> colorconvert -> download`).
- **Dependencies:** `GstBaseTransform`; D3D11 video processor APIs; D3D11 memory/pools; internal D3D11 utility elements.
- **Integration role:** Converts interlaced decoded D3D11 frames to progressive output; bin broadens usability across memory types/formats.
- **Risks:** timestamp/duration reconstruction for bob/adaptive can be imperfect on irregular input timing; hardcoded max reference queue (`MAX_NUM_REFERENCES=2`); inverse-telecine not implemented; runtime device-switch path is complex; several FIXME notes around policy.
- **Study notes:** key conceptual split is method-driven output rate (blend half-rate vs others two outputs/input) and reference-frame queue management.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11deinterlace.h`
- **Purpose:** Minimal registration API for deinterlace plugin types.
- **Important symbols/config:** `gst_d3d11_deinterlace_register(plugin, device, rank)`.
- **Dependencies:** GStreamer core + D3D11 device type.
- **Integration role:** Called during plugin init per device/adapter.
- **Risks:** none beyond registration-time capability probing in implementation.
- **Study notes:** behavior is almost entirely in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11download.cpp`
- **Purpose:** Downloader filter: copies D3D11 textures to system-memory video buffers (or passes through when not needed).
- **Important symbols/config:** symmetric sink/src caps (D3D11 + system memory, optional overlay meta); `transform_caps` feature switching helper `_set_caps_features`; allocation proposal/decision (chooses D3D11 or system pool); `transform` via `gst_d3d11_buffer_copy_into`.
- **Dependencies:** `GstD3D11BaseFilter`, `GstBaseTransform`, D3D11 buffer pool APIs.
- **Integration role:** Memory-domain bridge commonly used before non-D3D11 elements/encoders.
- **Risks:** copy cost can be significant; effectiveness depends on negotiation landing on desired memory feature.
- **Study notes:** negotiation logic is straightforward; most behavior is pool/memory-feature driven.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11download.h`
- **Purpose:** Type declaration for `GstD3D11Download`.
- **Important symbols/config:** `GST_TYPE_D3D11_DOWNLOAD`, final type deriving from `GstD3D11BaseFilter`.
- **Dependencies:** `gstd3d11basefilter.h`.
- **Integration role:** public type exposure for plugin registration/use.
- **Risks:** none.
- **Study notes:** implementation details live in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11dxgicapture.cpp`
- **Purpose:** DXGI Desktop Duplication capture backend with dirty/move-rect processing and optional mouse cursor compositing.
- **Important symbols/config:** global weak-ref list (`dupl_list`) to reuse one duplication object per monitor; `gst_d3d11_dxgi_capture_return_from_hr` expected-error mapping; `PTR_INFO`; `D3D11DesktopDupObject` (`Init`, `Capture`, `CopyToTexture`, `DrawMouse`, metadata/move/dirty processing, shader setup); `GstD3D11DxgiCapture` object lifecycle and screen-capture vfuncs (`prepare/get_size/do_capture`).
- **Dependencies:** DXGI/D3D11 COM interfaces, keyed mutex shared textures, Win32 monitor/desktop APIs, DirectXMath, GStreamer screen capture base utilities.
- **Integration role:** Supplies GPU-side frame acquisition for D3D11 screen capture elements, including cross-device sharing on same adapter LUID.
- **Risks:** Desktop Duplication API has strict session/adapter limits and many transitional failures; synchronization complexity with keyed mutex and dual device locks; per-frame mouse-shape processing and dynamic resource creation can be expensive; `DuplicateOutput1` TODO indicates potential format-conversion limitations.
- **Study notes:** processing pipeline is `AcquireNextFrame -> parse metadata -> apply move rects -> redraw dirty rects -> copy shared texture -> optional cursor draw`; many failures are intentionally mapped as recoverable/expected.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11dxgicapture.h`
- **Purpose:** Public type/new-constructor for DXGI capture object.
- **Important symbols/config:** `GstD3D11DxgiCapture` final type; `gst_d3d11_dxgi_capture_new(device, monitor_handle)`.
- **Dependencies:** D3D11 + `gstd3d11screencapture.h`.
- **Integration role:** factory entry point used by higher-level screen-capture elements.
- **Risks:** none in header; constraints enforced in implementation (adapter/monitor matching).
- **Study notes:** constructor-level reuse semantics are implemented in `.cpp` global list.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11h264dec.cpp`
- **Purpose:** H.264-specific decoder element wrapping the generic D3D11 decoder core and `GstDxvaH264Decoder` base.
- **Important symbols/config:** `GST_D3D11_DECODER_DEFINE_TYPE_FULL` usage; class init wiring of `GstVideoDecoder` and DXVA callbacks to generic proxy/core; context handling by adapter LUID; registration function probes profile/format/resolution then registers per-device element names/ranks.
- **Dependencies:** `gstd3d11decoder` core + `gst/dxva/gstdxvah264decoder.h`.
- **Integration role:** Concrete plugin (`d3d11h264dec` and device-specific variants) exposed to pipelines.
- **Risks:** capability probing for legacy devices intentionally conservative; registration depends on runtime profile/format support checks.
- **Study notes:** file is mostly delegation glue; core decode logic is in `gstd3d11decoder.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11h264dec.h`
- **Purpose:** H.264 decoder registration declaration.
- **Important symbols/config:** `gst_d3d11_h264_dec_register(plugin, device, rank, legacy)`.
- **Dependencies:** `gstd3d11decoder.h`.
- **Integration role:** plugin init hook for per-device H.264 decoder registration.
- **Risks:** none in header.
- **Study notes:** registration policy and probing logic are in `.cpp`.

