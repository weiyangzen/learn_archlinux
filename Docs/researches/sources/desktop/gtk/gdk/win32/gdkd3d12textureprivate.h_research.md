# Research: sources/desktop/gtk/gdk/win32/gdkd3d12textureprivate.h

Source group: `group-010481-fd492f3aedf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gdk/win32/gdkclipdrop-win32.c`
- **Purpose:** Core Win32 clipboard + partial DnD backend engine for GDK; bridges GDK `GdkClipboard` async APIs with Win32 `OpenClipboard`/`SetClipboardData` delayed-render protocol.
- **Important symbols/configuration:**  
  `CLIPBOARD_OPERATION_TIMEOUT` (30s), `CLIPBOARD_RENDER_TIMEOUT` (29s), queue item types (`ADVERTISE/RETRIEVE/STORE`), `GdkWin32ClipboardThread*` structs, `cached_advertisement`, compatibility maps, transmute helpers (`CF_UNICODETEXT`, `CF_TEXT`, `CF_DIB`, `CFSTR_SHELLIDLIST`).
- **Dependencies:** Win32 user/shell APIs (`WM_CLIPBOARDUPDATE`, `WM_RENDERFORMAT`, `GlobalLock`, `RegisterClipboardFormat`, `CIDA` helpers), GLib async/thread primitives (`GAsyncQueue`, `GTask`, idle/timeouts), GDK private clipboard/stream APIs, custom HGLOBAL output stream.
- **Integration role:** Threaded clipboard worker performs open/retry semantics and marshals results back to main thread; main thread performs content-provider rendering. This file is the backend implementation behind advertise/read/store for Win32 clipboard ownership and format negotiation.
- **Risks:** Complex cross-thread ownership timing; stale requests canceled via sequence/owner timestamps; potential race around render queue comments already acknowledge timeout edge case; many raw handle lifetime paths (`GlobalFree` vs `CloseHandle`) are easy to regress.
- **Study notes:** Trace end-to-end flows separately: local claim, remote update, retrieve with delayed render, and store-on-exit. The compatibility map setup in `gdk_win32_clipdrop_init()` is foundational to all format matching.

### FILE: `sources/desktop/gtk/gdk/win32/gdkclipdrop-win32.h`
- **Purpose:** Private type/contracts for Win32 clipdrop object containing clipboard + DnD shared backend state.
- **Important symbols/configuration:** `GdkWin32ContentFormatPair` (`w32format`, interned `contentformat`, `transmute`), atom/CF index enums, macro accessors for atom/format arrays, `GdkWin32Clipdrop` fields for thread queues/contexts/state.
- **Dependencies:** GObject, Win32 types, GDK internals (`GdkClipboard`, `GdkContentFormatsBuilder`, `GTask`).
- **Integration role:** Defines API boundary consumed by clipboard and DnD implementation files; centralizes format mapping and thread communication handles.
- **Risks:** Pointer-equality assumption for interned strings is required everywhere; incorrect non-interned strings would silently break matching.
- **Study notes:** Read alongside `gdkclipdrop-win32.c` to map struct fields to runtime ownership and queues.

### FILE: `sources/desktop/gtk/gdk/win32/gdkcursor-win32.c`
- **Purpose:** Win32 cursor subsystem: name/theme lookup, cursor creation from resources/X cursor bitmaps/textures, caching, and safe handle lifetime management.
- **Important symbols/configuration:** `default_cursors[]`, `GdkWin32HCursor` wrapper object, display-level `cursor_reftable`, delayed destruction idle handler, theme loaders, conversion helpers (`pixbuf_to_hicon`, `gdk_win32_icon_to_pixbuf_libgtk_only`).
- **Dependencies:** Win32 cursor/icon/GDI APIs (`LoadImage`, `CreateCursor`, `DestroyCursor`, `GetIconInfo`, `CreateDIBSection`), GdkPixbuf, Cairo surfaces, GDK cursor/display internals.
- **Integration role:** Implements backend for `GdkCursor` to `HCURSOR` conversion and cache reuse; used by device/surface cursor-setting paths.
- **Risks:** Handle ownership split between shared and destroyable cursors is subtle; destruction timing intentionally delayed to avoid flicker; bitmap conversion code is format/stride sensitive.
- **Study notes:** Follow lifecycle: `gdk_win32_hcursor_new()` refcounts in display table, then unref path queues delayed destroy if needed.

### FILE: `sources/desktop/gtk/gdk/win32/gdkd3d12texture.c`
- **Purpose:** `GdkTexture` implementation backed by `ID3D12Resource`, including CPU download path and GL external-object import.
- **Important symbols/configuration:** `GdkD3D12Texture` fields (resource/fence/shared handles/fence_wait/destroy callback), `gdk_d3d12_texture_new_from_builder()`, `gdk_d3d12_texture_download()`, shared-handle lazy creation with lock.
- **Dependencies:** D3D12 COM APIs, GDK memory format/layout conversion, GL EXT external objects (`glImportMemoryWin32HandleEXT`, semaphore import), Win32 handle APIs.
- **Integration role:** Main runtime object created by D3D12 texture builder; enables zero-copy-ish interop to GL and fallback readback for generic texture download.
- **Risks:** Interop correctness depends on resource being shareable and format mappable; fence import path appears to fetch resource handle instead of fence handle in import function (worth verification); COM/handle cleanup must stay exact.
- **Study notes:** Compare builder validation constraints with GL import preconditions; inspect all call sites that consume `out_mem_id/out_semaphore_id`.

### FILE: `sources/desktop/gtk/gdk/win32/gdkd3d12texture.h`
- **Purpose:** Public-facing Win32 D3D12 texture type/error declarations.
- **Important symbols/configuration:** `GDK_TYPE_D3D12_TEXTURE`, `GdkD3D12Error` enum (`NOT_AVAILABLE`, `UNSUPPORTED_FORMAT`, `CREATION_FAILED`), error quark API.
- **Dependencies:** GDK public type system.
- **Integration role:** API surface for applications/tooling that need typed error handling and runtime checks.
- **Risks:** Minimal; mostly declaration-level.
- **Study notes:** Real construction API is via `GdkD3D12TextureBuilder`, not direct ctor.

### FILE: `sources/desktop/gtk/gdk/win32/gdkd3d12texturebuilder.c`
- **Purpose:** Builder object to configure and construct `GdkTexture` from D3D12 resource/fence metadata.
- **Important symbols/configuration:** GObject properties for `resource`, `fence`, `fence-wait`, `premultiplied`, `color-state`, `update-texture`, `update-region`; build entrypoint delegates to `gdk_d3d12_texture_new_from_builder()`.
- **Dependencies:** GObject property system, Cairo regions, GDK color state/texture internals, D3D12 COM refs.
- **Integration role:** Canonical creation path from external D3D12 resources into GDK texture objects with optional incremental-update hinting.
- **Risks:** Caller must provide mandatory `resource`; stale update-region bounds are clamped later, but semantic mismatches are still possible.
- **Study notes:** Good file to understand ownership rules: setters AddRef/Release COM pointers and notify explicitly.

### FILE: `sources/desktop/gtk/gdk/win32/gdkd3d12texturebuilder.h`
- **Purpose:** API declarations for D3D12 texture builder.
- **Important symbols/configuration:** Internal GType declaration macro, getters/setters for all builder properties, `build()` signature with destroy callback.
- **Dependencies:** GDK types, forward-declared D3D12 interfaces, Cairo region type.
- **Integration role:** Header contract consumed by callers creating D3D12-backed textures.
- **Risks:** Pointer-typed D3D12 properties rely on caller discipline; no compile-time ownership safety.
- **Study notes:** Property docs encode intended usage and default behaviors (premultiplied true, optional fence/color state).

### FILE: `sources/desktop/gtk/gdk/win32/gdkd3d12textureprivate.h`
- **Purpose:** Private internals for D3D12 texture object operations.
- **Important symbols/configuration:** Internal ctor from builder, getters for raw resource/fence/shared handles, GL import helper.
- **Dependencies:** Win32 + GDK GL context/private texture plumbing.
- **Integration role:** Bridges public builder API and backend implementations across compilation units.
- **Risks:** Private API misuse can bypass validation expectations from public entrypoints.
- **Study notes:** Use as map of “true” capabilities beyond public header.

### FILE: `sources/desktop/gtk/gdk/win32/gdkd3d12utils.c`
- **Purpose:** Utility layer for D3D12 resource layout computation, upload-from-bytes creation, and sync waits (queue/fence).
- **Important symbols/configuration:** `gdk_d3d12_resource_get_layout()`, `gdk_d3d12_resource_new_from_bytes()`, `gdk_d3d12_command_queue_wait_sync()`, `gdk_d3d12_fence_wait_sync()`.
- **Dependencies:** D3D12 device/queue/allocator/command list APIs, GDK memory layout/format conversion, Win32 event waits.
- **Integration role:** Shared helper backend for texture creation/copy paths; abstracts footprint math and sync boilerplate.
- **Risks:** Uses synchronous waits and temporary queue/device creation; can be expensive and blocking; COM error path discipline is crucial.
- **Study notes:** Verify resource state assumptions and transitions if extended to more complex pipelines.

### FILE: `sources/desktop/gtk/gdk/win32/gdkd3d12utilsprivate.h`
- **Purpose:** Private declarations for D3D12 utility helpers.
- **Important symbols/configuration:** Signatures for layout query, bytes->resource creation, queue/fence sync waits.
- **Dependencies:** D3D12 headers and GDK memory layout internals.
- **Integration role:** Internal API consumed by D3D12 texture backend.
- **Risks:** None beyond exposing low-level sync helpers that may be overused.
- **Study notes:** Keep aligned with implementation for plane-count assumptions (`GDK_MEMORY_MAX_PLANES`).

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-virtual.c`
- **Purpose:** Virtual/master device wrapper managing active physical device and implementing cursor/grab/query hooks.
- **Important symbols/configuration:** `_gdk_device_virtual_set_active()`, cursor assignment using Win32 `HCURSOR`, grab/ungrab via `SetCapture`/`ReleaseCapture`.
- **Dependencies:** GDK device/display internals, Win32 cursor/capture APIs, Win32 cursor conversion helpers.
- **Integration role:** Multiplexes input source changes and keeps virtual device axes synchronized with active slave.
- **Risks:** Cursor object creation for default path (`gdk_cursor_new_from_name`) could leak if ownership assumptions change; capture logic only applies for non-keyboard devices.
- **Study notes:** Compare with win32/winpointer/wintab physical device classes to understand delegation boundaries.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-virtual.h`
- **Purpose:** Type and API definition for `GdkDeviceVirtual`.
- **Important symbols/configuration:** struct contains `active_device`; exported active-switch and query-state APIs.
- **Dependencies:** GDK private device types.
- **Integration role:** Contract used by display/input setup code to manage master device behavior.
- **Risks:** Thin header; main correctness is in caller ensuring active device validity.
- **Study notes:** Useful for locating where active physical devices are swapped.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-win32.c`
- **Purpose:** Base physical Win32 device implementation for pointer/keyboard state querying and surface hit-testing.
- **Important symbols/configuration:** `get_current_mask()`, `_gdk_device_win32_query_state()`, `_gdk_device_win32_surface_at_position()`, minimal grab methods (not supported for physical devices).
- **Dependencies:** Win32 keyboard/cursor/window APIs, GDK surface scale and HWND mapping.
- **Integration role:** Default query logic used directly or dispatched from virtual device wrapper; integrates with display handle table.
- **Risks:** Child window probing and client-area checks can miss edge transparent/layered cases; grab is intentionally unsupported.
- **Study notes:** Dispatcher function is key: routes to virtual/wintab/default implementations.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-win32.h`
- **Purpose:** Type declarations for base Win32 device and query helpers.
- **Important symbols/configuration:** `_gdk_device_win32_surface_at_position()`, `_gdk_device_win32_query_state()`.
- **Dependencies:** GDK private device/surface types.
- **Integration role:** Shared header for input backends and display code.
- **Risks:** None significant at declaration level.
- **Study notes:** Pair with `.c` to see how routing among device subclasses is done.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-winpointer.c`
- **Purpose:** Windows Pointer API device subclass maintaining per-device state (tool, button mask, scaling/origin) and query/grab hooks.
- **Important symbols/configuration:** `last_button_mask`, `tool_pen/tool_eraser`, `gdk_device_winpointer_query_state()`, `surface_at_position()` similar to base class.
- **Dependencies:** Win32 pointer environment + generic Win32 window APIs, GDK surface/display internals.
- **Integration role:** Higher-fidelity pointer path (separate from legacy core/wintab), combining keyboard modifiers with stored per-pointer button state.
- **Risks:** Empty `set_surface_cursor` and no-op ungrab indicate behavior depends on outer layers; state validity relies on event-updating code elsewhere.
- **Study notes:** Find where `last_button_mask`, tool objects, and scaling fields are updated to complete understanding.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-winpointer.h`
- **Purpose:** Type/field declarations for winpointer device state.
- **Important symbols/configuration:** device handle, cursor IDs, coordinate transform fields, last button mask, pen/eraser tools.
- **Dependencies:** Win32 and `winpointer.h`.
- **Integration role:** Shared state container used by winpointer event processing code.
- **Risks:** Many mutable fields require strict synchronization with event stream.
- **Study notes:** Header hints at richer pen pipeline not visible in this file set.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-wintab.c`
- **Purpose:** Wintab tablet device subclass: state querying plus axis translation from tablet packets into GDK axis space.
- **Important symbols/configuration:** `gdk_device_wintab_query_state()`, `_gdk_device_wintab_translate_axes()`, `button_state` mapping into higher button mask bits.
- **Dependencies:** Wintab (`wintab.h`), Win32 monitor/window APIs, GDK axis translation helpers.
- **Integration role:** Legacy/driver-specific tablet path integrated into generic device dispatcher.
- **Risks:** `surface_at_position()` returns `NULL` (limited support); HiDPI comment notes potential scaling mismatch risk; button-mask remap is bit-sensitive.
- **Study notes:** Axis translation uses monitor work area dimensions and device axis metadata; inspect event packet ingestion for full calibration chain.

### FILE: `sources/desktop/gtk/gdk/win32/gdkdevice-wintab.h`
- **Purpose:** Type declarations for Wintab device state and helper APIs.
- **Important symbols/configuration:** fields for packet data, context (`HCTX`), cursor ID, orientation axes, last axis/button state.
- **Dependencies:** Win32 + Wintab.
- **Integration role:** Struct contract for Wintab event processing and query/translation helpers.
- **Risks:** Raw pointer (`last_axis_data`) and external-context fields require careful lifecycle management.
- **Study notes:** Use alongside Wintab initialization/event code (outside this chunk) to trace how fields are populated and consumed.

