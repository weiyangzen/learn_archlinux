# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/mediafoundation/gstwin32devicewatcher.cpp

Source group: `group-024575-3a5709979ada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## 1) `gstwin32devicewatcher.cpp`
- **Purpose:** Implements a `GstObject` that runs a dedicated GLib main-context thread with a hidden message-only Win32 window to receive `WM_DEVICECHANGE` and forward device-change events to caller callbacks.
- **Important symbols/config:** `GstWin32DeviceWatcher` fields (`thread`, `context`, `loop`, `hwnd`, `device_notify`, `callbacks`), `window_proc`, `create_hwnd`, `gst_win32_device_watcher_start/stop`, `RegisterDeviceNotificationW` with `DEVICE_NOTIFY_WINDOW_HANDLE`, class name `"GstWin32DeviceWatcher"`, window prop key `"gst-win32-device-watcher"`.
- **Dependencies:** GLib threading/synchronization (`GMutex`, `GCond`, `GMainLoop`, `g_main_context_invoke`), GStreamer object/debug APIs, Win32 messaging (`CreateWindowExA`, `PeekMessage`, `DispatchMessage`), device-broadcast APIs (`dbt.h`).
- **Integration role:** Desktop-side device hotplug watcher used by MediaFoundation capture/device discovery paths to react to hardware arrival/removal without blocking pipeline threads.
- **Risks:** `callbacks.device_changed` is invoked without null-function check; `finalize` only warns if called from watcher thread and skips join/unref in that path; lifecycle correctness depends on context thread reaching invoke callbacks.
- **Study notes:** Trace where callback table is built/owned; verify stop/unref ordering at plugin/device-provider teardown; confirm no caller passes empty callback struct.

## 2) `gstwin32devicewatcher.h`
- **Purpose:** Public API/type declaration for the Win32 watcher object and its callback contract.
- **Important symbols/config:** `GST_TYPE_WIN32_DEVICE_WATCHER`, `GstWin32DeviceWatcherCallbacks::device_changed`, constructor `gst_win32_device_watcher_new(device_type, class_guid, callbacks, user_data)`, control methods `start/stop`.
- **Dependencies:** `gst/gst.h`, `windows.h`, Win32 `WPARAM/LPARAM/GUID/DWORD` types.
- **Integration role:** Boundary header consumed by desktop MediaFoundation components needing device-change notifications.
- **Risks:** Header-level contract allows non-null struct with null function pointer; runtime code currently assumes function exists.
- **Study notes:** Check all call sites enforce callback function pointer presence before constructing watcher.

## 3) `mediacapturewrapper.cpp`
- **Purpose:** WinRT `MediaCapture` helper that enumerates `MediaFrameSourceGroup`, selects a source/format, initializes `IMediaCapture`, configures `IMediaFrameReader`, and forwards frame/error callbacks.
- **Important symbols/config:**  
  `GstWinRTMediaDescription` (`source_id_`, `subtype_`, `caps_`, `Fill`, `IsValid`),  
  `GstWinRTMediaFrameSourceGroup` (`Fill`, `Contain`, `source_list_`),  
  `MediaCaptureWrapper` methods (`EnumrateFrameSourceGroup`, `SetSourceGroup`, `SetMediaDescription`, `StartCapture`, `StopCapture`, `mediaCaptureInitPre/Post`, `onFrameArrived`, `onCaptureFailed`),  
  subtype map in `gst_media_capture_subtype_to_video_format` (RGB32/ARGB32/RGB24/NV12/YV12/IYUV/I420/YUY2),  
  format selection rule including special I420/IYUV handling.
- **Dependencies:** WRL/WinRT COM (`ComPtr`, `HString`, `IAsyncAction`, `IAsyncOperation`), Windows Media Capture/Frames APIs, helper async utilities (`AsyncOperations.h` with `SyncWait`, `StartAsyncThen`), GStreamer caps/video-info utilities, comparator from `gstmfsourceobject`.
- **Integration role:** UWP/App-partition capture backend used by MediaFoundation source element path (`gstmfcapturewinrt.cpp` side), translating WinRT device formats into GStreamer caps and runtime frame callbacks.
- **Risks:** `mediaCaptureInitPost` ends with `return S_OK` even after failures (error status not propagated directly); `openMediaCapture` waits with single `if` not predicate loop (spurious wake risk); only color video is handled (audio/depth/IR unsupported); subtype mapping is incomplete by design.
- **Study notes:** Follow `AsyncOperations.h` behavior to confirm failure propagation semantics; inspect caller logic for retries/fallback when no matching `IMediaFrameFormat`; verify thread-affinity assumptions when dispatcher is absent.

## 4) `mediacapturewrapper.h`
- **Purpose:** Declares WinRT capture wrapper classes, data models, and callback interface used by MediaFoundation UWP capture path.
- **Important symbols/config:** `GstWinRTMediaDescription`, `GstWinRTMediaFrameSourceGroup`, `MediaCaptureWrapperCallbacks` (`frame_arrived`, `failed`), `MediaCaptureWrapper` API and private init/start/stop/event methods, helpers `FindCoreDispatcherForCurrentThread`, `WinRTCapsCompareFunc`.
- **Dependencies:** GStreamer core, WRL/corewrappers, WinRT capture/frame/imaging headers, STL containers/synchronization.
- **Integration role:** Shared contract between WinRT capture implementation units and higher-level source object logic.
- **Risks:** API naming typos (`Enumrate...`) and comments indicate evolving design; callback interface exposes raw COM pointers, so ownership/threading expectations must be respected by consumers.
- **Study notes:** Validate copy/assignment semantics for `GstCaps*` and `HString` in all container use; map callback threading model to downstream buffer creation path.

## 5) `meson.build`
- **Purpose:** Build-time feature gating and library assembly for `gstmediafoundation` plugin across Desktop Win32 and WinRT App partitions.
- **Important symbols/config:** source sets (`mf_sources`, `mf_desktop_sources`, `mf_app_sources`), options and probes (`mediafoundation` option, `winapi_desktop`, `winapi_app`, `have_mf_d3d11`), generated config defines (`GST_MF_WINAPI_APP`, `GST_MF_WINAPI_DESKTOP`, `GST_MF_HAVE_D3D11`), optional deps (`runtimeobject`, `gstwinrt_dep`, `gstd3d11_dep`), compile flags (`-DCOBJMACROS`, `/Zc:twoPhase-`, optional `-DGST_USE_UNSTABLE_API`).
- **Dependencies:** MediaFoundation libs (`mf`, `mfplat`, `mfreadwrite`, `mfuuid`, `strmiids`, `ole32`), Windows headers, optional D3D11 and GstWinRT integration deps.
- **Integration role:** Decides whether desktop watcher (`gstwin32devicewatcher.cpp`) and WinRT wrapper (`mediacapturewrapper.cpp`) are compiled, and exposes feature macros consumed in C/C++ sources.
- **Risks:** Complex partition/dependency matrix can silently disable capabilities when optional probes fail; D3D11 interop intentionally desktop-only and header-sensitive.
- **Study notes:** Correlate generated `gstmfconfig.h` with `#if` branches in runtime code; verify CI coverage for desktop-only, app-only, and dual-partition builds.

## 6) `plugin.cpp`
- **Purpose:** MediaFoundation plugin entry point; initializes MF runtime, registers source/device provider and codec elements, and conditionally discovers D3D11-capable devices for encoder variants.
- **Important symbols/config:** `plugin_init`, `plugin_deinit` (`MFShutdown`), debug categories, rank selection (`GST_RANK_PRIMARY+1` for pure app builds), optional `get_d3d11_devices` checks (hardware device, NV12 support, `ExtendedNV12SharedTextureSupported`, `D3D11_FORMAT_SUPPORT_VIDEO_ENCODER`), `GST_PLUGIN_DEFINE`.
- **Dependencies:** MediaFoundation startup/shutdown APIs, GStreamer plugin/element registration APIs, encoder init entrypoints, optional D3D11/GstD3D11/platloader symbols under `GST_MF_HAVE_D3D11`.
- **Integration role:** Central registrar tying all MediaFoundation subcomponents together and handling runtime initialization sequencing.
- **Risks:** If `MFStartup` fails, function returns success (`TRUE`) after warning, so plugin may load without registering expected features; fixed probe loop upper bound (`12`) may miss unusual adapter counts; registration return values are not checked individually.
- **Study notes:** Audit element registration outcomes via `gst-inspect` on representative hardware; review whether partial-init behavior on `MFStartup` failure is intentional for deployment diagnostics.

