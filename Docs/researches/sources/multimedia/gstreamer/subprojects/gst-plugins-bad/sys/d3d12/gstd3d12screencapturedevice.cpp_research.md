# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12screencapturedevice.cpp

Source group: `group-024544-5fc0229a4e94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12mpeg2dec.cpp`
- **Purpose:** Implements `d3d12mpeg2dec`, a D3D12-backed MPEG-2 decoder element built on top of DXVA MPEG-2 decoder base class.
- **Important symbols/config:**
  - `GST_D3D12_DECODER_DEFINE_TYPE_FULL(...)` defines the GObject/GStreamer type wiring.
  - Class vfunc hookups bridge `GstVideoDecoder` + `GstDxvaMpeg2Decoder` callbacks to shared helper object `self->decoder`.
  - `gst_d3d12_mpeg2_dec_register(...)` probes hardware support (`GST_DXVA_CODEC_MPEG2`), dynamically registers per-device type/feature names, adjusts rank for secondary devices, and may hide duplicate-device docs.
- **Dependencies:** `gstd3d12decoder` helper API, `gst/dxva/gstdxvampeg2decoder.h`, D3D12 device/video-device handles.
- **Integration role:** Thin adapter layer that delegates almost all codec/session/allocation/query/picture operations to common D3D12 decoder utilities while preserving DXVA MPEG-2 parser/DPB flow.
- **Risks:**
  - Registration name/rank logic is subtle; multi-device behavior can be confusing in plugin selection.
  - Typo in author string (`centricualr.com`) indicates minor metadata hygiene issue.
- **Study notes:** Compare with other `gstd3d12*dec.cpp` codec wrappers (H264/H265/VP9/AV1) to understand shared delegation pattern and feature probing consistency.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12mpeg2dec.h`
- **Purpose:** Public declaration for MPEG-2 D3D12 decoder registration function.
- **Important symbols/config:** `gst_d3d12_mpeg2_dec_register(...)` takes plugin, D3D12 device, `ID3D12VideoDevice`, rank, and d3d11 interop flag.
- **Dependencies:** `gstd3d12decoder.h` for shared decoder class data/types.
- **Integration role:** Entry point used by plugin init path to expose element only when feature support exists.
- **Risks:** Minimal; main correctness sits in `.cpp`.
- **Study notes:** Track where this register function is called in plugin init to see actual rank/device enumeration policy.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12overlayblender.cpp`
- **Purpose:** GPU overlay compositor helper that blends `GstVideoOverlayCompositionMeta` rectangles into D3D12 render targets.
- **Important symbols/config:**
  - `GstD3D12OverlayRect` miniobject caches per-rectangle GPU resources (texture/staging/SRV/vertex buffer).
  - `GstD3D12OverlayBlenderPrivate` owns root signature, PSOs (normal + premul), index buffer, descriptor/allocator pools, rectangle cache.
  - Upload path extracts ARGB overlay pixels, builds texture and quad vertices in NDC, creates per-rect SRV.
  - Shader setup selects pixel shader variants, including BGRA→VUYA conversion by color range.
- **Dependencies:** D3D12 (`d3dx12`, command list, PSO), GStreamer overlay meta APIs, `gstd3dshader` plugin shader blobs, d3d12 helper pools/fence notifications.
- **Integration role:** Reused by elements/sinks that need in-GPU overlay blending (`overlaycompositor`, `swapchainsink`).
- **Risks:**
  - Possible premultiplied-alpha PSO selection inversion in execute path (`premul_alpha` chooses non-premul PSO and vice versa).
  - Cache key uses raw `GstVideoOverlayRectangle*`; lifetime/canonical identity assumptions must hold.
  - Frequent per-rect resource creation can be expensive with highly dynamic overlays.
- **Study notes:** Validate alpha blend correctness with premul/non-premul test overlays; inspect shader enums used by `GST_D3D_PLUGIN_PS_SAMPLE*_PREMUL`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12overlayblender.h`
- **Purpose:** Declares `GstD3D12OverlayBlender` API.
- **Important symbols/config:** `new`, `upload`, `update_viewport`, `draw`, and `gst_d3d12_overlay_rect_get_type`.
- **Dependencies:** Core/video + `gst/d3d12`.
- **Integration role:** Internal utility interface consumed by multiple D3D12 elements.
- **Risks:** API is low-level; caller must provide correct fence/command-list lifecycle.
- **Study notes:** Follow call sequencing: `upload` per input buffer metadata update, then `draw` during command recording.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12overlaycompositor.cpp`
- **Purpose:** `d3d12overlaycompositor` element; blends overlay metadata into frames when downstream cannot/will-not handle overlay meta directly.
- **Important symbols/config:**
  - Blend modes: passthrough, direct blend in-place, or convert→blend→convert back.
  - Caps transform/fixation explicitly adds/removes `GST_CAPS_FEATURE_META_GST_VIDEO_OVERLAY_COMPOSITION` and prefers overlay-capable negotiation.
  - `OverlayBlendCtx` carries blender, optional pre/post converters, blend pool, command list/allocator, fence tracking.
- **Dependencies:** `GstD3D12BaseFilter`, `GstD3D12OverlayBlender`, `GstD3D12Converter`, D3D12 command submission/fencing.
- **Integration role:** Bridge element between producers of overlay metadata and consumers lacking overlay meta handling, while staying on D3D12 memory.
- **Risks:**
  - Complex fallback path when in-place writable mapping fails; relies on copy/caps metadata correctness.
  - Manual meta removal (`foreach_meta`) assumes overlays are fully consumed after blend.
- **Study notes:** Test all three modes with mixed formats (RGBA/VUYA/YUV high bit depth) and downstream meta support toggles.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12overlaycompositor.h`
- **Purpose:** Type declaration for `GstD3D12OverlayCompositor`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GstD3D12BaseFilter)`.
- **Dependencies:** `gstd3d12basefilter.h`.
- **Integration role:** Plugin type exposure only.
- **Risks:** None beyond implementation.
- **Study notes:** Pair with plugin registration file to see factory rank/category.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12pluginutils.cpp`
- **Purpose:** Shared utility functions/enums for D3D12 plugin components.
- **Important symbols/config:**
  - Enum registrations: `GstD3D12SamplingMethod`, `GstD3D12MSAAMode`.
  - Mapping helper `gst_d3d12_sampling_method_to_native`.
  - `gst_d3d12_need_transform` checks rotation/scale significance.
  - `gst_d3d12_is_windows_10_or_greater`.
  - `gst_d3d12_calculate_sample_desc_for_msaa` probes quality levels and gracefully degrades sample count.
- **Dependencies:** DirectXMath, D3D12 feature checks, GLib/GStreamer type system.
- **Integration role:** Central cross-element helpers (used notably by swapchain sink and others).
- **Risks:** MSAA downgrade logic may silently reduce requested quality; callers should log actual count/quality (some already do).
- **Study notes:** Reuse this utility instead of duplicating sampler/MSAA probing in new D3D12 elements.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12pluginutils.h`
- **Purpose:** Public/internal declarations for plugin utility enums and helpers.
- **Important symbols/config:** sampling/MSAA enums, transform check, Windows version check, MSAA sample-desc calculator.
- **Dependencies:** `gst/d3d12` public + private headers.
- **Integration role:** Common include for D3D12 plugin modules needing shared enum/property types.
- **Risks:** Depends on private header (`gstd3d12-private.h`), so ABI expectations are plugin-internal.
- **Study notes:** Ensure external-facing plugin APIs mark these types appropriately (`gst_type_mark_as_plugin_api` done by users).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12remap.cpp`
- **Purpose:** `d3d12remap` element; remaps sampling UV coordinates via LUT resource during GPU conversion.
- **Important symbols/config:**
  - Property `uv-remap` accepts `ID3D12Resource*` LUT; valid formats documented as `R8G8B8A8_UNORM` / `R16G16B16A16_UNORM`.
  - `gst_d3d12_remap_set_remap_resource` validates adapter LUID matches active converter device.
  - Uses `GstD3D12Converter` in transform path with explicit command allocator/list and fence notifications.
  - Drops crop meta in `transform_meta`.
- **Dependencies:** `GstD3D12BaseFilter`, converter, command queue/allocator pools, plugin utils enum API exposure.
- **Integration role:** Specialized GPU filter for lens/distortion/UV warp style remap in D3D12 pipelines.
- **Risks:**
  - Property is raw pointer with no ownership transfer semantics; caller lifetime/thread-safety matters.
  - `set_info` constructs `RemapContext` manually; mismatch vs declared constructor in snippet suggests code drift risk (needs full-file compile context).
- **Study notes:** Verify expected LUT channel semantics in converter implementation (`R/G` mapping docs say “R->U, G->U”, likely one should be V).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12remap.h`
- **Purpose:** Type declaration for `GstD3D12Remap`.
- **Important symbols/config:** Final type over `GstD3D12BaseFilter`.
- **Dependencies:** base filter header.
- **Integration role:** Element type export.
- **Risks:** None in header.
- **Study notes:** Inspect plugin registration/default rank to understand how readily it appears in autoplugging.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12screencapture.cpp`
- **Purpose:** Abstract capture backend interface + monitor lookup helpers for D3D12 screen capture.
- **Important symbols/config:**
  - Virtual wrappers: `prepare`, `get_size`, optional `get_format`, `unlock`, `unlock_stop`.
  - Helper functions to find monitor/adapter/output: by `HMONITOR`, primary monitor, or Nth monitor.
- **Dependencies:** DXGI factory/adapter/output enumeration, Win32 monitor APIs.
- **Integration role:** Common superclass for concrete DXGI duplication and WGC capture backends.
- **Risks:** Monitor discovery loops rely on DXGI enumeration order; external behavior can vary across systems.
- **Study notes:** Compare return/error handling conventions with derived classes to interpret flow codes (`EXPECTED_ERROR`, `SIZE_CHANGED`, etc.).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12screencapture.h`
- **Purpose:** Declares abstract `GstD3D12ScreenCapture` type, virtual methods, custom flow codes, crop struct, and monitor helper APIs.
- **Important symbols/config:** custom flow constants map to `GST_FLOW_CUSTOM_*`; vfunc table includes prepare/size/format/unlock methods.
- **Dependencies:** GStreamer object/video and D3D12 headers; Win32/DXGI types in signatures.
- **Integration role:** Contract used by `d3d12screencapturesrc` and backend implementations.
- **Risks:** Macro-based type declarations (not `G_DECLARE_*`) increase manual maintenance burden.
- **Study notes:** Keep flow-code meanings aligned between caller (`screencapturesrc`) and backend implementations.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12screencapturedevice.cpp`
- **Purpose:** Implements monitor device objects + device provider for discoverable `d3d12screencapturesrc` capture targets.
- **Important symbols/config:**
  - `GstD3D12ScreenCaptureDevice` exposes `monitor-handle` and creates source element with it.
  - Provider probes adapters/outputs, builds rich device properties (monitor path, primary flag, output technology, coordinates, adapter LUID).
  - `MonitorNotificationManager` background thread listens for `WM_DISPLAYCHANGE` and triggers provider updates.
  - Update logic computes add/remove/changed devices (matching by device-path for “changed” events).
- **Dependencies:** DXGI, DisplayConfig APIs, Win32 window/message loop, GStreamer device provider APIs.
- **Integration role:** Enables dynamic device enumeration in `gst-device-monitor` and app device selection workflows.
- **Risks:**
  - Hidden message-only window thread has lifecycle complexity; no explicit thread shutdown path shown.
  - Uses deprecated `wstring_convert/codecvt` (toolchain warnings/future portability issues).
- **Study notes:** Validate hotplug/remove behavior under multi-monitor reconfiguration and docking scenarios.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12screencapturedevice.h`
- **Purpose:** Type declarations for screen-capture `GstDevice` and `GstDeviceProvider`.
- **Important symbols/config:** two `G_DECLARE_FINAL_TYPE` macros.
- **Dependencies:** GStreamer core + D3D12 headers.
- **Integration role:** Header surface for plugin registration and cross-file type checks.
- **Risks:** None significant.
- **Study notes:** Pair with plugin init for provider registration class name/rank.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12screencapturesrc.cpp`
- **Purpose:** `d3d12screencapturesrc` live source element capturing desktop/window via DXGI or WGC into D3D12 (or sysmem fallback).
- **Important symbols/config:**
  - Rich property set: monitor/window selection, crop, cursor, border (WGC), capture API, adapter, window capture mode, HDR tonemap.
  - Negotiation/allocation adapts to downstream memory features; can maintain internal D3D12 pool even when outputting sysmem.
  - Start path selects monitor, chooses backend, creates/obtains device, prepares capture, does fallback DXGI→WGC on unsupported.
  - Create path has distinct timing/capture loops for WGC and DXGI; timestamps via clock/frame-number scheduling.
  - Handles renegotiation on size/crop changes and tracks latency message.
- **Dependencies:** base src, DXGI backend, optional WGC backend (`HAVE_WGC`), d3d12 context helpers, buffer pools/frame mapping.
- **Integration role:** Primary capture source for D3D12 pipelines and screen-recording use cases.
- **Risks:**
  - Concurrency complexity (`recursive_mutex` + `flush_lock` + clock unscheduling).
  - Retry loops for expected/unsupported errors need careful bounds (has hardcoded retry counter for DXGI unsupported).
  - Runtime property mutations for active capture backend are conditional and backend-specific.
- **Study notes:** Exercise matrix: DXGI/WGC, monitor/window capture, D3D12 vs sysmem downstream, dynamic crop/resize, HDR tonemap behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12screencapturesrc.h`
- **Purpose:** Type declaration for screen capture source element.
- **Important symbols/config:** final type deriving from `GstBaseSrc`.
- **Dependencies:** gst/video/base/d3d12 includes.
- **Integration role:** Public type exposure for element implementation.
- **Risks:** None.
- **Study notes:** Main behavior is entirely in `.cpp`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12swapchainsink.cpp`
- **Purpose:** `d3d12swapchainsink` video sink rendering into composition swapchain (`CreateSwapChainForComposition`) for DirectComposition/WinUI/UWP scenarios.
- **Important symbols/config:**
  - Properties: adapter, aspect ratio, swapchain size, border color, sampling method, MSAA, color-balance controls, max mip levels.
  - Signals/actions: `resize`, `uv-remap`, `redraw`, `last-rendered-sample`.
  - Internal pipeline: upload/convert (`GstD3D12Converter`) → optional UV remap → overlay blend (`GstD3D12OverlayBlender`) → optional MSAA resolve → present.
  - Maintains cached buffer and can redraw without new frame.
  - Color-balance integrates `GstColorBalance` interface and triggers runtime converter updates.
- **Dependencies:** D3D12/DXGI swapchain + command queue/alloc pools, converter, overlay blender, plugin utils (sampling/MSAA), overlay meta and crop meta.
- **Integration role:** Presentation sink for app-managed composition surfaces, plus advanced rendering controls (remap, borders, MSAA, last-frame extraction).
- **Risks:**
  - Heavy statefulness; many mutable paths (caps updates, auto-resize, redraw, remap vectors).
  - Potential bug in remap viewport clamp: `hi = bb - hi` likely intended `bb - yi`.
  - Potential typo in color balance set path: CONTRAST branch passes `"BRIGHTNESS"` label to update helper.
  - Resource-state transitions and fence ordering are complex; regression risk under MSAA/remap combinations.
- **Study notes:** Prioritize tests for resize+present, remap viewport mapping, overlay + MSAA resolve, and `last-rendered-sample` correctness with/without borders.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12swapchainsink.h`
- **Purpose:** Type declaration for swapchain sink.
- **Important symbols/config:** final type over `GstVideoSink`.
- **Dependencies:** gst/video and gst/d3d12.
- **Integration role:** Header surface for plugin/user code that instantiates and signals the sink.
- **Risks:** None in header.
- **Study notes:** Signal APIs are declared in class init (not header); check docs/introspection output for app integration.

