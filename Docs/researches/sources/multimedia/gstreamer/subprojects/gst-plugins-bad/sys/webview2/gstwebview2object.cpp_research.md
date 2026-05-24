# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/webview2/gstwebview2object.cpp

Source group: `group-024614-34fc0de28843`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstwebview2object.cpp`
- Purpose: Implements `GstWebView2Object`, the Windows/WebView2 engine wrapper that owns a dedicated thread, COM/WinRT setup, WebView2 composition controller, Windows Graphics Capture session, and frame handoff into D3D11 textures.
- Important symbols/configuration: `GstWebView2Item` (core COM callback object), `WebView2State` (`INIT/RUNNING/EXIT`), `GstWebView2ObjectPrivate` (thread/queue/texture/state), `DEFAULT_WIDTH/DEFAULT_HEIGHT`, `CHECK_HR_AND_RETURN`, event handlers (`NaviEventHandler`, `UpdateSizeHandler`, `UpdateLocationHandler`).
- Dependencies: WebView2 (`ICoreWebView2*`), WinRT Composition/Capture (`ICompositor`, `IDirect3D11CaptureFramePool`), DispatcherQueue (`IDispatcherQueue`), GStreamer D3D11 (`GstD3D11Device`), Win32 window/message loop APIs.
- Integration role: Receives location/script/size/navigation events from `webview2src`; captures rendered visual frames asynchronously; exposes `gst_webview2_object_do_capture()` for the src element to copy into downstream buffers.
- Risks:
  - `gst_webview2_object_constructed()` uses `while (!priv->state != WEBVIEW2_STATE_INIT)`: logically works for current enum values but is fragile/confusing.
  - `gst_webview2_object_send_event()` assumes non-null object; callers must guard correctly.
  - Keyboard navigation events are explicitly unimplemented (`FIXME`), so input support is partial.
  - Shutdown uses `CloseWindow(hwnd)` for a message window; lifecycle correctness is less explicit than `DestroyWindow`.
- Study notes: Core flow is `thread start -> dispatcher queue -> WebView2 env/controller -> capture frame callback -> condition_variable wake -> do_capture copy path`.

## `gstwebview2object.h`
- Purpose: Public C/C++ bridge API for the WebView2 engine object used by the source element.
- Important symbols/configuration: Final GObject type `GstWebView2Object`; APIs for create, set location/script, resize, send navigation event, capture, and flush control.
- Dependencies: GStreamer core/video, GStreamer D3D11, D3D11.4 (`ID3D11DeviceContext4`, `ID3D11Fence`), C++ `std::string`.
- Integration role: Contract boundary between element logic (`gstwebview2src`) and platform/WebView2 internals (`gstwebview2object.cpp`).
- Risks: API naming typo asymmetry (`gst_webview_object_update_size` missing `2`) can mislead greps/refactors.
- Study notes: Header is intentionally small; behavior and threading guarantees are defined in `.cpp`.

## `gstwebview2src.cpp`
- Purpose: Implements `webview2src` (`GstBaseSrc`) that produces BGRA video frames from WebView2-rendered content, with D3D11/D3D12/system-memory output paths.
- Important symbols/configuration:
  - Properties: `adapter`, `location`, `processing-deadline`, `javascript`, `user-data-folder`.
  - Caps: BGRA in D3D11 memory, D3D12 memory, or system memory.
  - `GstWebView2SrcPrivate`: device handles, fences, staging texture, frame timing state, script/location state.
  - URI handler: supports `web+http` / `web+https`.
- Dependencies: GStreamer base/video/d3d11/d3d12, WRL COM interfaces, `gstwebview2object`.
- Integration role: Top-level plugin element lifecycle (`start/stop/unlock/query/create`) and buffer allocation negotiation with downstream pools; delegates page rendering/capture to `GstWebView2Object`.
- Risks:
  - Likely bug: `gst_webview2_src_event()` uses `if (priv->object || GST_EVENT_TYPE(event) == GST_EVENT_NAVIGATION)` then unconditionally calls `gst_webview2_object_send_event(priv->object, ...)`; null `priv->object` + navigation event can crash.
  - Likely bug: `PROP_USER_DATA_FOLDER` getter returns `priv->script` instead of `priv->user_data_folder`.
  - Typo in property description (“nevigation”) and function name `gst_win32_video_src_get_property` (legacy naming noise).
  - CPU fallback path is expensive (staging readback + row copy), may bottleneck high resolutions/framerates.
- Study notes: Copy path selection logic is important: prefer zero-copy D3D11, then D3D12 interop with shared fence, else CPU staging.

## `gstwebview2src.h`
- Purpose: Declares final `GstWebView2Src` type.
- Important symbols/configuration: `GST_TYPE_WEBVIEW2_SRC`, `G_DECLARE_FINAL_TYPE(..., GstBaseSrc)`.
- Dependencies: GStreamer core/video/base/d3d11 headers.
- Integration role: Public element type declaration used by plugin registration.
- Risks: None in this file itself.
- Study notes: All behavior is in `.cpp`; header is boilerplate type surface.

## `meson.build`
- Purpose: Build gating and library definition for the WebView2 plugin.
- Important symbols/configuration:
  - Sources/headers list and plugin-doc source registration.
  - Hard gates: Windows only, MSVC only, non-UWP only, requires `gstd3d11` + `gstd3d12`.
  - Windows 10 targeting adjustment (`WINVER/_WIN32_WINNT` bump) when needed.
  - Required libs: `dwmapi`, `dcomp`, `runtimeobject`, `coremessaging`.
  - SDK resolution: prefer static loader + headers, else `dependency('webview2', fallback: ['webview2', 'webview2_dep'])`.
- Dependencies: Meson compiler checks, Windows SDK headers/libs, GStreamer deps.
- Integration role: Ensures plugin is only built in compatible toolchain/runtime environments and links all Windows/WebView2 requirements.
- Risks:
  - Very strict platform/toolchain constraints reduce portability.
  - The Windows Graphics Capture compile probe is a single gate; if probe text is wrong, plugin is skipped.
- Study notes: This file explains most “why plugin is missing” cases during configure.

## `plugin.cpp`
- Purpose: GStreamer plugin entrypoint and element registration.
- Important symbols/configuration: `plugin_init()` registers `webview2src` with `GST_RANK_MARGINAL`; `GST_PLUGIN_DEFINE(...)` metadata.
- Dependencies: GStreamer plugin API, `gstwebview2src.h`, `gstwebview2object.h`.
- Integration role: Makes the element discoverable by GStreamer (`webview2src` factory).
- Risks: Minimal; no complex logic beyond registration.
- Study notes: If plugin loads but element is absent, check this registration path and type init/link issues.

