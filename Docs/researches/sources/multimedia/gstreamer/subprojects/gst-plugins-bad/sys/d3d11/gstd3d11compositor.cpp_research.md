# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11compositor.cpp

Source group: `group-024535-030ce2c11365`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11av1dec.cpp`
- **Purpose:** Implements `d3d11av1dec`, a D3D11/DXVA-backed AV1 decoder element (`GstVideoDecoder` + `GstDxvaAV1Decoder` callbacks).
- **Important symbols/configuration:** `gst_d3d11_av1_dec_*` method table wiring; `gst_d3d11_av1_dec_register()` probes AV1 profile support, max resolution, and output formats (`NV12`, optional `P010_10LE`), then dynamically registers per-device element names.
- **Dependencies:** `gstdxvaav1decoder.h`, D3D11 decoder proxy/helpers (`gst_d3d11_decoder_*`), DXGI format capability checks, GStreamer caps/query/event negotiation.
- **Integration role:** Thin adapter between generic DXVA AV1 decode flow and D3D11 resource/device management; plugin registration decides whether AV1 decode is exposed on a given adapter.
- **Risks:** Monochrome format handling is explicitly TODO; capability probing is conservative and may hide partial support; dynamic per-device registration/rank adjustment can affect element selection order.
- **Study notes:** Trace lifecycle: `open/close` -> `configure/new_picture/start/end/output_picture`; then inspect registration-time caps/profile gating for why element may be absent.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11av1dec.h`
- **Purpose:** Public declaration for AV1 decoder registration entrypoint.
- **Important symbols/configuration:** `gst_d3d11_av1_dec_register (GstPlugin*, GstD3D11Device*, guint rank)`.
- **Dependencies:** `gstd3d11decoder.h` types (`GstD3D11Device`).
- **Integration role:** Called by plugin init code to conditionally register AV1 decoder instances per device.
- **Risks:** Minimal header-only surface; behavior risk is entirely in `.cpp`.
- **Study notes:** Use as the bridge to locate where AV1 decode gets added during plugin startup.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11basefilter.cpp`
- **Purpose:** Abstract D3D11-aware `GstBaseTransform` base class for filters.
- **Important symbols/configuration:** `adapter` property; `start/stop` device acquisition; `set_caps` parses `GstVideoInfo` and delegates to subclass `set_info`; `before_transform` can swap device to match incoming D3D11 memory; `transform_meta` keeps simple video-tagged meta passthrough behavior.
- **Dependencies:** GStreamer base transform/video APIs, D3D11 context/device helpers from plugin utils.
- **Integration role:** Shared infrastructure for elements like converters/scalers so subclasses focus on conversion logic, not device/context plumbing.
- **Risks:** Device hot-swap during streaming can trigger reconfigure churn; `get_unit_size()` returns `TRUE` even when caps parsing fails (potential contract mismatch).
- **Study notes:** Understand this file before reviewing any subclass: it defines device ownership, context query handling, and caps update timing.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11basefilter.h`
- **Purpose:** Type/struct definition for `GstD3D11BaseFilter`.
- **Important symbols/configuration:** Instance fields (`device`, `in_info`, `out_info`, `adapter`); class hook `set_info(...)`.
- **Dependencies:** `gstbasetransform`, `gst/video`, `gst/d3d11`, plugin utils.
- **Integration role:** ABI/API contract for all D3D11 base-transform subclasses.
- **Risks:** Subclasses must honor `set_info` expectations and device lifecycle managed in base.
- **Study notes:** Track how subclasses use `in_info/out_info` and override `set_info`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11compositor.cpp`
- **Purpose:** Implements `d3d11compositor`, a GPU compositor based on `GstVideoAggregator`.
- **Important symbols/configuration:**  
  - Pad properties: `xpos/ypos/width/height/alpha/operator/sizing-policy/gamma-mode/primaries-mode`.  
  - Blend presets (`SOURCE`/`OVER`), per-pad `GstD3D11Converter`, per-pad blend state.  
  - Element properties: `adapter`, `background` (`checker/black/white/transparent`), `ignore-inactive-pads`.  
  - Caps templates support D3D11 and system memory paths.
- **Dependencies:** `GstVideoAggregator`, `GstChildProxy`, D3D11 shaders/state objects, D3D11 buffer pools/allocation params, converter API.
- **Integration role:** Multi-input compositor with per-pad color/gamma/placement/blend control; handles both all-GPU flow and fallback copy to system-memory output.
- **Risks:** Complex runtime device-switching logic (`create_output_buffer`) can force reconfigure/latency; background color conversion relies on format-specific paths with asserts on unsupported cases; lock-sensitive path in aggregation and converter setup.
- **Study notes:** Follow sequence `negotiated_src_caps` -> allocation decisions -> `aggregate_frames`; then inspect per-pad `*_updated` flags to understand when converter/blend resources are rebuilt.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11compositor.h`
- **Purpose:** Declares final types for compositor element and compositor pad.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE` for `GstD3D11CompositorPad` and `GstD3D11Compositor`.
- **Dependencies:** GStreamer core/video aggregator + D3D11 headers.
- **Integration role:** Public type surface used by plugin registration and pad template gtype binding.
- **Risks:** None beyond implementation behavior.
- **Study notes:** Pair with `.cpp` for property and pad-class semantics.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11convert.cpp`
- **Purpose:** Core implementation for D3D11 conversion family: `d3d11convert`, `d3d11colorconvert`, `d3d11scale`.
- **Important symbols/configuration:**  
  - `GstD3D11BaseConvert` state tracks converter, DAR/border math, orientation, gamma/primaries, alpha mode, sampling method, transform params (`fov/rotation/scale/ortho`), and MSAA resources.  
  - Caps negotiation utilities: format stripping/rangifying, format scoring, PAR/DAR-aware fixate.  
  - Allocation logic picks D3D11 pools and bind flags via `CheckFormatSupport`.  
  - Fast path: passthrough/crop-copy when conversion not needed; full path uses `gst_d3d11_converter_convert_buffer_unlocked`, optional MSAA resolve.
  - Runtime property updates trigger renegotiation/reconfigure.
- **Dependencies:** `GstD3D11BaseFilter`, D3D11 converter/buffer pool/allocation APIs, video orientation/tag APIs, D3D11 resource copy/resolve operations.
- **Integration role:** Shared engine powering three user-facing elements with different caps/property surfaces (general convert vs color-only vs scale-only).
- **Risks:** Negotiation logic is intricate (PAR/DAR/orientation/crop/meta interplay); same-caps optimization and crop-meta fallback must stay consistent; multi-plane copy path is format-branch-heavy and easy to regress.
- **Study notes:** Best reading path: `set_info()` (configuration decisions) -> `need_convert/generate_output/transform()` (runtime path) -> element-specific class init/property wiring.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11convert.h`
- **Purpose:** Type declarations for base convert class and concrete convert/colorconvert/scale elements.
- **Important symbols/configuration:** `GstD3D11BaseConvertClass` (inherits `GstD3D11BaseFilterClass`), final type declarations for `GstD3D11Convert`, `GstD3D11ColorConvert`, `GstD3D11Scale`.
- **Dependencies:** GStreamer core + `gstd3d11basefilter.h`.
- **Integration role:** Shared public header linking plugin-facing types to the implementation in `gstd3d11convert.cpp`.
- **Risks:** Legacy macro-style type helpers and newer `G_DECLARE_FINAL_TYPE` coexist; maintainers must keep naming/type macros aligned.
- **Study notes:** Use this header to map class hierarchy before diving into property/caps differences across the three concrete elements.

