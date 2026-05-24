# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12enc-dynamic-reconfigure.c

Source group: `group-024654-c83a56cd76d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12enc-dynamic-reconfigure.c`
- **Purpose**: Interactive test app for runtime reconfiguration of a D3D12 H.264 encoder (default `d3d12h264enc`) while streaming a `videotestsrc`.
- **Important symbols/config**:
  - Global tunables: `width/height`, `bitrate/max_bitrate`, `rc_modes`, `qp_*`, `gop_size`, `ref_frames`, `slice_mode`, `num_slices`.
  - `keyboard_cb()` applies live `g_object_set()` / `gst_util_set_object_arg()` updates.
  - `resolution_change_probe()` intercepts buffers on `capsfilter:src` and updates caps when dimensions change.
  - CLI: `--encoder`.
- **Dependencies**: GStreamer core/video, `../key-handler.h` for keyboard input; runtime availability of selected encoder and `d3d12h264dec/d3d12videosink`.
- **Integration role**: Regression/demo harness for dynamic property reconfiguration and caps renegotiation behavior around D3D12 encode/decode path.
- **Risks**:
  - Likely bug: `'p'` branch logs `qp_i` and sets `"qp-p"` from `qp_i` (not `qp_p`).
  - Unsigned underflow risk for `gop_size--`, `ref_frames--`, `num_slices--`.
  - Probe forwards buffers manually (`gst_pad_chain`) and handles them; sensitive ownership/flow behavior.
- **Study notes**: Good reference for live encoder property mutation patterns and forcing key units (`gst_video_event_new_upstream_force_key_unit`).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12fisheyedewarp.cpp`
- **Purpose**: Interactive fisheye dewarp demo using `d3d12fisheyedewarp` on a still image stream.
- **Important symbols/config**:
  - CLI: `--location`, `--radius-x`, `--radius-y`.
  - Pipeline: `filesrc ! decodebin ! d3d12upload ! imagefreeze ! tee ... d3d12fisheyedewarp ... d3d12videosink`.
  - `keyboard_cb()` updates `rotation-x/y/z`, `projection-type` (0-3), and `rotation-space`.
- **Dependencies**: GStreamer, Windows headers, `key-handler`.
- **Integration role**: Demonstrates runtime control surface for dewarp element and side-by-side comparison via tee.
- **Risks**:
  - Help text and behavior mismatch (arrow descriptions vs actual axis updates).
  - Option help text for `radius-y` says “horizontal radius” (likely typo).
- **Study notes**: Useful to map user-facing controls to dewarp element properties quickly.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12remap-fisheye.cpp`
- **Purpose**: Builds a custom UV remap LUT on GPU (D3D12 compute shader) and feeds it to `d3d12remap` for fisheye-to-perspective projection.
- **Important symbols/config**:
  - `shader_str`: compute shader writes `uvLUT` (`R=u`, `G=v`, `A=mask`).
  - `ConstBuf`: rotation matrix, LUT resolution, perspective/fisheye FOV, fisheye circle center/radius.
  - `RemapResource`: owns D3D12 device/pipeline/descriptor heap/UV texture + fence/allocator pools.
  - `UpdateAngle()` + `UpdateRemapResource()` implement runtime LUT regeneration.
- **Dependencies**: GStreamer D3D12 API (`gst/d3d12/gstd3d12.h`), DirectXMath, D3DCompiler, DirectX headers, `key-handler`.
- **Integration role**: Bridge example between custom GPU compute and GStreamer remap sink property (`"uv-remap"`).
- **Risks**:
  - `UpdateRemapResource()` return value ignored in keyboard path.
  - Property name helper typo `creat_rs_blob` (cosmetic).
  - Concurrency assumptions around keyboard-driven GPU updates are implicit (no explicit lock).
- **Study notes**: Strong reference for external D3D12 resource injection into GStreamer elements.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12swapchainsink-win32.cpp`
- **Purpose**: Win32 + DirectComposition embedding of `d3d12swapchainsink` swapchain, with optional UV remap and snapshot capture.
- **Important symbols/config**:
  - Pipeline modes: `playbin3` (`--uri`) or synthetic `d3d12testsrc`.
  - Sink controls/signals: `"resize"`, `"border-color"`, `"uv-remap"`, `"redraw"`, `"last-rendered-sample"`.
  - `GpuResource` owns DComp objects, D3D11 device/context, D3D12 remap resources.
  - Keyboard: pause/play, toggle aspect ratio, toggle remap, capture JPEG, quit.
- **Dependencies**: GStreamer + gstd3d12, DComp, D3D11, DXGI, D3DCompiler, DirectX headers, Win32 message integration, `key-handler`.
- **Integration role**: End-to-end example of app-owned composition tree plus GStreamer-provided swapchain, including post-process remap injection.
- **Risks**:
  - COM lifetime risk: `swapchain` retrieved via property is not explicitly released.
  - Many failure paths `return 1` early without centralized cleanup.
- **Study notes**: Good template for integrating `d3d12swapchainsink` into non-trivial Win32/DComp UIs.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12swapchainsink-winrt.cpp`
- **Purpose**: WinRT Composition variant of swapchain sink embedding (desktop window target + compositor visuals).
- **Important symbols/config**:
  - Pipeline: `d3d12testsrc ... ! d3d12swapchainsink name=sink`.
  - Uses `DispatcherQueueController`, `RoActivateInstance(Compositor)`, `ICompositorDesktopInterop`, `ICompositorInterop`.
  - Visual tree: root container, gray background sprite, centered swapchain sprite with `CompositionStretch_Uniform`.
- **Dependencies**: GStreamer, WinRT composition headers/APIs, RuntimeObject/CoreMessaging libs.
- **Integration role**: Demonstrates modern Windows composition path alternative to DirectComposition C++ API style.
- **Risks**:
  - Tight message loop with `gst_bus_pop()` can spin CPU.
  - `swapchain` COM pointer also appears not explicitly released.
- **Study notes**: Clear interop sequence for HWND -> WinRT compositor target -> swapchain surface brush.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12videosink-overlay.cpp`
- **Purpose**: Demonstrates `d3d12videosink` overlay callback (`overlay-mode=d2d`) to render animated scrolling text via D2D/DirectWrite over D3D12 video.
- **Important symbols/config**:
  - `OverlayContext`: text/layout state, dimensions, scrolling position, `draw_on_viewport`.
  - `calculate_size()`: dynamically computes font size to ~10% of frame height.
  - `on_overlay_2d()`: acquires wrapped D3D11 resource, draws background+text in clipped layer, flushes via D3D11On12.
  - CLI: `--text`, `--width`, `--height`, `--draw-on-viewport`.
- **Dependencies**: GStreamer + gstd3d12, D3D11On12, D2D1.3, DirectWrite, WRL.
- **Integration role**: Practical sample for custom 2D GPU overlay rendering in sink callback path.
- **Risks**:
  - Per-frame creation of brushes/layer is heavier than caching.
  - Frequent `g_assert` on graphics ops may hard-abort on transient failures.
  - `std::codecvt_utf8_utf16` usage is deprecated in modern C++.
- **Study notes**: Valuable for understanding wrapped-resource flow: `AcquireWrappedResources` -> draw -> `ReleaseWrappedResources` -> `Flush`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/d3d12videosink-switch.cpp`
- **Purpose**: Two-window/two-sink demo for dynamic `GstVideoOverlay` window-handle and render-rectangle reassignment.
- **Important symbols/config**:
  - `AppData`: pipeline + two overlays + display `mode` (0..3).
  - Keyboard:
    - `space`: cycle window mapping/split modes.
    - `q`: send EOS.
  - `WM_SIZE`: recomputes split rectangles when both overlays are in same window mode.
- **Dependencies**: GStreamer video overlay API, Win32 windowing, `key-handler`.
- **Integration role**: Tests sink robustness when retargeting overlay handles and rectangles at runtime.
- **Risks**:
  - Destroying either window quits loop (may be abrupt for dual-window scenarios).
  - Minimal guardrails for unusual window sizes/rapid mode switching.
- **Study notes**: Compact reference for runtime overlay retargeting semantics.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d12/meson.build`
- **Purpose**: Windows-only build gating and executable definitions for D3D12 example suite.
- **Important symbols/config**:
  - Early exit on non-Windows: `if host_system != 'windows' subdir_done()`.
  - Capability probes: headers (`d2d1_3.h`, `d3dcompiler.h`, WinRT composition headers), libs (`dwrite`, `dcomp`, `d3d11`, `dxgi`, `runtimeobject`, `coremessaging`, `d3dcompiler`), DirectXMath compile test.
  - Conditional targets:
    - Always: `d3d12enc-dynamic-reconfigure`, `d3d12videosink-switch`, `d3d12fisheyedewarp`.
    - With `gstd3d12_dep` + extras: overlay/remap/win32 swapchain examples.
    - MSVC + WinRT deps: `d3d12swapchainsink-winrt`.
  - Uses `-DGST_USE_UNSTABLE_API` and `-DGST_D3D12_USE_DIRECTX_HEADERS` where needed.
- **Dependencies**: Meson compiler checks, GStreamer deps (`gst_dep`, `gstvideo_dep`, `gstd3d12_dep`), Windows SDK pieces.
- **Integration role**: Encodes feature matrix so each example builds only when its platform/API prerequisites exist.
- **Risks**:
  - Toolchain-sensitive (MSVC-only for some targets).
  - Missing one SDK header/lib silently drops specific examples from build.
- **Study notes**: This file is the authoritative map of which sample requires which Windows/GStreamer capability.

