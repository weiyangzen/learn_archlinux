# Research: sources/gaming/wine/dlls/win32u/rawinput.c

Source group: `group-019639-011a3cc9fb2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/win32u/rawinput.c`

- **Purpose**
  - Implements Win32 raw input plumbing in `win32u`: device discovery, registration, message handling, and retrieval APIs (`NtUserGetRawInput*`, `NtUserRegisterRawInputDevices`).
- **Important symbols / config**
  - Device model: `struct device` (`file`, `handle`, `path`, `RID_DEVICE_INFO`, HID preparsed data).
  - Globals: `registered_devices`, `registered_device_count`, `devices` list, `rawinput_mutex`.
  - Device class GUID strings for HID/keyboard/mouse registry enumeration.
  - 2s cache throttle in `rawinput_update_device_list()` unless forced.
- **Dependencies**
  - NT/file/IOCTL layer (`NtOpenFile`, `NtDeviceIoControlFile`, HID IOCTLs, `NtAllocateVirtualMemory`).
  - Wine server rawinput requests (`get_rawinput_buffer`, `update_rawinput_devices`).
  - Win32u thread state (`get_user_thread_info()` / `thread_info->rawinput`).
- **Integration role**
  - Bridges kernel-style device metadata and per-thread input message consumption.
  - Converts server-side hardware payloads into Win32 `RAWINPUT` structures and validates sizes/types.
  - Emits `WM_INPUT_DEVICE_CHANGE` notifications for `RIDEV_DEVNOTIFY` registrations.
- **Risks / edge cases**
  - Global mutable state + mutex discipline is critical; races around device arrival/removal can cause stale handles.
  - HID preparsed length math and dynamic copying are sensitive to malformed device data.
  - Registration array uses ordered insert/memmove; correctness depends on sort/duplicate assumptions.
  - Partial support flags noted via `FIXME`; behavior may diverge from Windows for unhandled flags/commands.
- **Study notes**
  - Trace flow: `NtUserRegisterRawInputDevices` → `register_rawinput_device` → server sync.
  - For data path: `process_rawinput_message` stores payload, then `NtUserGetRawInputData` materializes typed output.
  - Good candidate for targeted fuzzing: invalid `RIDI_PREPARSEDDATA`, HID sizes, handle reuse.

---

## `sources/gaming/wine/dlls/win32u/region.c`

- **Purpose**
  - Core GDI region engine using X11-style y-x banded rectangle sets; backs region creation, combination, hit-testing, polygon scan conversion.
- **Important symbols / config**
  - Region storage helpers: `init_region`, `grow_region`, `move_rects`, `REGION_compact`.
  - Boolean ops: `REGION_IntersectRegion`, `REGION_UnionRegion`, `REGION_SubtractRegion`, `REGION_XorRegion` via generic `REGION_RegionOp`.
  - Band merge optimization: `REGION_Coalesce`.
  - Polygon rasterization: edge table/AET structs + Bresenham (`bres_*`, `scan_convert`, `create_polypolygon_region`).
- **Dependencies**
  - GDI object lifecycle (`alloc_gdi_handle`, `GDI_GetObjPtr`, `GDI_ReleaseObj`, `free_gdi_handle`).
  - User helpers for window geometry / DPI when mirroring window regions.
- **Integration role**
  - Provides the canonical region semantics used by many drawing/clipping/window operations.
  - Exposes syscall-level APIs (`NtGdiCreateRectRgn`, `NtGdiCombineRgn`, `NtGdiPtInRegion`, `NtGdiExtCreateRegion`, etc.).
- **Risks / edge cases**
  - Many in-place ops allow `dest==src`; relies on careful temporary region handling.
  - Integer overflow checks exist in some paths (e.g., edge table point totals) but not everywhere; large coordinate stress still risky.
  - Correctness depends on band invariants; any malformed rect ordering can cascade into wrong extents/merges.
  - Complex control flow in scan conversion and coalescing is regression-prone.
- **Study notes**
  - Start with `REGION_RegionOp` + callbacks to understand all boolean operations.
  - `create_polypolygon_region` has rectangle fast-path and then generic ET/AET path.
  - `REGION_SetExtents` is a post-op normalization hotspot for correctness/perf.

---

## `sources/gaming/wine/dlls/win32u/scroll.c`

- **Purpose**
  - Implements standard and control scrollbars: geometry, painting, hit-testing, tracking, timers, accessibility state, and message dispatch.
- **Important symbols / config**
  - Tuning constants: `SCROLL_MIN_RECT`, `SCROLL_MIN_THUMB`, first/repeat timer delays.
  - State: global `g_tracking_info`, `scroll_moving_thumb`, `scroll_timer_running`.
  - Per-window data: `struct win_scroll_bar_info` (`horz`/`vert` `scroll_info`).
  - Key routines: `get_scroll_bar_rect`, `draw_scroll_bar`, `handle_scroll_event`, `set_scroll_info`.
- **Dependencies**
  - Window internals (`WND`, styles, extra bytes, capture/focus/caret).
  - System metrics + DPI helpers.
  - User-mode callback renderer (`KeUserModeCallback(NtUserDrawScrollBar, ...)`).
  - Eventing (`NtUserNotifyWinEvent`) and message send/dispatch paths.
- **Integration role**
  - Serves both non-client standard bars (`WS_HSCROLL/WS_VSCROLL`) and `SB_CTL` scrollbar controls.
  - Converts input (mouse/kbd/timer) into `WM_HSCROLL/WM_VSCROLL` notifications (`SB_*` codes).
  - Owns `SBM_*` control message behavior in `scroll_bar_window_proc`.
- **Risks / edge cases**
  - Heavy global tracking state: potential cross-window interaction bugs if capture changes unexpectedly.
  - Duped `#define SCROLLBAR_MAGIC` appears twice (harmless but maintainability smell).
  - Timer/capture lifecycle must remain consistent to avoid stuck repeat scrolling.
  - Painting policy for standard NC bars intentionally avoids repaint if app custom-draws; easy regression area.
- **Study notes**
  - Read `handle_scroll_event()` state machine first; it drives most behavior.
  - `set_scroll_info()` encodes subtle Windows-compat rules (hide vs disable vs redraw).
  - Compare `SB_CTL` vs non-client paths for coordinate space/caret/focus differences.

---

## `sources/gaming/wine/dlls/win32u/spy.c`

- **Purpose**
  - Debug tracing subsystem for window messages (“spy”): maps IDs to names, logs entry/exit, and optionally dumps message-associated structures.
- **Important symbols / config**
  - Large message-name tables (`MessageTypeNames`, control-specific `*MessageTypeNames`, `VK_KeyNames`).
  - Control-message registries (`USER_MSG` arrays + `cc_array`) for WM_USER-class decoding.
  - Notify-code table `spnfy_array` with binary search lookup.
  - Runtime filters: `spy_exclude[]` from registry `HKCU\Software\Wine\Debug` keys (`SpyInclude`, `SpyExclude`, `SpyExcludeDWP`).
- **Dependencies**
  - Win32 class/name lookup APIs, atom queries, registry helpers, thread-local `user_thread_info->spy_indent`.
  - Debug channel `message` controls activation.
- **Integration role**
  - Provides `debugstr_msg_name()` and `debugstr_vkey_name()` used broadly in traces.
  - `spy_enter_message()` / `spy_exit_message()` wrap dispatch/send/DefWindowProc paths with indented logs.
  - Optional structure dump logic improves diagnostics for common control and layout messages.
- **Risks / edge cases**
  - Static mapping tables are brittle: missing/new message IDs silently fall back to numeric text.
  - Filter configuration is string-substring based; can over/under-match similarly named messages.
  - Structure dumping assumes pointer validity and expected struct layout; unsafe in corrupted caller scenarios.
- **Study notes**
  - If adding new control/message support, update both name mapping and optional dump logic.
  - Preserve binary-search ordering constraints (`spnfy_array` notes are important).
  - Entry/exit indentation relies on balanced calls; mismatches make traces hard to read.

---

## `sources/gaming/wine/dlls/win32u/syscall.c`

- **Purpose**
  - Initializes win32u syscall dispatch table for Unix side, installs debug metadata, and manages per-thread `user_thread_info`.
- **Important symbols / config**
  - `syscalls[]`, `arguments[]`, `syscall_names[]`, `usercall_names[]` generated from `ALL_SYSCALLS`/`ALL_USER32_CALLBACKS`.
  - `__wine_unix_lib_init()` registers table via `KeAddSystemServiceTable`.
  - `stub_syscall()` raises `EXCEPTION_WINE_STUB` with syscall name.
  - macOS ARM64 wrappers (`WRAP_FUNC`) fix ABI stack packing mismatches for select syscall signatures.
  - Global `zero_bits` adjusted in WOW64 mode from `SystemEmulationBasicInformation`.
- **Dependencies**
  - ntdll/NT internals (`NtQuerySystemInformation`, `NtRaiseException`, context APIs).
  - pthread TLS (`pthread_key_t user_thread_info_key`).
- **Integration role**
  - Core bootstrap for all win32u syscalls and callback debug labeling.
  - `get_user_thread_info()` centralizes lazy per-thread state allocation and TEB client info wiring.
- **Risks / edge cases**
  - Architecture/ABI wrapper correctness is critical; bad stack fixups cause hard-to-debug crashes.
  - `get_user_thread_info()` has no destructor; lifetime relies on process/thread teardown.
  - WOW64 client info pointer path is subtle (`teb->GdiBatchCount` legacy branch).
- **Study notes**
  - Validate generated syscall ordering consistency against `win32syscalls.h`.
  - Wrapper block is platform-conditional; test coverage should include Apple ARM64 call sites.

---

## `sources/gaming/wine/dlls/win32u/systray.c`

- **Purpose**
  - Thin dispatcher for system tray operations from win32u to active `user_driver` backend.
- **Important symbols / config**
  - Single entrypoint: `system_tray_call(hwnd, msg, wparam, lparam, data)`.
  - Supported operations: `WINE_SYSTRAY_NOTIFY_ICON`, cleanup, dock init/insert/clear/remove.
- **Dependencies**
  - Driver vtable hooks: `user_driver->pNotifyIcon`, `pCleanupIcons`, `pSystrayDock*`.
  - Shell/user headers for message and tray types.
- **Integration role**
  - Acts as win32u abstraction boundary: message-based tray requests are routed to platform-specific driver implementations.
- **Risks / edge cases**
  - Unknown message handling only logs `FIXME` and returns `-1`; caller-side error handling must be robust.
  - No local validation of `data` payload shape; safety depends on caller/driver contract.
- **Study notes**
  - Behavior is mostly policy-free; real semantics live in user driver backends.
  - Good place to trace when tray icon behavior differs across platforms/backends.

