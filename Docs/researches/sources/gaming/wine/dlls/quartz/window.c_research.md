# Research: sources/gaming/wine/dlls/quartz/window.c

Source group: `group-019356-a84a36ba75dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/quartz/window.c`

**Purpose**
- Implements shared DirectShow window-control logic for Quartz renderer filters, covering `IVideoWindow` and `IBasicVideo`.
- Bridges COM-facing video/window APIs to a real Win32 window (`HWND`) and renderer-specific hooks (`video_window_ops`).

**Important symbols and configuration**
- `WM_QUARTZ_DESTROY`: custom message (`WM_USER + WM_DESTROY`) used for controlled teardown.
- `class_name = L"wine_quartz_window"`: Win32 class registered/unregistered by this module.
- `WndProcW()`: central message handler.
- `video_window_create_window()`, `video_window_init()`, `video_window_cleanup()`, `video_window_unregister_class()`: lifecycle functions.
- COM/dispatch plumbing:
- `BaseControlWindowImpl_*` methods for `IVideoWindow`.
- `basic_video_*` methods + `basic_video_vtbl` for `IBasicVideo`.
- Automation/type info via `strmbase_get_typeinfo(IVideoWindow_tid / IBasicVideo_tid, ...)`.
- Key state fields used from `struct video_window`: `hwnd`, `hwndOwner`, `hwndDrain`, `src`, `dst`, `default_dst`, `AutoShow`, `pFilter`, `pPin`, `ops`.

**Dependencies**
- Win32 windowing APIs (`RegisterClassW`, `CreateWindowExW`, `SetWindowPos`, `SetWindowLongPtrW`, `SendMessageW`, etc.).
- DirectShow/COM types and interfaces (`IVideoWindow`, `IBasicVideo`, `IFilterGraph`, `IMediaEventSink`, `AM_MEDIA_TYPE`, `VIDEOINFOHEADER/2`).
- Quartz internal abstractions (`strmbase_filter`, `strmbase_pin`, `video_window_ops`, `quartz_private.h`).

**Integration role**
- Acts as reusable base behavior for renderer filters that expose `IVideoWindow`/`IBasicVideo`.
- Delegates COM identity/refcount to `pFilter->outer_unk` (aggregation model).
- On `WM_CLOSE`, hides window and emits `EC_USERABORT` to graph event sink.
- Forwards input messages to `hwndDrain` when configured.
- Maintains source/destination rectangles for rendering and exposes defaults/current values to clients.
- Uses `ops->get_default_rect()` and `ops->get_current_image()` for renderer-specific data.

**Risks / gaps**
- Multiple methods are stubs or unimplemented: background palette, border color semantics, cursor hide state, restore position, fullscreen mode.
- `put_WindowStyleEx()` treats `SetWindowLongW(...)=0` as failure; this is ambiguous if previous style was legitimately `0` (Win32 idiom usually requires `SetLastError(0)` before call).
- Source-rectangle bounds checks use raw `biHeight` in places; top-down DIB (`biHeight < 0`) handling may be inconsistent vs methods that use `abs()`.
- Some getters don’t consistently gate on connection state (`pPin->peer`), relying on media type validity assumptions.
- `WndProcW` uses extra window bytes slot `0` for `video_window*`; correctness depends on class registration (`cbWndExtra`) and initialization order.

**Study notes**
- Read in this order for behavior mapping: `video_window_init()` -> `video_window_create_window()` -> `WndProcW()` -> `BaseControlWindowImpl_*` -> `basic_video_*` -> `video_window_cleanup()`.
- Pay attention to “native compatibility” comments (focus behavior on reparent, avoiding `WM_PARENTNOTIFY` deadlock path, documented forwarded owner messages).
- `default_dst` is a key mode flag: when true, `WM_SIZE` recomputes destination from client rect; any explicit destination setter flips it off until reset.

