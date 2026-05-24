# Research: sources/desktop/gtk/gdk/win32/gdkdevicemanager-win32.c

Source group: `group-010482-230ff391d125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevicemanager-win32.c`
- **Purpose:** Win32 `GdkDeviceManager` implementation that creates core/system pointer+keyboard devices, initializes tablet input backends (WinPointer or Wintab), and translates Wintab messages into `GdkEvent`s.
- **Important symbols/config:** `GdkDeviceManagerWin32` GObject type; `wintab_items` (dynamic Wintab API table + contexts + hidden surface); env var `GDK_WIN32_TABLET_INPUT_API` (`none|wintab|winpointer`); delayed init via `wintab_default_display_notify_cb`.
- **Wintab packet model:** `PACKETDATA` includes context/cursor/buttons/x/y/pressure/orientation; `decode_tilt()` converts azimuth/altitude to GDK x/y tilt in `[-1000,1000]`.
- **Dependencies:** Win32 APIs (`LoadLibraryA`, `GetProcAddress`, key state APIs), Wintab (`WTInfo*`, `WTOpenA`, `WTPacket`, `WTOverlap`), GDK internals (`_gdk_device_add_axis`, `_gdk_device_virtual_set_active`, seat APIs, event constructors).
- **Integration role:** Central input bridge for Win32 display; hooks into display startup (`constructed`), seat creation, pointer arbitration (`input_ignore_core`), and Wintab message handling (`gdk_wintab_make_event`).
- **Risk points:** Complex proximity/accounting (`dev_entered_proximity` vs `input_ignore_core`) can desync on unusual device mixes; Wintab init has many early returns and partial state paths; hardcoded Wacom physid filter may be vendor-specific.
- **Quality notes:** `num_axes` is declared outside cursor loop and not reset per cursor before building `last_axis_data` (possible size mismatch/over-allocation logic bug). Debug helpers (`print_cursor`) allocate buffers without visible frees (debug-only leak risk).
- **Study notes:** Trace event path `WT_PACKET/WT_CSRCHANGE/WT_PROXIMITY` and how virtual core pointer switches between system pointer and tablet device.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevicemanager-win32.h`
- **Purpose:** Private struct/interface definition for Win32 device manager and exported Wintab helpers.
- **Important symbols:** `struct _GdkDeviceManagerWin32` fields for logical devices, fake physical devices, tablet device lists (`winpointer_devices`, `wintab_devices`), Wintab state (`dev_entered_proximity`, `wintab_items`), and WinPointer bookkeeping.
- **Dependencies:** GObject, `GdkDisplay`, `GdkDevice`, Win32 types (`HWND`, `POINT`, `LONG`), forward-declared `wintab_items`.
- **Integration role:** Shared state contract used by input/event subsystems; ties both Wintab and WinPointer implementations to one manager instance.
- **Risk points:** State is highly mutable and cross-cutting (core pointer ignore counters, last touch/time fields), making ordering/thread assumptions important.
- **Study notes:** Read alongside `gdkinput-winpointer.*` and `gdkdevicemanager-win32.c` to understand which fields are owned by which backend path.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdisplay-win32.c`
- **Purpose:** Win32 `GdkDisplay` backend implementation: display open/init lifecycle, monitor tracking, cursor theme handling, message filters, HiDPI setup, graphics backend (D3D/DComp/WGL/EGL) initialization.
- **Important symbols/config:** `_gdk_win32_display_open`; monitor refresh logic (`gdk_win32_display_init_monitors`); hidden display-change HWND; env/config gates `GDK_DISABLE` (D3D11/D3D12 features), `GDK_DEBUG=DCOMP`, `GDK_WIN32_DISABLE_HIDPI`, `GDK_WIN32_PER_MONITOR_HIDPI`.
- **Dependencies:** Win32 windowing and DPI APIs, DXGI/D3D11/D3D12/DComp COM APIs, optional EGL, GDK monitor/cursor/drag/input subsystems.
- **Integration role:** Root orchestration point for all Win32 backend subsystems: events, device manager creation, DnD init, clipboard, rendering devices, cursor infrastructure.
- **Risk points:** COM/device fallback matrix is complex; partial initialization is tolerated and can change renderer capabilities at runtime. `gdk_win32_display_find_matching_monitor()` unrefs `m` before compare/use (lifetime misuse risk). `dispose()` clears `d3d12` and `dxgi_factory` but not clearly `d3d11`/`dcomp` here (check elsewhere for cleanup symmetry).
- **Study notes:** Follow startup order in `_gdk_win32_display_open()` and compare against `finalize()` to verify resource pairing. HiDPI path has many compatibility branches worth testing across OS versions.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdisplay-win32.h`
- **Purpose:** Private Win32 display struct/type declarations and backend-specific state containers.
- **Important symbols:** `GdkWin32Display` fields for monitors, pointer/cb-dnd/device manager, D3D/DComp handles, GL/EGL capability flags, DPI function pointers (`GdkWin32User32DPIFuncs`), tablet API selection enum.
- **Dependencies:** GDK private headers, Win32 DPI/TSF, DXGI/D3D, optional EGL, Win32 cursor internals.
- **Integration role:** Shared ABI between display implementation and many Win32 backend modules (input, DnD, cursor, rendering, monitor logic).
- **Risk points:** Large mutable struct with lifetime-sensitive COM/raw pointers; correctness depends on strict init/dispose sequencing.
- **Study notes:** Use this header as the field map when reading `gdkdisplay-win32.c`, `gdkdrag-win32.c`, and input modules.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdrag-win32.c`
- **Purpose:** Win32 source-side drag-and-drop backend built on OLE (`IDropSource`, `IDataObject`, `IEnumFORMATETC`) with GTK event integration and a dedicated DnD thread.
- **Important symbols/config:** `GdkWin32Drag`; queue item types (`DO_DRAG_DROP`, `GET_DATA`, `GIVE_FEEDBACK`, `UPDATE_DRAG_STATE`); `source_drag_context`, `data_object`; `_gdk_win32_dnd_thread_main`; `_gdk_win32_surface_drag_begin`.
- **Dependencies:** OLE/COM (`DoDragDrop`, interface vtables), GLib threading (`GAsyncQueue`, idles), GTK DnD APIs (`gdk_drag_*`), Win32 messaging (`PostThreadMessage`), clipdrop format mapping/transmutation helpers.
- **Integration role:** Bridges GTK drag lifecycle to Windows-managed OLE DnD while keeping GTK main-thread ownership; synchronizes state between DnD thread and UI thread.
- **Risk points:** Cross-thread queue protocol is intricate; stalled main loop can block `idataobject_getdata` (30s timeout path). Lifetime safety relies on manual refcount/idle cleanup; easy to regress with ordering changes.
- **Study notes:** Key control path: `gdk_win32_drag_handle_event()` updates util state -> queued to DnD thread -> COM callbacks (`QueryContinueDrag`/`GiveFeedback`) consume updates.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdrop-win32.c`
- **Purpose:** Win32 target-side drop backend implementing `IDropTarget`, creating `GdkDrop` on enter, updating motion/status, reading dropped data, and finishing action negotiation.
- **Important symbols/config:** `GdkWin32Drop`; `drop_target_context`; `_gdk_win32_surface_register_dnd()`/`_unregister_dnd()`; `gdk_win32_drop_read_async/read_finish`; action conversion helpers (`drop_effect_for_actions`, `actions_for_drop_effects`, `get_user_action`).
- **Dependencies:** OLE/COM drop target APIs, GTK drop APIs (`gdk_drop_emit_*`), clipdrop format mapping/transmutation, Win32 coordinate conversion.
- **Integration role:** Receives Windows drag events and turns them into GTK `enter/motion/drop/leave` flow; maps MIME <-> Win32 clipboard formats and returns correct OLE effect.
- **Risk points:** `while (!drop_finished) g_main_context_iteration(NULL, FALSE);` introduces re-entrancy/busy-loop risk. Data path assumes `TYMED_HGLOBAL` handling; unsupported storage types are not generalized.
- **Study notes:** For interoperability debugging, inspect `query_object_formats()` and `droptarget_w32format_contentformat_map`; this is where format capability decisions are made.

