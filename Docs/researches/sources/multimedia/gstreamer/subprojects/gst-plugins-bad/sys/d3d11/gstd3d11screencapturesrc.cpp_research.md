# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapturesrc.cpp

Source group: `group-024538-9ba31bfa1623`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapturesrc.cpp`

- **Purpose:** Implements `d3d11screencapturesrc`, a live `GstBaseSrc` that captures desktop/window frames via DXGI Desktop Duplication or Windows Graphics Capture (WGC), outputs BGRA (D3D11 or system memory).
- **Important symbols/configuration:**
  - Properties: `monitor-index`, `monitor-handle`, `window-handle`, `capture-api`, crop fields, `show-cursor`, `show-border`, `adapter`, `window-capture-mode`.
  - Conditional APIs under `HAVE_WINRT_CAPTURE` (WGC + window capture mode enum registration).
  - Uses `template_caps` with D3D11 and non-D3D11 BGRA.
  - Internal timing: frame pacing via element clock and `last_frame_no`; latency tracked and posted with `GST_MESSAGE_LATENCY`.
- **Dependencies:** `gstd3d11dxgicapture.h`, optional `gstd3d11winrtcapture.h`, D3D11 shader helpers (`gst_d3d11_get_vertex_shader_coord`, `gst_d3d11_get_pixel_shader_sample`), Gst D3D11 buffer pools/alloc params.
- **Integration role:** Source endpoint for capture pipelines; negotiates D3D11 zero-copy when possible, otherwise captures to D3D11 then copies into system-memory output.
- **Risks:**
  - Retry loop for unsupported capture errors can spin (`unsupported_retry_count` in one `create()` call).
  - Crop bounds fallback silently resets to full screen; callers may miss misconfiguration.
  - DXGI/WGC fallback behavior depends on runtime device/API support and may change selected API dynamically.
- **Study notes:** Good reference for live-source clock scheduling, dynamic renegotiation on capture-size/crop changes, and mixed D3D11/system-memory allocation design.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapturesrc.h`

- **Purpose:** Public type declaration for `GstD3D11ScreenCaptureSrc`.
- **Important symbols/configuration:** `GST_TYPE_D3D11_SCREEN_CAPTURE_SRC`, `G_DECLARE_FINAL_TYPE(..., GstBaseSrc)`.
- **Dependencies:** GStreamer core/video/base + `gst/d3d11`.
- **Integration role:** Header consumed by plugin registration and external code needing type info.
- **Risks:** None beyond standard ABI/type coupling.
- **Study notes:** Minimal, declaration-only surface.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11testsrc.cpp`

- **Purpose:** Implements `d3d11testsrc`, a synthetic video source generating test patterns directly on D3D11 (plus optional D2D drawing).
- **Important symbols/configuration:**
  - Pattern enum `GstD3D11TestSrcPattern` (SMPTE, snow, checkers, circular, blink, ball).
  - Properties: `adapter`, `is-live`, `pattern`, `alpha`, `alpha-mode`.
  - Rendering model: per-pattern setup (`setup_*_render`), quads/shaders/constant buffers in `GstD3D11TestSrcRender`.
  - Pipeline path: render BGRA to `render_pool` -> convert via `GstD3D11Converter` -> output as D3D11 or copied system memory.
- **Dependencies:** D3D11 shaders via plugin utils, D2D (`ID2D1Factory`) for `circular`/`ball`, Gst D3D11 converter/buffer pools.
- **Integration role:** Test/debug source for D3D11 pipelines; exercises converter, alpha modes, and buffer negotiation paths.
- **Risks:**
  - Heavy per-frame GPU work for shader/D2D patterns; performance varies by backend/driver.
  - D2D token-attached resources require correct memory lifecycle; leaks/invalid refs would surface here first.
- **Study notes:** Strong example of pattern abstraction over mixed rendering backends and conversion-centric output normalization.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11testsrc.h`

- **Purpose:** Public type declaration for `GstD3D11TestSrc`.
- **Important symbols/configuration:** `GST_TYPE_D3D11_TEST_SRC`, final type on `GstBaseSrc`.
- **Dependencies:** GStreamer + D3D11 headers.
- **Integration role:** ABI/type entrypoint for the element.
- **Risks:** None notable.
- **Study notes:** Declaration-only.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11upload.cpp`

- **Purpose:** Implements `d3d11upload`, a `GstD3D11BaseFilter` transform that uploads/normalizes incoming frames into D3D11 textures.
- **Important symbols/configuration:**
  - Broad sink/src caps include system memory, D3D11 memory, and overlay composition meta.
  - `transform_caps()` augments caps features to advertise both memory domains.
  - `propose_allocation()` / `decide_allocation()` configure pools and D3D11 bind flags from DXGI format support.
  - `transform()` performs `gst_d3d11_buffer_copy_into`.
- **Dependencies:** Gst base transform, D3D11 buffer pools/allocation params, device format probing.
- **Integration role:** Bridge element between CPU-memory producers and D3D11 consumers (e.g., `d3d11videosink`).
- **Risks:**
  - `gst_buffer_pool_set_config()` return in `decide_allocation()` is not checked; failure could propagate subtly.
  - Feature-merging logic can create wide caps; negotiation ambiguity possible in complex graphs.
- **Study notes:** Useful for understanding memory-feature negotiation and allocator policy in cross-memory transforms.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11upload.h`

- **Purpose:** Type declaration for `GstD3D11Upload`.
- **Important symbols/configuration:** final type derived from `GstD3D11BaseFilter`.
- **Dependencies:** `gstd3d11basefilter.h`.
- **Integration role:** Element type exposure.
- **Risks:** None notable.
- **Study notes:** Thin header.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11videosink.cpp`

- **Purpose:** Implements `d3d11videosink`, a D3D11 video renderer with window management, orientation/transform controls, navigation event forwarding, and optional shared-texture drawing mode.
- **Important symbols/configuration:**
  - Large property surface: adapter, aspect, fullscreen behavior, gamma/primaries modes, display format, 3D transform params (`fov`, rotations, scales), MSAA, sampling method.
  - Signals/actions: `begin-draw` + `draw` (deprecated shared-texture path), `present` for pre-present hook.
  - Core flow: `prepare()` handles upload/fallback and window update; `show_frame()` renders via `GstD3D11Window`.
  - Orientation handling combines tag-derived and property-derived methods (`selected_method`).
- **Dependencies:** `gstd3d11window*` backends, converter/window helpers, GStreamer `GstVideoOverlay` and `GstNavigation`.
- **Integration role:** Primary D3D11 display sink; endpoint for `d3d11upload`, D3D11 decoders, and D3D11 sources.
- **Risks:**
  - Likely bug: `PROP_ROTATION_Y` getter returns `self->rotation_x` instead of `rotation_y`.
  - Shared-texture path is deprecated and has strict constraints (non-zero keyed mutex values rejected as of 1.24 semantics here).
  - Device replacement before window creation (`check_device_update`) can change rendering device unexpectedly for callers depending on fixed adapter selection.
- **Study notes:** Central integration file for rendering, window policy, and user-facing sink controls.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11videosink.h`

- **Purpose:** Public class/type declarations for `GstD3D11VideoSink` and its signal/action vfuncs.
- **Important symbols/configuration:** legacy explicit GObject macros + class members `begin_draw` and `draw`.
- **Dependencies:** video sink/overlay/navigation APIs and `gstd3d11window.h`.
- **Integration role:** ABI contract for sink class and subclass signal hooks.
- **Risks:** Legacy macro style (`G_TYPE_INSTANCE_GET_CLASS`) is older API style but functional.
- **Study notes:** Exposes deprecated shared-texture action in class API.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11vp8dec.cpp`

- **Purpose:** Implements DXVA-backed VP8 decoder element on D3D11 (`d3d11vp8dec`) by bridging `GstDxvaVp8Decoder` to common D3D11 decoder proxy.
- **Important symbols/configuration:**
  - Uses `GST_D3D11_DECODER_DEFINE_TYPE`.
  - Hooks decoder lifecycle: open/close/negotiate/allocation/query/event and DXVA picture callbacks.
  - Registration probes profile/resolution support and registers per-device element names (`d3d11vp8dec`, `d3d11vp8deviceNdec`).
  - Output caps include both D3D11 memory and system memory variants, format NV12.
- **Dependencies:** `gstd3d11decoder` proxy helpers and `gst/dxva/gstdxvavp8decoder.h`.
- **Integration role:** Hardware decode source for VP8 into downstream D3D11/video pipelines.
- **Risks:** Capability probing failures skip registration; behavior varies per adapter/driver.
- **Study notes:** Template for codec-specific D3D11 decoder wrappers with shared proxy infrastructure.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11vp8dec.h`

- **Purpose:** Declares registration entrypoint for VP8 decoder element.
- **Important symbols/configuration:** `gst_d3d11_vp8_dec_register(plugin, device, rank)`.
- **Dependencies:** `gstd3d11decoder.h`.
- **Integration role:** Called during plugin init per detected D3D11 device.
- **Risks:** None notable.
- **Study notes:** Registration-only surface.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11vp9dec.cpp`

- **Purpose:** Implements DXVA-backed VP9 decoder (`d3d11vp9dec`) with profile-aware capability handling.
- **Important symbols/configuration:**
  - Uses `GST_D3D11_DECODER_DEFINE_TYPE_FULL`.
  - Supports VP9 profile 0 (NV12) and profile 2 (P010_10LE) based on runtime probing.
  - NVIDIA-specific workaround disables non-keyframe format-change support due unreliable capability bit behavior.
  - Registration builds sink/src caps dynamically from profile support and max resolution probing.
- **Dependencies:** `gstd3d11decoder` proxy layer, `gstd3d11pluginutils.h` (vendor detection), `gst/dxva/gstdxvavp9decoder.h`.
- **Integration role:** Hardware VP9 decode path for both 8-bit and 10-bit pipelines on capable adapters.
- **Risks:**
  - Vendor heuristic may become stale as drivers evolve.
  - Registration/caps depend heavily on probe correctness; false negatives remove feature availability.
- **Study notes:** Good example of codec capability matrix assembly and vendor-conditional behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11vp9dec.h`

- **Purpose:** Declares VP9 decoder registration function.
- **Important symbols/configuration:** `gst_d3d11_vp9_dec_register(plugin, device, rank)`.
- **Dependencies:** `gstd3d11decoder.h`.
- **Integration role:** Plugin init hook.
- **Risks:** None notable.
- **Study notes:** Minimal interface.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window.cpp`

- **Purpose:** Core abstract window/swapchain renderer for D3D11 sinks; owns swapchain lifecycle, conversion/compositing, presentation, navigation event emission, orientation/MSAA behavior.
- **Important symbols/configuration:**
  - Abstract type `GstD3D11Window`, properties for aspect ratio, fullscreen toggle mode, navigation events, emit-present.
  - `gst_d3d11_window_prepare_default()` handles display format selection, swapchain creation, HDR colorspace/metadata propagation, converter/compositor init.
  - `gst_d3d11_window_on_resize_default()` rebuilds backbuffer/MSAA targets and render rectangles.
  - `gst_d3d11_window_present()` performs crop-aware conversion, overlay composition, optional present signal emission, and final present callback.
- **Dependencies:** D3D11/DXGI, gst-d3d11 converter/compositor/allocator utilities, platform window subclasses.
- **Integration role:** Shared rendering backend used by `d3d11videosink` and shared-handle draw path.
- **Risks:**
  - In `gst_d3d11_window_render_on_shared_handle()`, `GstD3D11DeviceLockGuard (window->device);` appears to create a temporary lock guard with immediate destruction, so intended lock scope may not be applied.
  - High complexity around HDR/colorspace and transform paths increases regression surface.
  - Render-rect/input-rect math and orientation reverse-mapping are sensitive to off-by-one/coordinate drift.
- **Study notes:** Key file for swapchain policy, colorspace/HDR handling, and GPU presentation flow; foundational for debugging sink behavior and user-input coordinate mapping.

