# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/winrt/gstglwindow_winrt_egl.cpp

Source group: `group-024763-8470adadee11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstglwindow_winrt_egl.cpp`

- **Purpose**
  - Implements `GstGLWindowWinRTEGL`, a WinRT-specific `GstGLWindow` backend for EGL/ANGLE.
  - Bridges GStreamer GL window lifecycle to WinRT UI objects (`ICoreWindow` or `ISwapChainPanel`) and resize events.

- **Important symbols / configuration**
  - `DEFAULT_ASYNC_TIMEOUT` (15s): max wait for UI-thread-dispatched operations.
  - `run_async(...)`: helper to run COM callbacks on `ICoreDispatcher`, synchronizing with an event for cross-thread calls.
  - `GstGLWindowWinRTEGLResizeHandler`: owns native-type detection, resize handler registration/unregistration, size queries, and thread-access checks.
  - `CoreResizeHandler` / `PanelResizeHandler`: COM event handlers forwarding size changes to `gst_gl_window_winrt_egl_on_resize`.
  - `get_logical_dpi()` + `dip_to_pixel()`: convert CoreWindow DIPs to pixels.
  - Overridden `GstGLWindowClass` vfuncs: `get_display`, `get_window_handle`, `set_window_handle`, `show`, `quit`.

- **Dependencies**
  - GStreamer GL types (`GstGLWindow`, `GstGLDisplay`, resize callbacks).
  - EGL integration (`EGLNativeWindowType`, EGL display type checks).
  - WinRT/WRL COM APIs: XAML, CoreWindow, dispatcher, display DPI, event tokens.
  - Win32 sync primitives (`CreateEventEx`, `WaitForSingleObjectEx`).

- **Integration role**
  - Created via `gst_gl_window_winrt_egl_new()` only when display supports `GST_GL_DISPLAY_TYPE_EGL`.
  - Accepts app-provided native handle (`IInspectable*` cast in `set_window_handle`), installs resize listeners, and propagates `gst_gl_window_resize(...)` into GL stack.
  - `quit()` adds a safety warning when shutdown is initiated on UI thread due to ANGLE/egl teardown threading constraints.

- **Risks / caveats**
  - Raw `GstGLWindow*` listener stored in COM handlers; correctness depends on timely handler unregistration during dispose.
  - Async unregister paths ignore failures; potential silent cleanup issues.
  - Timeout failures collapse to `E_FAIL`, reducing diagnosability.
  - Size conversion differs by native type (CoreWindow DPI-converted, SwapChainPanel direct cast), which may be subtle on high-DPI scenarios.
  - `quit()` only warns on risky UI-thread shutdown; does not enforce safe threading.

- **Study notes**
  - Follow call chain around context teardown (`gst_gl_context_egl_destroy_context` / `eglDestroySurface`) to understand the deadlock warning rationale.
  - Compare WinRT EGL behavior with other platform backends for lifecycle/threading symmetry.
  - Validate how app code passes the native handle and on which thread `set_window_handle`/`quit` are called.

## `gstglwindow_winrt_egl.h`

- **Purpose**
  - Declares the public GObject type and constructor for WinRT EGL window backend.

- **Important symbols / configuration**
  - Type macros for `GST_TYPE_GL_WINDOW_WINRT_EGL` and casting/type checks.
  - `struct _GstGLWindowWinRTEGL`:
    - Inherits `GstGLWindow`.
    - Stores `EGLNativeWindowType window` (documented as WinRT `IInspectable`-compatible handle).
    - Holds private data pointer and ABI padding.
  - Constructor: `gst_gl_window_winrt_egl_new(GstGLDisplay *display)`.

- **Dependencies**
  - `gst/gl/gl.h` (GL/GObject types).
  - `gst/gl/egl/gstegl.h` (EGL native window type).

- **Integration role**
  - Provides the ABI boundary used by the GL subsystem to instantiate/use WinRT EGL windows.
  - Keeps implementation details private via `GstGLWindowWinRTEGLPrivate`.

- **Risks / caveats**
  - Header comment allows `IPropertySet`, but current `.cpp` only accepts `ICoreWindow` and `ISwapChainPanel`; possible doc/behavior drift.
  - Macro `GST_GL_WINDOW_WINRT_EGL_GET_CLASS` uses `GstGLWindowWinRTEGL_Class` token spelling, worth verifying for consistency/usage impact.

- **Study notes**
  - Check callers for actual handle types passed at runtime.
  - Confirm whether `IPropertySet` support is expected elsewhere or obsolete comment text.

