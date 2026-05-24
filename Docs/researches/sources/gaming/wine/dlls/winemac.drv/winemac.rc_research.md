# Research: sources/gaming/wine/dlls/winemac.drv/winemac.rc

Source group: `group-019749-83291be50bd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winemac.drv/surface.c`

**Purpose**
Implements the Mac-backed `window_surface` for Wine windows: allocates pixel storage, wraps it as a GDI bitmap for CPU rendering, and flushes updates to Cocoa/CoreGraphics images (plus optional shape mask updates).

**Important symbols / configuration**
- `struct macdrv_window_surface`: extends `window_surface` with `macdrv_window` + `CGDataProviderRef`.
- `get_dib_stride()`, `get_dib_image_size()`: DIB layout helpers for 32bpp surfaces.
- `data_provider_create()`: creates mutable CFData-backed `CGDataProviderRef` and returns writable bits pointer.
- `macdrv_surface_flush()`: builds `CGImage` from current bits and sends to `macdrv_window_set_color_image()`.
- Shape path in `macdrv_surface_flush()`: inverts mask bits (`~src[i]`) for CoreGraphics mask semantics.
- `create_surface()`: creates top-down 32bpp DIB metadata, fills with `macdrv_window_background_color()`, then uses `NtGdiDdDDICreateDCFromMemory()` to expose bits as `HBITMAP`.

**Dependencies**
- Wine USER/GDI internals (`NtUserGetDCEx`, `NtGdiDdDDICreateDCFromMemory`, `window_surface_create`).
- macdrv window APIs (`macdrv_window_set_color_image`, `macdrv_window_set_shape_image`, background color helper).
- CoreGraphics/CoreFoundation (`CGImageCreate`, `CGImageMaskCreate`, `CGDataProvider*`, `CGColorSpace*`).

**Integration role**
Bridge between Win32 painting and macOS compositing: Win32 code paints into the shared bits/HBITMAP; flush path uploads those bits to Cocoa window content and shape.

**Risks**
- `macdrv_surface_set_clip()` is a no-op; clipping behavior depends on upstream handling.
- Several row-byte calculations divide by `abs(height)`; malformed headers could be dangerous if assumptions break.
- Uses global `retina_on` and BGRA/alpha conventions; format mismatches could cause visual issues.

**Study notes**
Track lifecycle ownership: provider created in `create_surface()`, released in `macdrv_surface_destroy()`. Flush path creates/releases transient `CGImage` every update.

---

## `sources/gaming/wine/dlls/winemac.drv/systray.c`

**Purpose**
Implements Wine tray icon behavior on macOS status bar: add/modify/delete icons, sync image/tooltip/state, and forward status item mouse events to Win32 notification callbacks.

**Important symbols / configuration**
- `struct tray_icon`: owner HWND, icon id, callback message, copied `HICON`, tooltip, state, `status_item`, notify version.
- Global `icon_list`: registry of active tray icons.
- `add_icon()`, `modify_icon()`, `delete_icon()`, `get_icon()`: core state machine.
- `macdrv_NotifyIcon()`: handles `NIM_ADD/DELETE/MODIFY/SETVERSION`.
- `notify_owner()`: sends callback via `NtUserMessageCall`, handles dead-owner cleanup.
- Event bridges:
  - `macdrv_status_item_mouse_button()`: maps button/down/up/double-click to `WM_*BUTTON*`, optional `NIN_SELECT` / `WM_CONTEXTMENU`.
  - `macdrv_status_item_mouse_move()`: maps to `WM_MOUSEMOVE`.

**Dependencies**
- Shell notification types (`NOTIFYICONDATAW`, `NIF_*`, `NIM_*`, `NIS_HIDDEN`).
- macdrv status item APIs (create/destroy/set image/set tooltip).
- Icon conversion helper `create_cgimage_from_icon()`.
- Win32 messaging and cursor/icon lifetime APIs.

**Integration role**
Maintains Win32-compatible tray semantics while rendering/interacting through Cocoa status items.

**Risks**
- Single global list suggests no explicit locking; assumes serialized access on driver thread.
- Lifetime coupling is delicate (owner HWND invalidation, copied `HICON`, status item destruction order).
- Tooltip conversion uses fixed 128 WCHAR buffer; truncation is expected behavior.

**Study notes**
`NIS_HIDDEN` drives status item existence, not just visibility flags. Version >= `NOTIFYICON_VERSION_4` changes callback `WPARAM/LPARAM` packing.

---

## `sources/gaming/wine/dlls/winemac.drv/unixlib.h`

**Purpose**
Defines Unix-call ABI surface between Win32-side macdrv code and Unix-side implementations.

**Important symbols / configuration**
- `enum macdrv_funcs`: exported unix call slots (`unix_init`, `unix_quit_result`).
- `MACDRV_CALL(func, params)`: wrapper over `WINE_UNIX_CALL`.
- Marshaling structs:
  - `localized_string`, `init_params`
  - `quit_result_params`
  - `app_icon_entry`
  - `app_quit_request_params`
  - `dnd_query_exited_params`
- `param_ptr(UINT64)`: integer-to-pointer conversion helper for marshaled parameters.

**Dependencies**
- `ntuser.h` types.
- `wine/unixlib.h` callback/dispatch ABI (`dispatch_callback_params`, unix call mechanism).

**Integration role**
Shared contract header to keep both sides of macdrv unix thunking in sync.

**Risks**
- ABI fragility: field width/order changes can break cross-module calls.
- `UINT64` pointer transport requires correct pointer-size assumptions and consistent casting discipline.

**Study notes**
This file is interface-only; behavior is implemented elsewhere. Best treated as authoritative ABI schema.

---

## `sources/gaming/wine/dlls/winemac.drv/vulkan.c`

**Purpose**
Provides macdrv Vulkan driver hooks so Wine can create presentation surfaces on macOS (Metal/MoltenVK path).

**Important symbols / configuration**
- `macdrv_vulkan_surface_create()`: creates `macdrv_client_surface`, Metal device/view, then calls host `vkCreateMetalSurfaceEXT` or fallback `vkCreateMacOSSurfaceMVK`.
- `use_VK_EXT_metal_surface`: runtime feature switch from `dlsym(vulkan_handle, "vkCreateMetalSurfaceEXT")`.
- Extension mapping:
  - `macdrv_map_instance_extensions()`: maps Win32 surface extension expectations to Metal/MVK equivalents bidirectionally.
  - `macdrv_map_device_extensions()`: currently empty.
- `macdrv_VulkanInit()`: validates `WINE_VULKAN_DRIVER_VERSION`, returns `macdrv_vulkan_driver_funcs`.

**Dependencies**
- Wine Vulkan driver interfaces (`wine/vulkan.h`, `wine/vulkan_driver.h`).
- macdrv view/Metal helpers (`macdrv_create_metal_device`, `macdrv_view_create_metal_view`, layer getter).
- Dynamic symbol lookup via `dlsym`.

**Integration role**
Adapts Wine’s Win32 Vulkan surface model to macOS-native surface creation primitives while reusing client surface/window plumbing.

**Risks**
- Error path collapses to `VK_ERROR_INCOMPATIBLE_DRIVER` for multiple failures, reducing diagnostics granularity.
- Device-extension mapping is stubbed; future feature support needs explicit work.
- Assumes presentation support always true (`VK_TRUE`) in `macdrv_get_physical_device_presentation_support()`.

**Study notes**
The `client_surface` returned here ties directly into window.c surface/view lifecycle; follow both files together for full rendering path.

---

## `sources/gaming/wine/dlls/winemac.drv/window.c`

**Purpose**
Core macOS window-management bridge for Wine: window creation/destruction, style/state sync, geometry/z-order/focus handling, drag/move/resize flows, layered opacity, and event/query handlers from Cocoa side.

**Important symbols / configuration**
- Global state:
  - `win_data_mutex` (recursive), `win_datas` dictionary: HWND -> `macdrv_win_data`.
  - `activate_on_focus_time`: short-lived activation hint.
- Window-data lifecycle:
  - `alloc_win_data()`, `get_win_data()`, `release_win_data()`, `macdrv_create_win_data()`, `macdrv_DestroyWindow()`.
- Cocoa window mapping:
  - `create_cocoa_window()`, `destroy_cocoa_window()`, `set_cocoa_window_properties()`.
  - Feature/state derivation: `get_window_features_for_style()`, `get_cocoa_window_state()`.
- Geometry/state sync:
  - `sync_window_position()`, `sync_window_region()`, `sync_window_opacity()`, `sync_window_min_max_info()`.
- Visibility/focus/z-order:
  - `show_window()`, `hide_window()`, `set_focus()`, `macdrv_ActivateWindow()`, `macdrv_ShowWindow()`.
- Command/event handling:
  - `macdrv_SysCommand()` + `move_window()` loop for interactive move.
  - Handlers for frame change, focus gain/loss, minimize/maximize/restore, drag begin/end, reassert position, app quit request.
- Client surface integration:
  - `macdrv_client_surface_*` funcs and `macdrv_client_surface_create()` for client subviews/Metal/Vulkan path support.
- Initialization:
  - `init_win_context()` sets recursive mutex.
  - `macdrv_SetDesktopWindow()` sets desktop bounds and one-time app icon.

**Dependencies**
- Heavy Win32 user/gdi/server internals (`NtUser*`, `NtGdi*`, server requests).
- macdrv Cocoa/Metal/view APIs.
- CoreGraphics/CoreFoundation and macOS power APIs (`IOPMLib`, `UpdateSystemActivity`).
- Callback dispatch (`KeUserDispatchCallback`) for app quit signaling.

**Integration role**
Primary coordination layer between Wine’s window manager semantics and Cocoa runtime behavior; many other macdrv units depend on `macdrv_win_data` consistency and event ordering here.

**Risks**
- Concurrency and reentrancy complexity around shared `win_datas` and recursive lock usage.
- Event-order sensitivity (focus activation timing, show/hide during external events, drag loops).
- Cross-process/other-thread windows have partial support paths (`FIXME`/message fallbacks).
- Large, multi-responsibility module increases regression surface.

**Study notes**
For understanding behavior, trace one path end-to-end:
1. `WindowPosChanging` -> create/sync data  
2. `WindowPosChanged` -> position/style/show decisions  
3. Cocoa callback (`macdrv_window_frame_changed`) -> round-trip back to `NtUserSetRawWindowPos`.

---

## `sources/gaming/wine/dlls/winemac.drv/winemac.rc`

**Purpose**
Resource string table for Mac driver UI/menu text (application and window menus).

**Important symbols / configuration**
- String IDs from `macdrv_res.h`, e.g.:
  - `STRING_MENU_WINE`
  - hide/show/quit items (`"Hide %@"`, `"Quit %@"`)
  - window items (`"Minimize"`, `"Zoom"`, `"Enter Full Screen"`, `"Bring All to Front"`).
- `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`.
- `#pragma makedep po` indicates localization/PO extraction dependency handling.

**Dependencies**
- Resource compiler headers (`winnt.h`) and driver resource ID header (`macdrv_res.h`).
- Consumed by menu-building logic elsewhere (not shown here).

**Integration role**
Provides localizable user-visible labels for macOS menu integration in Wine.

**Risks**
- Format placeholders (`%@`) must stay compatible with consumer formatting logic.
- English-only base resources rely on external localization pipeline for translations.

**Study notes**
Small but contract-sensitive: IDs and placeholder tokens are effectively API between resources and menu code.

