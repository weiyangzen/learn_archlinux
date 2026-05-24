# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/d3d11/d3d11videosink-shared-texture-d3d9ex.cpp

Source group: `group-024653-3b167d937a46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `d3d11converter.cpp`
- **Purpose**: Demonstrates GPU-only format conversion and presentation path: `d3d11testsrc (NV12 D3D11Memory) -> appsink`, then app-side `GstD3D11Converter` converts into swapchain backbuffer (`RGBA`) and presents.
- **Important symbols/config**:
  - `AppData`: owns GStreamer loop/pipeline, D3D11 COM objects, swapchain backbuffer wrapped as `GstBuffer`, orientation/window state.
  - `on_new_sample()`: core render path; computes aspect-correct destination rect and updates converter props (`dest-*`, `video-direction`).
  - Converter config forces `GST_D3D11_CONVERTER_BACKEND_SHADER` and enables border fill (`fill-border`, black `border-color`) to avoid artifacts when orientation changes.
  - `keyboard_cb`: `q` sends EOS; space cycles `GstVideoOrientationMethod`.
- **Dependencies**: GStreamer core/video/app + `gst/d3d11` unstable API, Win32 windowing, DXGI/D3D11.
- **Integration role**: Reference for external apps that want explicit control over conversion and present timing instead of `d3d11videosink`.
- **Risks/notes**:
  - Heavy use of `exit(1)` in helpers; no graceful unwind.
  - Correctly locks via `gst_d3d11_device_lock()` around non-thread-safe DXGI/D3D11 context operations.
  - Function typo `create_pipelne` is cosmetic but easy to propagate.

## `d3d11decoder-appsink.cpp`
- **Purpose**: Shows decode-to-appsink with D3D11 memory and app-side YUV->RGBA conversion via `ID3D11VideoProcessor`, then swapchain present.
- **Important symbols/config**:
  - `find_decoder()`: enumerates `d3d11` plugin factories, picks H.264 decoder matching adapter LUID.
  - `create_video_processor()`: configures processor/enumerator and color-space conversion.
  - `on_new_sample()`: validates D3D11 memory, maps with `GST_MAP_D3D11`, creates processor input view for proper array slice, blits to output view.
  - Appsink caps set to `video/x-raw(memory:D3D11Memory)` to keep zero-copy decode output.
- **Dependencies**: GStreamer + `gstapp` + `gstd3d11`, DXGI/D3D11 VideoProcessor APIs, Win32.
- **Integration role**: Canonical pattern for consuming hardware-decoded textures in application-managed renderer.
- **Risks/notes**:
  - Decode path assumes H.264 and matching decoder presence; exits on failure.
  - Correctly warns against writing decoder surfaces (reference-frame hazards).
  - Same `create_pipelne` naming typo.

## `d3d11decoder-appsink2.cpp`
- **Purpose**: Advanced inter-device synchronization demo: render engine and GStreamer decoding engine use different D3D11 devices and synchronize via **shared texture + keyed mutex**.
- **Important symbols/config**:
  - `RenderEngine`: owns swapchain/shaders and renders two textures side-by-side.
  - `DecodingEngine`: runs GStreamer pipeline on separate GLib context/thread, receives decoded samples, converts to shared RGBA texture via `GstD3D11Converter`.
  - Shared texture flags: `D3D11_RESOURCE_MISC_SHARED_KEYEDMUTEX | D3D11_RESOURCE_MISC_SHARED_NTHANDLE`.
  - `UpdateTexture()`: explicit mutex handoff (`ReleaseSync` -> convert -> `AcquireSync`) between render and decoding devices.
  - Bus sync handler injects D3D11 context so pipeline uses engine-selected device.
- **Dependencies**: GStreamer core/video/app + `gstd3d11`, Win32 sync primitives/events, DXGI/D3D11, C++ threading/mutex.
- **Integration role**: Template for engine+media interop where pipeline and renderer must stay device-isolated but share GPU surfaces safely.
- **Risks/notes**:
  - Uses many `g_assert` hard-fail paths (good for demo, not production).
  - Converter recreated on caps change; protects sample/caps with `std::mutex`.
  - Shutdown is event-driven from decoding threads back to main render loop.

## `d3d11device.cpp`
- **Purpose**: Utility implementation for D3D11 example apps: create device/factory, build shareable textures, compile/create simple shaders and fullscreen quad buffers.
- **Important symbols/config**:
  - `prepare_d3d11_device()`: adapter 0, tries full feature list then retries without FL11_1 fallback.
  - `prepare_shared_texture()`: optional SRV/keyed mutex/shared handle generation; supports legacy shared handle and NT handle.
  - `prepare_shader()`: compiles inline HLSL (`D3DCompile`) and creates sampler/VS/PS/layout/vertex/index buffers.
- **Dependencies**: D3D11/DXGI/D3DCompiler, GStreamer logging macros.
- **Integration role**: Shared helper consumed by shared-texture sink examples.
- **Risks/notes**:
  - Error text in `d3d_compile()` always says “pixel shader” even for VS path.
  - Caller ownership rules are raw COM pointer based; leak risk if partial setup handling is wrong upstream.

## `d3d11device.h`
- **Purpose**: Public helper header for D3D11 example utilities.
- **Important symbols/config**:
  - `VertexData` layout (`position` + `texture`) must stay aligned with shader input signatures.
  - Declares `prepare_d3d11_device`, `prepare_shared_texture`, `prepare_shader`.
- **Dependencies**: GStreamer types, Win32, D3D11/DXGI headers.
- **Integration role**: Contract between examples and helper implementation.
- **Risks/notes**:
  - ABI/signature stability matters since multiple examples rely on exact pointer-out semantics.

## `d3d11overlay.cpp`
- **Purpose**: Demonstrates `d3d11overlay` draw callback using Direct2D/DirectWrite to render animated scrolling text over D3D11 video.
- **Important symbols/config**:
  - `OverlayContext`: holds D2D/DWrite factories, text layout/metrics, animation state.
  - `on_draw()`: called under `gst_d3d11_device_lock`; creates DXGI-surface render target, draws black strip + repeated scrolling text.
  - Dynamic font-size fitting loop derives best size for target overlay height.
  - Pipeline: `d3d11testsrc ! ... ! d3d11overlay ! queue ! d3d11videosink`.
- **Dependencies**: GStreamer + `gstd3d11`, Direct2D, DirectWrite, UTF-8->UTF-16 conversion.
- **Integration role**: Sample for GPU-overlay rendering in sink pipeline callbacks.
- **Risks/notes**:
  - Per-frame render-target/brush creation is simple but expensive; production code should cache resources.
  - Uses deprecated `std::wstring_convert`/`codecvt` (portability/modern C++ concern).

## `d3d11screencapturesrc.cpp`
- **Purpose**: Enumerates monitor capture devices and runs screen capture pipeline(s) from selected monitor.
- **Important symbols/config**:
  - `enum_devices()`: `GstDeviceMonitor` filtered to `video/x-raw(memory:D3D11Memory)` + `Source/Monitor`, prints monitor metadata (`hmonitor`, coordinates, primary).
  - CLI options: `--show-devices`, `--hmonitor`, `--index`, `--multi-pipelines`, `--show-cursor`.
  - Builds one or two pipelines: `d3d11screencapturesrc -> queue -> d3d11videosink`.
- **Dependencies**: GStreamer device monitor APIs, Win32 monitor handle semantics.
- **Integration role**: Discovery + selection example for multi-monitor D3D11 capture.
- **Risks/notes**:
  - In multi-pipeline cleanup, second `gst_bus_remove_watch` mistakenly targets first pipeline bus again (likely bug).
  - Assumes monitor property keys remain stable.

## `d3d11videosink-appsrc.cpp`
- **Purpose**: Shows app-produced D3D11 textures pushed through `appsrc` to `d3d11videosink`, with and without `GstD3D11BufferPool`.
- **Important symbols/config**:
  - Two producer modes:
    - `on_need_data()`: manual texture recycle queue + wrapped memory destroy callback (`on_memory_freed`).
    - `on_need_data_buffer_pool()`: acquire from `gst_d3d11_buffer_pool_new`.
  - Texture content generated by `ClearRenderTargetView` color oscillation (`sin`-based channels).
  - Caps enforce `video/x-raw(memory:D3D11Memory),format=RGBA,640x480,30fps`.
  - Attaches `GstVideoMeta` for CPU-accessible layout correctness.
- **Dependencies**: GStreamer app/video + `gstd3d11`, DXGI/D3D11.
- **Integration role**: Practical reference for injecting GPU frames into GStreamer.
- **Risks/notes**:
  - Multiple fatal `exit(1)` paths.
  - Correctly uses `gst_d3d11_device_lock` around shared context operations.
  - Manual pool path must maintain ownership discipline to avoid texture leaks/UAF.

## `d3d11videosink-present.cpp`
- **Purpose**: Demonstrates `d3d11videosink` `present` signal for custom overlay compositing (D3D11 + D2D text) and runtime toggle via mouse click.
- **Important symbols/config**:
  - `DisplayContext`: sink/pipeline/window, D2D/DWrite objects, custom shaders, framerate tracking queue.
  - `ensure_d3d11_resource()`: lazily creates blend state, simple color shaders, quad buffers.
  - `on_present()`: if overlay enabled, draws translucent top bar in D3D11, then text via D2D over sink render target.
  - `framerate_calculate_probe()`: pad probe computes average render FPS from QPC timestamps.
  - Sink config: `emit-present=TRUE`, `display-format=DXGI_FORMAT_B8G8R8A8_UNORM`.
- **Dependencies**: GStreamer video overlay/pad probe, `gstd3d11`, Direct2D/DirectWrite, Win32.
- **Integration role**: Key sample for post-render augmentation and diagnostics on sink output.
- **Risks/notes**:
  - Frequent recreation of D2D resources/layout on size/FPS change can be costly.
  - Shared-state synchronization via SRWLOCK is narrow; extend carefully if adding fields.

## `d3d11videosink-shared-texture-d3d9ex.cpp`
- **Purpose**: Interop sample where `d3d11videosink` draws to shared D3D11 texture, then app presents via D3D9Ex swapchain.
- **Important symbols/config**:
  - Uses helper `prepare_d3d11_device` and `prepare_shared_texture`.
  - Enables sink property `draw-on-shared-texture` and handles `begin-draw` signal.
  - In callback: emits sink `draw(shared_handle, D3D11_RESOURCE_MISC_SHARED, ...)`, then `StretchRect` from shared D3D9 surface to backbuffer, `Present`.
- **Dependencies**: GStreamer, D3D11+DXGI helper, D3D9Ex interop APIs.
- **Integration role**: Legacy interop path for environments still hosting D3D9 render stacks.
- **Risks/notes**:
  - Requires non-keyed shared flag for D3D9 compatibility (correctly documented).
  - Extensive hard exits on runtime failures.

## `d3d11videosink-shared-texture.cpp`
- **Purpose**: Core shared-texture interop sample with D3D11-only presenter and optional keyed mutex / NT handle modes.
- **Important symbols/config**:
  - CLI: `--use-keyed-mutex`, `--use-nt-handle`, `--texture-format {BGRA,RGBA,RGB10A2_LE}`, `--uri`.
  - Setup path: create D3D11 device + shaders (`prepare_shader`) + swapchain + shared texture (`prepare_shared_texture`).
  - `begin-draw` callback requests sink rendering into shared handle, then app draws fullscreen quad sampling shared SRV and presents swapchain.
  - Synchronization optionally via `IDXGIKeyedMutex::AcquireSync/ReleaseSync`.
- **Dependencies**: GStreamer, helper utilities, DXGI/D3D11/D3DCompiler.
- **Integration role**: Baseline sample for external compositor ownership of presentation while delegating video rendering to sink.
- **Risks/notes**:
  - Typo in option variable `texture_foramt` (non-functional issue).
  - Explicit `CloseHandle` only for NT-handle path; correct leak prevention.

## `d3d11videosink.c`
- **Purpose**: Basic Win32 `d3d11videosink` example with keyboard control, overlay-window mode, fullscreen/aspect toggles, and optional pipeline reuse loop.
- **Important symbols/config**:
  - Pipeline: `videotestsrc -> d3d11videosink`.
  - Keyboard controls via `key-handler`: quit (`q`/ESC), fullscreen toggle (space), force-aspect toggle (`f`).
  - Optional flags: `--use-overlay`, `--repeat`, `--start-fullscreen`.
  - Handles navigation key messages from sink (`GST_NAVIGATION_MESSAGE_EVENT`) to unify key handling.
- **Dependencies**: GStreamer core/video/navigation, Win32 window loop, local `key-handler`.
- **Integration role**: Minimal baseline app for validating sink behavior and runtime properties.
- **Risks/notes**:
  - Global mutable state (`loop`, `hwnd`, flags) is simple but non-reentrant.
  - Reuse loop relies on timed main-loop quit; good for regression checks of sink reuse.

## `meson.build`
- **Purpose**: Windows-only build wiring for all D3D11 examples with capability-based feature gating.
- **Important symbols/config**:
  - Early `if host_system != 'windows' subdir_done()`.
  - Conditional linking checks for `d3d11`, `dxgi`, `d3dcompiler`, headers, `gstd3d11_dep`, optional `d2d1`/`dwrite`, optional D3D9.
  - Unstable D3D11 API examples compile with `-DGST_USE_UNSTABLE_API`.
- **Dependencies/integration**:
  - Registers standalone test/example executables, not installed.
  - Central integration point connecting source files to platform/toolchain capabilities.
- **Risks/notes**:
  - Likely typo/bug: condition uses `if d3d_dep.found() and have_d3d9_h` but variable defined is `d3d9_dep`; this can break D3D9Ex example build gating.
  - Build matrix heavily depends on header/library detection; missing one silently drops related examples.

