# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_swapchainpanel.cpp

Source group: `group-024539-fb2a1242f620`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window.h`
- **Purpose**: Base abstract window/render target interface for D3D11 presentation in GStreamer (`GstD3D11Window`), with shared state and virtual methods for platform backends.
- **Important symbols/config**:
  - `GstD3D11Window` fields: device, swapchain/backbuffer, render/input rects, orientation/3D transform params, MSAA mode, fullscreen flags.
  - `GstD3D11WindowClass` vfuncs: lifecycle (`prepare/unprepare`), swapchain creation/update, `present`, resize, shared-handle open/release, title/rectangle APIs.
  - `GstD3D11WindowFullscreenToggleMode` bitflags (`ALT_ENTER`, `PROPERTY`), and `GST_D3D11_WINDOW_FLOW_CLOSED`.
  - Shared-handle transport via `GstD3D11WindowSharedHandleData`.
- **Dependencies**: GObject/GStreamer core/video, `gst/d3d11`, overlay compositor, plugin utility helpers.
- **Integration role**: Contract layer consumed by concrete backends (`win32`, `corewindow`, `swapchainpanel`, `dummy`) and by sink/render paths.
- **Risks**: Large mutable shared state (rects, swapchain, flags) is backend-managed; race potential if subclass locking discipline is inconsistent.
- **Study notes**: Treat this as the authoritative ABI for platform window implementations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_corewindow.cpp`
- **Purpose**: UWP/CoreWindow backend implementing `GstD3D11Window` for WinRT `CoreWindow`.
- **Important symbols/config**:
  - `CoreWindowWinRTStorage`: `ICoreWindow`, dispatcher, cancellation event, resize token.
  - `run_async(...)`: marshals callbacks onto UI dispatcher thread and waits with cancellable handle.
  - Swapchain path: `CreateSwapChainForCoreWindow`, `Present1` with optional dirty rect.
  - Resize path: WinRT `SizeChanged` handler updates `surface_width/height`, calls parent resize logic.
- **Dependencies**: WRL, Windows Runtime XAML/Core APIs, DXGI factory2 path, GStreamer D3D11 helpers.
- **Integration role**: Selected when external native handle is a CoreWindow; provides UI-thread-safe swapchain ops.
- **Risks**:
  - Uses blocking waits (`INFINITE` in places); can stall if dispatcher is blocked.
  - Fullscreen switching is unimplemented (`GST_FIXME`).
  - Lifetime/cancellation correctness depends on `unlock` event and timely unprepare.
- **Study notes**: Compare this with swapchain-panel backend; both share dispatcher marshalling pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_corewindow.h`
- **Purpose**: Type declaration and constructor for CoreWindow backend.
- **Important symbols/config**: `GST_TYPE_D3D11_WINDOW_CORE_WINDOW`, `gst_d3d11_window_core_window_new(device, handle)`.
- **Dependencies**: Base `gstd3d11window.h`, GStreamer object/type system.
- **Integration role**: Public factory used by higher-level sink/window selection code.
- **Risks**: Constructor validity depends on `handle` being correct WinRT object pointer.
- **Study notes**: Thin header; behavior is entirely in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_dummy.cpp`
- **Purpose**: “Dummy” window backend for non-onscreen/shared-handle rendering workflows.
- **Important symbols/config**:
  - `prepare`: builds converter + overlay compositor with BGRA render target info and shader backend.
  - `on_resize`: computes `render_rect`, honors `force_aspect_ratio` and orientation transforms.
  - Shared-handle import: `OpenSharedResource/OpenSharedResource1`, wraps texture in `GstD3D11Memory`.
  - Shared-handle release: fence-based GPU sync fallback when keyed mutex is unavailable.
- **Dependencies**: D3D11 device/memory/fence helpers, overlay compositor, video rectangle utility.
- **Integration role**: Enables rendering to shared textures (IPC/interprocess/composition scenarios) without OS window.
- **Risks**:
  - Colorimetry forced to BT709 defaults; may mismatch source expectations.
  - Shared-handle sync correctness hinges on keyed-mutex detection and fence reliability.
- **Study notes**: Good reference for resource wrapping and shared-handle lifecycle in this plugin.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_dummy.h`
- **Purpose**: Type declaration and factory for dummy backend.
- **Important symbols/config**: `GST_TYPE_D3D11_WINDOW_DUMMY`, `gst_d3d11_window_dummy_new(device)`.
- **Dependencies**: Base window type.
- **Integration role**: Exposes dummy implementation to window-selection logic.
- **Risks**: None beyond backend semantics.
- **Study notes**: Header is straightforward.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_swapchainpanel.cpp`
- **Purpose**: UWP/XAML `SwapChainPanel` backend implementing `GstD3D11Window`.
- **Important symbols/config**:
  - `SwapChainPanelWinRTStorage`: panel, dispatcher, swapchain ref, cancel event, resize token.
  - `CreateSwapChainForComposition` + `ISwapChainPanelNative::SetSwapChain`.
  - `run_async(...)` dispatcher marshaling for UI-thread-only operations.
  - `Present1` with dirty rect optimization (except first present or emit-present mode).
- **Dependencies**: WinRT XAML/dispatcher APIs, WRL, DXGI factory2, GStreamer D3D11 base.
- **Integration role**: Backend for XAML-hosted rendering where swapchain attaches to composition panel.
- **Risks**:
  - Fullscreen switching unimplemented (`GST_FIXME`).
  - Blocking waits (`INFINITE`) can deadlock if UI dispatcher cannot process queued work.
- **Study notes**: Structurally mirrors CoreWindow backend with panel-specific swapchain attach step.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_swapchainpanel.h`
- **Purpose**: Type declaration and constructor for SwapChainPanel backend.
- **Important symbols/config**: `GST_TYPE_D3D11_WINDOW_SWAP_CHAIN_PANEL`, `gst_d3d11_window_swap_chain_panel_new(device, handle)`.
- **Dependencies**: Base window type and GObject macros.
- **Integration role**: Factory surface for selecting panel-backed rendering.
- **Risks**: Requires valid WinRT panel handle.
- **Study notes**: No extra logic beyond type exposure.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_win32.cpp`
- **Purpose**: Desktop Win32 window backend; supports internal window creation and embedding inside external HWND.
- **Important symbols/config**:
  - Custom message protocol (`WM_GST_D3D11_*`) for fullscreen, child window construction, move/show/destroy.
  - Dual-proc model: `window_proc` for internal window class + `sub_class_proc` to subclass external parent window.
  - Threading model: dedicated GLib main loop/thread for message pump when owning internal HWND.
  - Swapchain creation fallback: prefers `CreateSwapChainForHwnd` (swapchain1), falls back to legacy `CreateSwapChain`.
  - Fullscreen toggling supports ALT+ENTER and property-triggered toggles.
  - Input bridging: keyboard/mouse converted to GStreamer navigation events.
- **Dependencies**: Win32 APIs, DXGI, WRL, GLib threading/mainloop, GStreamer D3D11 utilities.
- **Integration role**: Primary desktop presentation path for `d3d11videosink`; handles standalone and embedded modes.
- **Risks**:
  - Complex cross-thread/window-proc synchronization; deadlock and ordering hazards are explicitly worked around but still sensitive.
  - Subclassing external WndProc is intrusive; cleanup failures can leave host window state altered.
  - Overlay/internal HWND lifecycle under rapid state changes is a high-risk area.
- **Study notes**: This is the most behavior-heavy backend; trace `prepare/unprepare`, subclass attach/detach, and custom messages first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11window_win32.h`
- **Purpose**: Type declaration and public constructors/helpers for Win32 backend.
- **Important symbols/config**: `gst_d3d11_window_win32_new(device, handle)`, `gst_d3d11_window_win32_get_internal_hwnd(window)`.
- **Dependencies**: Base window type, Win32 HWND type.
- **Integration role**: Public creation/accessor API for desktop backend.
- **Risks**: `get_internal_hwnd` consumers must handle NULL during teardown/setup.
- **Study notes**: Minimal header, major behavior in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11winrtcapture.cpp`
- **Purpose**: Windows Graphics Capture (WGC) implementation of `GstD3D11ScreenCapture`.
- **Important symbols/config**:
  - Dynamic symbol loader (`gst_d3d11_winrt_capture_load_library`) for `d3d11.dll`, `combase.dll`, `user32.dll`.
  - WinRT object graph: capture item (monitor/window) -> Direct3D device interop -> free-threaded frame pool -> capture session.
  - Worker thread with COM init (`RoInitialize`), GLib loop, optional hidden window + WinEvent hook to detect target window destruction.
  - `do_capture`: polls `TryGetNextFrame`, handles size changes (`Recreate` frame pool), optional cursor/border control, copies crop box region into output texture.
- **Dependencies**: WRL, WinRT Capture/Direct3D11 interop APIs, DWM API, optional `winmm` timing, GLib/GStreamer D3D11 capture base.
- **Integration role**: Desktop capture backend used when WGC is available/enabled; feeds `d3d11screencapturesrc`.
- **Risks**:
  - Many async/lifetime edges (window close, COM objects, hidden-window event path).
  - Poll-and-wait loop can time out to expected-error path; upstream must handle gracefully.
  - Potential bug: on texture resize path, `self->capture_height = self->capture_height;` appears self-assignment instead of using new height.
  - Requires correct DPI-awareness handling for client-area cropping offsets.
- **Study notes**: Key flow is `configure -> thread loop -> do_capture`; inspect size/crop logic carefully for correctness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11winrtcapture.h`
- **Purpose**: Type declaration and factory API for WinRT capture backend.
- **Important symbols/config**: `gst_d3d11_winrt_capture_load_library()`, `gst_d3d11_winrt_capture_new(device, monitor, window, client_only)`.
- **Dependencies**: D3D11 screen-capture base class.
- **Integration role**: Entry points used by screen-capture codepath when WGC backend is selected.
- **Risks**: Caller must pass valid monitor/window handles and handle NULL on capability/load failure.
- **Study notes**: Thin API surface, logic in `.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/meson.build`
- **Purpose**: Build orchestration for `gstd3d11` plugin, including conditional sources and feature gates.
- **Important symbols/config**:
  - Source groups: core `d3d11_sources`, UWP app sources, desktop sources, optional `winrtcapture_sources`.
  - Options: `d3d11`, `d3d11-wgc`; platform gates (`host_system == windows`, API partition flags).
  - Capability checks: library/header presence, Windows SDK compile test for WGC interfaces, dependency probing (`runtimeobject`, `dwmapi`, `winmm`).
  - Feature macros: `HAVE_WINMM`, `HAVE_WINRT_CAPTURE`, `GST_USE_UNSTABLE_API`, `COBJMACROS`.
- **Dependencies**: GStreamer deps, D3D11/XVA/shader libs, DirectXMath, optional system libs.
- **Integration role**: Determines which backends/capture modules exist in built binary; directly controls runtime feature availability.
- **Risks**:
  - Build-time compile probe string has a suspicious include typo (comma after `windows.graphics.capture.h>`), may affect detection depending on compiler parsing.
  - Multi-branch option logic can silently omit features if deps are missing.
- **Study notes**: If runtime feature is missing, verify this file’s gate path first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/plugin.cpp`
- **Purpose**: Plugin entrypoint; initializes debug categories, probes adapters/capabilities, registers D3D11 elements/device providers.
- **Important symbols/config**:
  - `plugin_init`: initializes compiler utilities, enumerates DXGI adapters, derives max feature level, registers decoders per-device and other elements.
  - Conditional decoder/deinterlace registration for Windows 8+ and device capability.
  - Registers sink/filter/compositor/ipc elements; registers screen capture elements in non-UWP-only builds.
  - `plugin_deinit`: IPC client cleanup hook.
- **Dependencies**: GStreamer plugin API, D3D11 device/decoder utilities, DXGI factory enumeration.
- **Integration role**: Top-level binding between compiled modules and GStreamer registry; decides exposed feature set at runtime.
- **Risks**:
  - Element availability is hardware/OS dependent; behavior differs across machines.
  - Returns `TRUE` in many partial-failure paths (plugin loads but with reduced functionality), which can hide missing features unless logs are checked.
- **Study notes**: Use this as runtime feature map; pair with `meson.build` for build-time vs runtime capability analysis.

