# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12window-swapchain.h

Source group: `group-024546-a19a6e7cec29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstd3d12window-swapchain.h`
**Purpose**
- Declares `SwapChain`, the D3D12 swapchain controller used by window code for setup, resize, buffer submission, present, and expose.

**Important symbols/config**
- Core API: `setup_swapchain()`, `resize_buffer()`, `set_buffer()`, `present()`, `expose()`, `disable_alt_enter()`.
- Internal state: `resource_` (`SwapChainResource`), `render_format_`, `in_format_`, `converter_config_`, `first_present_`, `backbuf_rendered_`, `output_rect_`, crop boxes.
- Thread-safety via `std::recursive_mutex lock_`.

**Dependencies**
- GStreamer D3D12 types (`GstD3D12Device`, `GstD3D12Window`, `GstBuffer`, `GstVideoInfo`), DXGI/Win32 (`HWND`, `DXGI_FORMAT`, `RECT`, `D3D12_BOX`), and `SwapChainResource`.

**Integration role**
- Sits between public window API (`gstd3d12window.*`) and Win32 proxy/server (`gstd3d12window-win32.*`) for actual backbuffer lifecycle and rendering submission.

**Risks**
- Shared mutable render/crop state across calls; correctness depends on consistent locking and order (`before_rendering()` / `after_rendering()`).
- Raw `GstStructure *converter_config_` ownership/lifetime must be handled carefully in implementation.

**Study notes**
- Read alongside `gstd3d12window-swapchain.cpp` and `gstd3d12window-swapchain-resource.h` to confirm buffer ownership and transition rules.

---

### `gstd3d12window-win32.cpp`
**Purpose**
- Implements Win32 window/proxy server glue for D3D12 rendering windows (internal window, child window, or direct-parent swapchain mode), message routing, fullscreen toggling, and input forwarding.

**Important symbols/config**
- Custom messages: `WM_GST_D3D12_*` (`FULLSCREEN`, `ATTACH_INTERNAL_WINDOW`, `CREATE_PROXY`, `SWAPCHAIN_CREATED`, etc.).
- `SwapChainProxy`: owns window handles + optional `SwapChain`, dispatches resize/present/buffer/expose and input handling.
- `HwndServer`: singleton registry/multiplexer for `GstD3D12Window` -> proxy/state maps, parent subclassing, and create synchronization.
- Win32 WndProc hooks: `parent_wnd_proc`, `internal_wnd_proc`.
- Fullscreen state machine in `FullscreenState` with alt-enter path and style/placement restore.

**Dependencies**
- Win32 APIs (`SetWindowLongPtrW`, `CreateWindowExW`, `PostMessageW`, `MonitorFromWindow`, etc.), GStreamer window callbacks, `SwapChain` class.

**Integration role**
- Operational backbone for window creation/embedding and event flow used by `gst_d3d12_window_open()/unprepare()` and render path proxy calls.

**Risks**
- Concurrency complexity: `recursive_mutex` + per-state `create_lock`/`condition_variable`; potential races around proxy destruction/creation.
- Parent window subclassing is invasive; failure to restore/chain proc correctly can break host apps.
- Typoed API `release_swapchin()` suggests maintainability risk (name mismatch hazards).
- Coordinate transforms for mouse + orientation are dense and easy to regress.

**Study notes**
- Trace lifecycle: `create_child_hwnd()` -> message post -> `*_finish()` -> `set_window_handles()` -> swapchain setup.
- Validate shutdown paths (`WM_DESTROY`, `on_parent_destroy`, `release_proxy`) for leak/dangling pointer safety.

---

### `gstd3d12window-win32.h`
**Purpose**
- Declares Win32-specific abstractions: `SwapChainProxy` (per-window swapchain façade) and `HwndServer` (global HWND/proxy manager).

**Important symbols/config**
- `FullscreenState` atomics (`fullscreen_on_alt_enter`, `requested_fullscreen`, `applied_fullscreen`) plus restore info.
- `SwapChainProxy` API for fullscreen/input/render-rect/update/swapchain operations.
- `HwndServer::State` with creation condition-variable protocol and flush handling.
- Maps: `state_`, `parent_hwnd_map_`, `direct_proxy_map_`.

**Dependencies**
- `gstd3d12window.h`, `gstd3d12window-swapchain.h`, C++ sync/containers, Win32/D3D headers.

**Integration role**
- Interface contract consumed by `gstd3d12window.cpp` for platform window setup and by `gstd3d12window-win32.cpp` for full implementation.

**Risks**
- Singleton lifetime (`new HwndServer`) intentionally never freed; acceptable for plugin lifetime but not test-friendly.
- Shared maps keyed by raw `GstD3D12Window*`/`HWND` require strict unregister discipline.

**Study notes**
- Keep method semantics paired with `.cpp` message handling; many methods are invoked cross-thread through posted messages.

---

### `gstd3d12window.cpp`
**Purpose**
- Implements `GstD3D12Window` object: window lifecycle, swapchain preparation, rendering, presentation, navigation/fullscreen signaling, and visual controls (orientation/color/mips/MSAA/overlay mode).

**Important symbols/config**
- Signals: `key-event`, `mouse-event`, `scroll-event`, `fullscreen`, `overlay`.
- Private state: display/input infos, orientation and transform params, color controls, `overlay_mode`, `msaa`, render rectangles, `proxy` weak pointer.
- Rendering core: `gst_d3d12_window_render()`:
  - computes output/dirty rect + aspect/orientation;
  - runs converter + overlay blender;
  - manages D3D12 resource transitions/MSAA resolve;
  - optionally emits overlay callback with D3D12/D3D11/D2D resources.
- Window thread path: `gst_d3d12_window_hwnd_thread_func()` with GLib main loop + Win32 message source.

**Dependencies**
- GStreamer object model/signals, D3D12 command alloc/queue/fence primitives, converter/overlay components, Win32 proxy server.

**Integration role**
- Central public API for sinks (notably `d3d12videosink`/`d3d12swapchainsink`) to prepare window targets and submit frames.

**Risks**
- Render path is synchronization-heavy; state transition mistakes can cause GPU hazards/device removal.
- Overlay mode bitmask semantics are nontrivial (`D3D11` implies `D3D12` via enum values), easy to misuse.
- Many “update + immediate push null buffer” triggers can create re-entrancy/perf spikes if called frequently.

**Study notes**
- Review interaction with `SwapChain::set_buffer()/present()` to understand frame pacing and first-frame clear behavior.
- Follow lock boundaries (`priv->lock`) for fields used both by UI/event thread and render thread.

---

### `gstd3d12window.h`
**Purpose**
- Public/internal header for `GstD3D12Window` API and overlay mode enum used by D3D12 video sinking/rendering components.

**Important symbols/config**
- Type: `GstD3D12Window` (`G_DECLARE_FINAL_TYPE`).
- Custom flow code: `GST_D3D12_WINDOW_FLOW_CLOSED`.
- Overlay flags enum:
  - `NONE=0`, `D3D12=0x1`, `D3D11=0x3`, `D2D=0x7`.
- Lifecycle/render APIs: `open/prepare/unprepare/set_buffer/present/render/expose`.
- Control APIs: render rect, aspect ratio, navigation events, orientation/transform, fullscreen, msaa, overlay mode, color balance, mip levels.
- Event emit helpers for key/mouse/scroll.

**Dependencies**
- Core GStreamer/video + gst-d3d12 types; includes swapchain resource type for render function signature.

**Integration role**
- Contract used by D3D12 sinks and window backend implementation files.

**Risks**
- Overlay enum encodes cumulative bits (not orthogonal flags), so callers must understand implication chain.
- API exposes C++ references (`std::wstring&`, `RECT&`) in a GStreamer codebase; portability/ABI assumptions are Windows/C++ specific.

**Study notes**
- Map each setter to immediate/non-immediate behavior in `.cpp` when assessing runtime side effects.

---

### `gstd3d12yadif.cpp`
**Purpose**
- Implements GPU YADIF deinterlacer (`GstD3D12Yadif`) using D3D12 compute pipelines, with optional pre/post format conversion shaders and frame queueing.

**Important symbols/config**
- Private state tracks frame triplet (`prev/cur/next`), output/current deques, PSO contexts per plane/format, command/fence pools, queue type (direct vs compute), field selection and direction.
- Root signature builders:
  - `gst_d3d12_yadif_get_rs_blob()` for main YADIF pass (3 SRV + 1 UAV + constants).
  - `gst_d3d12_yadif_get_convert_rs_blob()` for conversion pass (SRV+UAV).
- Format-specialized context creation in `gst_d3d12_yadif_prepare_context()` with per-format shader choice + dispatch sizing.
- Processing pipeline:
  - `push()` -> optional `preproc` conversion -> buffered `prev/cur/next`.
  - `process_frame()` maps frames, creates descriptor heaps, dispatches per plane/field, optional post-convert, fences, output queue.
  - `pop()/drain()/flush()` manage consumption and end-of-stream behavior.
- Metadata handling copies non-memory metas and controls caption copy on second field.

**Dependencies**
- GStreamer D3D12 frame mapping, buffer pools, command/fence infrastructure, shader providers (`gstd3dshader`, plugin shader blobs), DirectX 12 APIs.

**Integration role**
- Core algorithmic engine likely used by `gstd3d12deinterlace` element for hardware deinterlacing on many pixel formats.

**Risks**
- Very large format switch matrix: high regression risk for dispatch dimension/plane count mistakes.
- Fence orchestration across imported resources is complex; wrong waits can deadlock or corrupt frames.
- Uses shared `priv->cl` command list across paths; locking is present but lifecycle coupling is tight.
- In `A420/A422` format branches, missing `break` after `A420_12LE`/`A422_12LE` case labels (falls into default intentionally or accidentally) should be reviewed.

**Study notes**
- Verify which shader IDs (`GST_D3D_PLUGIN_CS_YADIF_*`) correspond to bit-depth/packing assumptions.
- Check pre/post conversion activation criteria to understand when `origin_info` differs from working `info`.

---

### `gstd3d12yadif.h`
**Purpose**
- Declares YADIF object API and flow protocol for push/pop deinterlacing pipeline.

**Important symbols/config**
- Type: `GstD3D12Yadif`.
- Custom flow: `GST_D3D12_YADIF_FLOW_NEED_DATA`.
- Field policy enum: `ALL`, `TOP`, `BOTTOM`.
- API: constructor `gst_d3d12_yadif_new(device, info, use_compute)`, controls (`set_fields`, `set_direction`), streaming (`push`, `pop`, `drain`, `flush`).

**Dependencies**
- GStreamer core/video, gst-d3d12 device types.

**Integration role**
- Thin contract consumed by deinterlacing elements to offload frame processing/state management.

**Risks**
- Push/pop contract requires caller discipline (handle `NEED_DATA`, drain at EOS) to avoid frame loss.

**Study notes**
- Pair with `.cpp` queue semantics; output count depends on fields mode and frame direction.

---

### `meson.build` (sys/d3d12)
**Purpose**
- Build script for D3D12 plugin library (`gstd3d12`): source lists, dependency probing, optional feature gates (WGC, D3D11 interop, DirectXMath), compiler flags, and plugin installation.

**Important symbols/config**
- Source/header manifests include window and yadif files in this work item.
- Feature options: `d3d12`, `d3d12-wgc`.
- Conditional defines via `gstd3d12plugin-config.h`: `HAVE_WGC`, `HAVE_GST_D3D11`.
- Dependency checks: `d3d11`, `d2d1`, `DirectX-Headers >=1.611`, gst d3d12/dxva/d3dshader, optional `DirectXMath`.
- Compiler warning suppressions for DirectX headers and MinGW quirks.
- Final target: `library('gstd3d12', ...)` added to `plugins`.

**Dependencies**
- Meson toolchain, Windows SDK headers/libs, GStreamer dependency variables provided by upper build system.

**Integration role**
- Governs whether D3D12 subsystem is built at all and which code paths are compiled in (`HAVE_WGC`, D3D11 interop).

**Risks**
- Platform/compiler-specific warning masks may hide real warnings in local code.
- Many conditional fallbacks (`subdir_done`) can silently skip plugin build unless options are explicitly enabled.

**Study notes**
- For build/debug issues, inspect generated `gstd3d12plugin-config.h` and Meson option values first.

---

### `plugin.cpp`
**Purpose**
- D3D12 plugin entry point: runtime capability checks, per-adapter decoder/encoder registration, element registration, and plugin shutdown cleanup.

**Important symbols/config**
- `plugin_init()`:
  - Requires Windows 8+ (warns otherwise).
  - Enumerates up to 12 adapters via `gst_d3d12_device_new(i)`.
  - Probes `ID3D12VideoDevice`; conditionally probes D3D11 interop (`HAVE_GST_D3D11`).
  - Registers codec elements per capable device (mpeg2/h264/h265/vp8/vp9/av1 decoders, h264 encoder).
  - Registers generic elements (`d3d12videosink`, `d3d12deinterlace`, `d3d12swapchainsink`, etc.).
- VP9 alpha path: adjusts sink caps (`alignment` removal, `codec-alpha=true`) and registers special decodebin at higher rank.
- `plugin_deinit()` flushes global D3D12 device state and IPC/WGC subsystems.

**Dependencies**
- All D3D12 element headers, gst-d3d12 runtime, Win32 version helpers, optional gst-d3d11 + WGC modules.

**Integration role**
- Top-level glue connecting compiled modules to GStreamer registry and runtime feature availability.

**Risks**
- Fixed adapter scan limit (`12`) may miss rare high-count systems.
- Registration behavior varies by OS/device capabilities; deployment diagnostics need logging awareness.
- Cleanup relies on plugin object data destroy hook; lifecycle assumptions should match host unloading behavior.

**Study notes**
- Rank strategy is important for autoplug behavior (`decoder_rank`, `sink_rank`, vp9 alpha rank boost).

