# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/gstgdiscreencapsrc.h

Source group: `group-024618-610d3451e67e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/gstdx9screencapsrc.c`
- **Purpose**: Implements `dx9screencapsrc`, a live `GstPushSrc` that captures desktop frames via Direct3D9, with optional region/monitor selection and cursor overlay.
- **Important symbols/configuration**:
  - GObject properties: `monitor`, `cursor`, `x`, `y`, `width`, `height`.
  - Source methods: `get_caps`, `set_caps`, `start`, `stop`, `unlock`, `create`, `fixate`.
  - Global `g_d3d9` singleton-like `IDirect3D9*` with manual `AddRef/Release`.
  - Caps emitted: `video/x-raw, format=BGRx`, variable size/framerate range.
  - Deprecated warning on Windows 8+ recommending `d3d11screencapturesrc`.
- **Dependencies**: GStreamer base/video APIs, Win32 APIs, Direct3D9 (`d3d9.h`), `versionhelpers.h`.
- **Integration role**: One of two source elements registered by the `winscreencap` plugin; intended as legacy DX9 backend.
- **Risks/edge cases**:
  - `stop()` releases only `surface`, not `d3d9_device`; repeated start/stop on same instance can leak/recreate device state.
  - Global `g_d3d9` pointer lifecycle is not explicitly synchronized across concurrent instance init/dispose.
  - Region validation uses `<` bounds checks, so exact-edge crops are rejected and reset to full screen.
  - Pad template advertises `BGR`, while runtime caps are `BGRx` (negotiation assumptions depend on template expansion semantics).
  - Full-frame `GetFrontBufferData` + CPU copy per frame is expensive.
- **Study notes**:
  - Timing model is clock-driven frame pacing (`frame_number`, `clock_id`, unlock unschedule path).
  - Cursor drawing is done onto captured surface DC before `LockRect` copy.
  - Buffer payload is tightly packed row copy from DX pitch to `width*4`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/gstdx9screencapsrc.h`
- **Purpose**: Declares `GstDX9ScreenCapSrc` type and runtime state layout.
- **Important symbols/configuration**:
  - Type macros for GObject casting/checking.
  - State fields: capture region props, framerate numerators/denominators, `screen_rect/src_rect`, `frame_number`, `clock_id`.
  - DX resources: `D3DDISPLAYMODE`, `IDirect3DSurface9*`, `IDirect3DDevice9*`, `MONITORINFO`.
- **Dependencies**: `d3d9.h`, `gstpushsrc`, shared plugin header `gstwinscreencap.h`.
- **Integration role**: Contract between class implementation and plugin registration unit.
- **Risks/edge cases**:
  - Resource ownership is manual; correctness depends on `start/stop/dispose` ordering.
- **Study notes**:
  - Struct mirrors create-loop needs closely; useful for tracing frame timing and cleanup behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/gstgdiscreencapsrc.c`
- **Purpose**: Implements `gdiscreencapsrc`, a live `GstPushSrc` desktop capture source using Win32 GDI (`BitBlt` + DIB section), with optional cursor drawing.
- **Important symbols/configuration**:
  - Same property set as DX9 backend: `monitor`, `cursor`, `x/y/width/height`.
  - Bitmap setup in `set_caps`: top-down 24-bit `BITMAPINFO` (`biHeight` negative, `biBitCount=24`).
  - Runtime caps: `video/x-raw, format=BGR`.
  - Deprecated warning on Windows 8+ recommending `d3d11screencapturesrc`.
- **Dependencies**: GStreamer base/video, Win32 GDI APIs, shared helper `gst_win32_get_monitor_rect`.
- **Integration role**: Legacy non-DX source alternative within same plugin.
- **Risks/edge cases**:
  - `gst_object_unref(clock)` is unconditional in `create`; if no clock is returned, this is unsafe.
  - `set_property(monitor)` validates against current monitor count only at set-time; later topology changes are not revalidated here.
  - No explicit stop hook; GDI resources are mainly recreated in `set_caps` and finalized in `dispose`.
  - CPU memory copy per frame (`memcpy` from DIB to GstBuffer) can be costly.
- **Study notes**:
  - Capture pipeline: `BitBlt` desktop -> optional cursor draw via `DrawIconEx` -> buffer copy.
  - Uses same frame pacing/unlock scheme as DX9 source.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/gstgdiscreencapsrc.h`
- **Purpose**: Declares `GstGDIScreenCapSrc` type and GDI-specific state.
- **Important symbols/configuration**:
  - GObject type macros.
  - Capture props + timing fields (`rate_*`, `frame_number`, `clock_id`).
  - GDI resources: `BITMAPINFO`, `BYTE *dibMem`, `HBITMAP`, `HDC memDC`.
- **Dependencies**: GStreamer core/base, shared Windows helper header.
- **Integration role**: Shared ABI/header for `gstgdiscreencapsrc.c` and plugin registration unit.
- **Risks/edge cases**:
  - Manual Win32 handle lifecycle requires strict cleanup paths.
- **Study notes**:
  - `biHeight` sign convention (negative for top-down) is central to row-order correctness.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/gstwinscreencap.c`
- **Purpose**: Plugin entrypoint for `winscreencap`; registers both `gdiscreencapsrc` and `dx9screencapsrc`, and provides monitor-rectangle helper.
- **Important symbols/configuration**:
  - `gst_win32_get_monitor_rect(index, rect)` implemented via `EnumDisplayMonitors`.
  - `plugin_init()` registers two elements at `GST_RANK_NONE`.
  - `GST_PLUGIN_DEFINE(...)` metadata ties into GStreamer plugin loader.
- **Dependencies**: GStreamer plugin API, Win32 monitor enumeration.
- **Integration role**: Glue module linking element classes into one loadable plugin.
- **Risks/edge cases**:
  - `gst_win32_get_monitor_rect` does not bounds-check `index` before `data[index]` access.
  - Helper allocates temporary array sized by `SM_CMONITORS`; failure falls back to zeroed rect.
- **Study notes**:
  - Typo `_diplay_monitor_enum` is cosmetic; callback logic itself is straightforward.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/gstwinscreencap.h`
- **Purpose**: Shared header exposing Windows includes and monitor-rect helper declaration.
- **Important symbols/configuration**:
  - `gst_win32_get_monitor_rect (UINT index, RECT *rect)`.
- **Dependencies**: `windows.h`, `glib.h`, `gst/gst.h`.
- **Integration role**: Common dependency for both capture backends and plugin C file.
- **Risks/edge cases**:
  - None beyond helper behavior implemented in `.c`.
- **Study notes**:
  - Minimal cross-file contract; useful starting point when tracing monitor selection flow.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/winscreencap/meson.build`
- **Purpose**: Build definition for `gstwinscreencap` plugin on Windows.
- **Important symbols/configuration**:
  - Source/header lists feed both compilation and plugin docs map (`plugin_sources`).
  - Early `subdir_done()` on non-Windows or disabled option.
  - Library checks: required `d3d9`, `gdi32`; optional `windowscodecs`, `dxguid` (declared but unused here).
  - Header check: `d3d9.h` required when option explicitly enabled.
- **Dependencies**: Meson `cc.find_library`, GStreamer deps (`gstbase_dep`, `gstvideo_dep`), plugin install dir variables.
- **Integration role**: Controls whether plugin is built/installed and linked into gst-plugins-bad output.
- **Risks/edge cases**:
  - Build silently skips plugin if deps not found and option is auto (non-enabled).
  - Optional deps are probed but not wired into target dependencies in this file.
- **Study notes**:
  - Good place to confirm platform gating and linkage assumptions before debugging runtime plugin availability.

