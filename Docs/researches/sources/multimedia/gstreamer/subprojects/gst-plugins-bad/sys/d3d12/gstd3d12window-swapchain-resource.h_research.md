# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12window-swapchain-resource.h

Source group: `group-024545-7ff9af0ea6e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12testsrc.cpp`
- **Purpose:** `GstBaseSrc` implementation of `d3d12testsrc`, generating synthetic video patterns directly on D3D12 (SMPTE, snow, solid colors, checker, blink, circular, moving ball).
- **Important symbols/config:** `GstD3D12TestSrcPattern`; properties `adapter`, `is-live`, `pattern`, `alpha`, `async-depth`; `RenderContext` (D3D12 + optional D3D11on12/D2D state); per-pattern setup helpers (`setup_smpte_render`, `setup_snow_render`, `setup_checker_render`, `setup_d2d_render`).
- **Dependencies:** GStreamer base/video APIs, `gst/d3d12` allocators/converter/fence pools, plugin shader blobs (`gstd3dshader`), Direct3D12 + D3D11on12 + D2D for some patterns.
- **Integration role:** Source-side GPU test producer; outputs D3D12 memory when downstream supports it, otherwise converts/copies to non-D3D12 buffers.
- **Risks:** `PROP_ALPHA_MODE` exists in enum but is not installed/handled; reverse playback frame math can go negative (`n_frames--`) and then feed unsigned scaling helpers; `async-depth=0` means unbounded in-flight scheduling; D2D path depends on D3D11on12 availability.
- **Study notes:** Good example of mixed GPU paths: pure D3D12 draw/clear, shader-driven procedural patterns, and D2D-on-wrapped-resource rendering.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12testsrc.h`
- **Purpose:** Public type declaration for `GstD3D12TestSrc`.
- **Important symbols/config:** `GST_TYPE_D3D12_TEST_SRC`, `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** `gst/base/gstbasesrc.h`, `gst/d3d12/gstd3d12.h`.
- **Integration role:** Header used by plugin registration/other compilation units.
- **Risks:** None obvious.
- **Study notes:** Minimal API surface; behavior is entirely in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12videosink.cpp`
- **Purpose:** `GstVideoSink` implementation for D3D12 windowed presentation (`d3d12videosink`) with overlay, navigation, orientation, color balance, and swapchain controls.
- **Important symbols/config:** Large property set (adapter, aspect ratio, fullscreen, MSAA, transform params, gamma/primaries/sampling, overlay-mode, display-format, color controls, mip levels); `overlay` signal exposing D3D12/D3D11/D2D handles; `GstD3D12VideoSinkPrivate` state and locking.
- **Dependencies:** `gstd3d12window`, `gstd3d12pluginutils`, GStreamer video overlay/navigation/color-balance interfaces, D3D12 memory helpers.
- **Integration role:** Main renderer endpoint for D3D12 pipelines; negotiates pool/allocation and uploads non-D3D12 input when needed.
- **Risks:** Clear correctness bugs in snippet: `PROP_ROTATION_Y` getter returns `rotation_x`; brightness getter in color-balance reads saturation (`get_saturation`) instead of brightness; complex lock/state transitions around window/device updates are race-prone if modified.
- **Study notes:** `prepare()` performs window/device sync and property control binding; `show_frame()` handles present and closed-window policy.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12videosink.h`
- **Purpose:** Public type declaration for `GstD3D12VideoSink`.
- **Important symbols/config:** `GST_TYPE_D3D12_VIDEO_SINK`, `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** GStreamer video + D3D12 headers.
- **Integration role:** External type visibility.
- **Risks:** None obvious.
- **Study notes:** No public methods; runtime control is property/interface driven.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12vp8dec.cpp`
- **Purpose:** D3D12 VP8 hardware decoder element wrapper around shared `gst_d3d12_decoder` + DXVA VP8 base class.
- **Important symbols/config:** `GST_D3D12_DECODER_DEFINE_TYPE`; class vfunc wiring for `GstVideoDecoder` and `GstDxvaVp8Decoder`; per-device dynamic registration in `gst_d3d12_vp8_dec_register`.
- **Dependencies:** `gstd3d12decoder` infrastructure, `gst/dxva/gstdxvavp8decoder.h`.
- **Integration role:** Thin codec-specific front-end; most heavy lifting delegated to shared decoder proxy.
- **Risks:** Mainly lifecycle/registration ownership assumptions in shared helper APIs; little local logic.
- **Study notes:** Good template for other codec wrappers (open/close/negotiate/query/drain forwarding).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12vp8dec.h`
- **Purpose:** Declares VP8 decoder registration entrypoint.
- **Important symbols/config:** `gst_d3d12_vp8_dec_register(...)`.
- **Dependencies:** `gstd3d12decoder.h`.
- **Integration role:** Plugin init glue.
- **Risks:** None obvious.
- **Study notes:** API passes `d3d11_interop` capability into class data.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12vp9alphadbin.cpp`
- **Purpose:** Build-time generated bin element `d3d12vp9alphadecodebin` that decodes VP9 main+alpha streams and combines them.
- **Important symbols/config:** Custom `GstBin` subclass; read-only adapter/device/vendor properties; graph assembly in `constructed`: `codecalphademux -> vp9parse/queue/main-dec + vp9parse/queue/alpha-dec -> d3d12alphacombine -> d3d12download`.
- **Dependencies:** `codecalphademux`, `vp9parse`, `queue`, per-device VP9 decoder factory, `d3d12alphacombine`, `d3d12download`, pbutils missing-element messaging.
- **Integration role:** Convenience decodebin for alpha VP9 with D3D12 interop; per-device type registration with unique feature names.
- **Risks:** Missing null checks for some factory creations in snippet (`alpha_queue`, `combine`, `download`) before use; that can crash on `g_object_set`/link/pad ops if plugin pieces are absent.
- **Study notes:** `change_state(NULL->READY)` fails early and posts missing-element message when required component was not created.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12vp9alphadbin.h`
- **Purpose:** Declares registration function for VP9 alpha decode bin.
- **Important symbols/config:** `gst_d3d12_vp9_alpha_decodebin_register(...)`.
- **Dependencies:** GStreamer core + D3D12 type.
- **Integration role:** Plugin init hook.
- **Risks:** None obvious.
- **Study notes:** Factory name and sink caps are provided externally at registration time.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12vp9dec.cpp`
- **Purpose:** D3D12 VP9 hardware decoder wrapper (DXVA VP9 base + shared d3d12 decoder backend).
- **Important symbols/config:** `GST_D3D12_DECODER_DEFINE_TYPE_FULL`; VP9-specific hooks include `duplicate_picture` and `new_picture_with_size`; registration returns `GstD3D12Vp9DecRegisterData` (`sink_caps`, `factory_name`) for downstream composition (used by alpha decodebin registration path).
- **Dependencies:** `gst/dxva/gstdxvavp9decoder.h`, shared d3d12 decoder proxy.
- **Integration role:** Core VP9 hardware decode element, and source of registration metadata for related elements.
- **Risks:** Ownership of returned register data must be handled by caller; otherwise leak risk.
- **Study notes:** Near-identical structure to VP8 wrapper, with VP9 picture-size handling.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12vp9dec.h`
- **Purpose:** Declares VP9 register-data struct and registration function.
- **Important symbols/config:** `GstD3D12Vp9DecRegisterData { GstCaps *sink_caps; gchar *factory_name; }`.
- **Dependencies:** `gstd3d12decoder.h`.
- **Integration role:** Connects VP9 decoder registration to other elements needing VP9 sink caps/factory name.
- **Risks:** Ownership contract is implicit; callers must free returned data appropriately.
- **Study notes:** This header explains why VP9 registration returns data while VP8 does not.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12weaveinterlace.cpp`
- **Purpose:** GPU interlace weaving utility object (`GstObject`) that combines fields into interlaced output using D3D12 compute shaders.
- **Important symbols/config:** `GstD3D12WeaveInterlacPattern` (`1_1`, `2_2`); `WeaveContext`/`WeaveConvertContext`; pre/post conversion path for packed formats; queue type selectable (`compute` or `direct`); push/pop/drain API with internal deque.
- **Dependencies:** D3D12 command/fence/descriptor pools, shader blobs (`GST_D3D_PLUGIN_CS_WEAVE_INTERLACE_*` and converter shaders), GStreamer D3D12 frame mapping utilities.
- **Integration role:** Reusable processing component likely consumed by decoder/postproc paths for field handling.
- **Risks:** In `preproc`, command list sets `priv->rs` root signature while running `pre_context->pso` built with `convert_rs` (likely incompatible and potentially invalid); high complexity in fence/descriptor lifetime management increases regression risk.
- **Study notes:** Strong format-specific dispatch sizing logic; careful plane-by-plane handling including alpha/packed formats.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12weaveinterlace.h`
- **Purpose:** Public API for weave interlace helper object.
- **Important symbols/config:** constructor with device/info/pattern/bff/queue mode; `push/pop/drain/flush`; custom flow code `GST_D3D12_WEAVE_INTERLACE_FLOW_NEED_DATA`.
- **Dependencies:** GStreamer + D3D12 types.
- **Integration role:** Encapsulates field weaving as a standalone reusable object.
- **Risks:** API requires strict push/pop discipline; caller must handle custom flow return.
- **Study notes:** Pattern `2_2` is a metadata-only path (no GPU processing).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12window-swapchain-resource.h`
- **Purpose:** Internal structs for swapchain resource ownership and D3D11/D2D interop targets.
- **Important symbols/config:** `SwapChainBuffer` (backbuffer + wrapped/d2d targets); `SwapChainResource` (swapchain, command list, 11on12, D2D context, converter/compositor, pools, fence tracking).
- **Dependencies:** `gstd3d12overlayblender`, D3D11on12, D2D1.3, WRL.
- **Integration role:** Shared state carrier for `SwapChain` implementation.
- **Risks:** Complex mixed-API lifetime coupling (D3D12/D3D11/D2D) is sensitive to ordering.
- **Study notes:** Header shows intent: present path supports direct D3D12 and optional D3D11/D2D overlays.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12window-swapchain.cpp`
- **Purpose:** Implements swapchain setup/resize/render/present path used by D3D12 windowing backend.
- **Important symbols/config:** `BACK_BUFFER_COUNT=3`; lazy swapchain creation and reuse; converter/compositor setup; MSAA scratch target creation; crop-aware rendering (`GstVideoCropMeta`); closed-window error mapping.
- **Dependencies:** `gstd3d12window-swapchain.h`, D3D12 helpers (`d3dx12`), D3D12 window render entrypoint (`gst_d3d12_window_render`).
- **Integration role:** Central presenter for `d3d12videosink` window backend.
- **Risks:** Fence queue bookkeeping (`after_rendering` and `present` both push values) is subtle and easy to mis-handle; destructor manually lock/unlock style is brittle; duplicate `gst_clear_object(&conv)` in `SwapChainResource` destructor indicates cleanup hygiene issues.
- **Study notes:** `disable_alt_enter` uses factory association lock; `present` treats `INVALID_CALL`/`ACCESSDENIED` as window-closed instead of fatal.

