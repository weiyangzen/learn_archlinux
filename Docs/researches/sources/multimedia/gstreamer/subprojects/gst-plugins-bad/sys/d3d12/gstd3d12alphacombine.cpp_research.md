# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12alphacombine.cpp

Source group: `group-024540-0613f29da1dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12alphacombine.cpp`
- **Purpose:** Implements `d3d12alphacombine`, a `GstAggregator` that merges a main YUV stream (`NV12`/`P010_10LE`) and optional alpha stream into `AV12`/`A420_10LE`.
- **Important symbols/config:** `CopyParams` constant buffer; `CombineContext` (root signatures, PSOs, command list/pools/fence); `GstD3D12AlphaCombinePrivate` (caps/info, output pools, dispatch dims, timeout); property `adapter-luid`; two sink pads (`sink`, `alpha`) plus one src pad.
- **Dependencies:** GStreamer aggregator/video APIs, `gst/d3d12` memory/pool/fence APIs, D3D12 compute pipeline setup, shader blobs via `gst_d3d_plugin_shader_get_cs_blob`.
- **Integration role:** Internal helper for alpha-capable decoder bins (e.g. VP9 alpha path), handling negotiation, buffer allocation proposals, and per-frame GPU alpha packing.
- **Risks:** Heavy fence/lifetime management; manual `GstVideoMeta` plane extension in NV12 path is brittle if assumptions change; caps mismatch between main/alpha relies on shader path rather than strict validation; timeout-based segment position updates may drift when upstream stalls.
- **Study notes:** Trace flow `start -> negotiate -> aggregate -> convert_nv12/convert_p010`; output format derives solely from main input format; missing alpha can trigger fill-alpha behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12alphacombine.h`
- **Purpose:** Public type declaration for final `GstD3D12AlphaCombine`.
- **Important symbols/config:** `GST_TYPE_D3D12_ALPHA_COMBINE`, `G_DECLARE_FINAL_TYPE(..., GstAggregator)`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstaggregator.h`.
- **Integration role:** Minimal ABI header used by plugin registration/instantiation code.
- **Risks:** None beyond standard GObject type exposure.
- **Study notes:** No properties or methods declared here; behavior lives entirely in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12av1dec.cpp`
- **Purpose:** D3D12 AV1 decoder element implementation (`d3d12av1dec`) as a DXVA AV1 subclass.
- **Important symbols/config:** `GST_D3D12_DECODER_DEFINE_TYPE_FULL`; class vfunc wiring for `GstVideoDecoder` and `GstDxvaAV1Decoder`; registration helper `gst_d3d12_av1_dec_register`.
- **Dependencies:** `gstd3d12decoder` proxy helpers and `gst/dxva/gstdxvaav1decoder.h`.
- **Integration role:** Thin adapter layer delegating almost all decode lifecycle and picture operations to shared `gst_d3d12_decoder_*` backend.
- **Risks:** Limited local logic means issues likely originate in shared decoder backend; dynamic type naming/rank adjustments for multi-device registration can affect feature selection order.
- **Study notes:** Good file to map callback surface area; nearly every method is delegation glue.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12av1dec.h`
- **Purpose:** Declares AV1 decoder registration entry point.
- **Important symbols/config:** `gst_d3d12_av1_dec_register(plugin, device, video_device, rank, d3d11_interop)`.
- **Dependencies:** `gstd3d12decoder.h` types.
- **Integration role:** Called during plugin init to register per-device AV1 decoder factories.
- **Risks:** None in header itself.
- **Study notes:** Registration-time capability probing is implemented in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12basefilter.cpp`
- **Purpose:** Abstract base class for D3D12 video filters on top of `GstBaseTransform`.
- **Important symbols/config:** `GstD3D12BaseFilterPrivate` (`device`, `adapter`, recursive mutex); property `adapter`; subclass hooks `set_info`, `propose_allocation`, `decide_allocation`; default allocation helpers.
- **Dependencies:** GStreamer transform/query/allocation APIs plus `gst/d3d12` device/context/pool/allocation parameter APIs.
- **Integration role:** Centralizes device acquisition/context handling, caps-to-info flow, allocation policy, and metadata passthrough behavior for derived D3D12 filters.
- **Risks:** Mid-stream device replacement in `before_transform` can be disruptive if subclasses keep stale GPU resources; allocation defaults depend on correct format capability probing.
- **Study notes:** This is the contract file for many derived elements; understand its lock boundaries and default allocation flags first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12basefilter.h`
- **Purpose:** Defines abstract `GstD3D12BaseFilter` class layout and subclass virtual methods.
- **Important symbols/config:** Struct fields `in_info/out_info`; vfuncs `set_info`, `propose_allocation`, `decide_allocation`; getter `gst_d3d12_base_filter_get_device`.
- **Dependencies:** `gstbasetransform`, `gst/video`, `gst/d3d12`.
- **Integration role:** Shared API surface for D3D12 transform subclasses.
- **Risks:** Subclasses must respect device ownership/lifetime and vfunc contract expectations.
- **Study notes:** Header clarifies which extension points are intended versus inherited base-transform overrides.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12compositor.cpp`
- **Purpose:** Implements `d3d12compositor`, a multi-input `GstVideoAggregator` doing GPU compositing with per-pad placement, scaling policy, alpha, and blend operator control.
- **Important symbols/config:** Pad enums/properties (`xpos/ypos/width/height/alpha/operator/sizing-policy`); element properties (`adapter/background/ignore-inactive-pads/async-depth`); `PadContext` and `BackgroundRender`; async prep via `std::future`; background modes checker/black/white/transparent.
- **Dependencies:** `gst/videoaggregator`, D3D12 command infrastructure, `gst_d3d12_converter`, shader blobs (`gstd3dshader`), color conversion helpers for clear color computation.
- **Integration role:** GPU compositor core in D3D12 pipeline, with fallback path when downstream does not negotiate D3D12 memory and runtime device switching based on incoming buffer devices.
- **Risks:** Concurrency complexity (async per-pad command prep + shared state); fence queue/backpressure tuning via `async-depth`; dynamic device switch returns `NEED_DATA` and forces renegotiation (pipeline jitter risk); many color format branches for background clear correctness.
- **Study notes:** Key flow is `negotiated_src_caps -> create_output_buffer -> draw_background -> aggregate_frames`; pad setup logic (`setup_converter`, `get_output_size`, obscured checks) drives most behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12compositor.h`
- **Purpose:** Type declarations for compositor pad and compositor element.
- **Important symbols/config:** `GstD3D12CompositorPad` (final `GstVideoAggregatorPad`), `GstD3D12Compositor` (final `GstVideoAggregator`).
- **Dependencies:** GStreamer video aggregator and D3D12 headers.
- **Integration role:** Public type boundary for pad properties and element construction.
- **Risks:** None in declaration-only header.
- **Study notes:** Actual pad property semantics are implemented in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12convert.cpp`
- **Purpose:** Implements D3D12 conversion family: base conversion engine plus concrete `d3d12convert`, `d3d12colorconvert`, and `d3d12scale`.
- **Important symbols/config:** `ConvertContext`; `GstD3D12BaseConvertPrivate` state (borders, orientation, gamma/primaries, color-balance, mip-levels, async-depth); caps transform/fixation helpers; format scoring (`score_value`) for best conversion target; per-element property sets.
- **Dependencies:** `GstD3D12BaseFilter`, `gst_d3d12_converter`, D3D12 command/fence APIs, video orientation tag handling, `GstColorBalance` interface.
- **Integration role:** Core GPU resize/colorspace/rotation/crop pipeline building block; specialized subclasses narrow behavior (color-only vs scale-only vs full convert).
- **Risks:** Caps fixate math is intricate and sensitive to PAR/DAR edge cases; crop-meta passthrough rules are subtle; async in-flight queue can grow unbounded when `async-depth=0`; property changes during PLAYING trigger renegotiation and converter reconfiguration paths.
- **Study notes:** Start with `set_info`, `transform_caps/fixate_caps`, and `transform`; subclass differences are mainly property exposure and caps policy, not command execution core.

