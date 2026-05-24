# Research: sources/gaming/wine/dlls/winex11.drv/window.c

Source group: `group-019767-301ba8e5e2b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winex11.drv/window.c`

- **Purpose**: Core Win32↔X11 window bridge for `winex11.drv`. It owns creation/destruction of X windows, WM hint/property sync, style/state transitions, positioning, embedding/systray behavior, and event-driven reconciliation with X11 WM decisions.
- **Important symbols/config**:
  - Global contexts: `winContext`, `win_data_context`, `host_window_context`.
  - Core state object: `struct x11drv_win_data` (desired/pending/current state + serials).
  - WM/EWMH plumbing: `_NET_WM_STATE*`, `_MOTIF_WM_HINTS`, `_NET_ACTIVE_WINDOW`, `_NET_WM_FULLSCREEN_MONITORS`, `_NET_WM_ICON`, `_NET_WM_USER_TIME`.
  - Lifecycle/state functions: `create_whole_window`, `destroy_whole_window`, `window_set_wm_state`, `window_set_net_wm_state`, `window_set_config`, `handle_state_change`.
  - Feature gates: `HAVE_LIBXSHAPE`, XInput2 enablement, `managed_mode`, virtual desktop checks.
- **Dependencies**:
  - Xlib/Xext/XShape/XInput2.
  - Wine user/gdi internals (`NtUser*`, `NtGdi*`, server calls, window props/messages).
  - Shared driver globals/types from `x11drv.h` (atoms, thread data, window state).
- **Integration role**:
  - Implements many exported USER-driver entrypoints (`X11DRV_CreateWindow`, `X11DRV_WindowPosChanged`, `X11DRV_SetWindowStyle`, `X11DRV_SetLayeredWindowAttributes`, `X11DRV_SysCommand`, etc.).
  - Receives WM/event feedback (`window_*_notify`, `net_active_window_notify`) and re-issues delayed desired state to avoid desync.
  - Coordinates taskbar/systray, client-window reparenting, cursor clipping helpers, and DC drawable setup hooks.
- **Risks / fragility**:
  - High async complexity: serial-based reconciliation can still race under unusual WM behavior.
  - WM-specific workarounds (e.g., Mutter iconic/normal transition) indicate behavior variance risk.
  - Heavy global/shared mutable state + mutex usage; correctness depends on strict thread ownership assumptions.
  - Feature-dependent behavior (`XShape`, display-device event handlers) can degrade gracefully but changes semantics.
  - Multiple “delay” paths for `_NET_WM_STATE` / `_MOTIF_WM_HINTS` / configure can be hard to reason about and regress.
- **Study notes**:
  - Read as a state machine: `desired -> pending -> current`, guarded by `*_serial`.
  - Trace a window lifecycle via: `X11DRV_WindowPosChanging` → `X11DRV_WindowPosChanged` → `window_set_*` → `window_*_notify`.
  - For WM bugs/regressions, inspect delay predicates: `window_needs_*_change_delay()` first.

## `sources/gaming/wine/dlls/winex11.drv/wintab.c`

- **Purpose**: XInput-based Wintab compatibility layer. Converts tablet device info/events into Wintab-style context metadata and `WT_PACKET` / `WT_PROXIMITY` message flow.
- **Important symbols/config**:
  - Compile gate: `#ifdef SONAME_LIBXI` (feature absent => stubs return 0/false).
  - Dynamic libXi function table (`pXListInputDevices`, `pXOpenDevice`, etc.) via `dlopen/dlsym`.
  - Global tablet model: `gSysContext`, `gSysDevice`, `gSysCursor[CURSORMAX]`, `gMsgPacket`, `last_packet`.
  - Cursor typing heuristics: `is_tablet_cursor()`, `get_cursor_type()` with allowlists.
  - Event handlers: `motion_event`, `button_event`, `proximity_event`, mapped in `tablet_attach_queue`.
  - Driver entry dispatch: `X11DRV_WintabProc` (`NtUserWintabInit/Attach/Info/Packet`).
- **Dependencies**:
  - X11 XInput extension (`XInput.h`) and event classes.
  - Wine message path (`send_message`), thread display state, `wintab.h` constants/types.
  - Math (`atan2`) for orientation conversion.
- **Integration role**:
  - Supplies Wintab info queries (`WTInfo`-style categories/indices) and runtime packet retrieval to higher Wine layers.
  - Registers custom XInput event handlers into the X11 event loop.
- **Risks / fragility**:
  - Device detection is heuristic/string-based; can miss valid hardware or include non-tablets.
  - Global mutable state is effectively singleton (not per-context/per-window), limiting multi-context correctness.
  - Several documented gaps (`FIXME`): incomplete responses (`CSR_NPRESPONSE`, `CSR_TPRESPONSE`, dynamic cursor scaling, button names correctness).
  - Axis index assumptions (`axis_data[2..4]`) may be brittle with unusual device axis layouts.
- **Study notes**:
  - Start from `load_tablet_info()` to understand capability discovery/population.
  - Then follow event path: XInput event → `gMsgPacket` fill → `WT_PACKET` message → `NtUserWintabPacket` retrieval.

## `sources/gaming/wine/dlls/winex11.drv/x11drv.h`

- **Purpose**: Central contract header for the X11 driver: exported driver entrypoints, shared structs, atoms, globals, helper inlines, and cross-module APIs.
- **Important symbols/config**:
  - Core structs: `X11DRV_PDEVICE`, `x11drv_thread_data`, `x11drv_win_data`, `window_state`, `host_window`.
  - Atom registry: `enum x11drv_atoms`, `x11drv_atom(name)`.
  - Window state enums: `x11drv_net_wm_state`.
  - Escape interface: `X11DRV_ESCAPE`, `x11drv_escape_set_drawable/get_drawable`.
  - Capability/handler interfaces: settings handler and display-device handler structs.
- **Dependencies**:
  - X11/Xext headers, Wine base/user/gdi/unixlib interfaces.
  - Compile-time feature macros (`HAVE_XINPUT2_H`, RandR/XF86VM, etc.) alter available fields/APIs.
- **Integration role**:
  - Binds modules like `window.c`, `wintab.c`, input, clipboard, rendering, display settings into one ABI/API surface.
  - Defines shared globals (`gdi_display`, `root_window`, flags like `managed_mode`) that coordinate behavior across files.
- **Risks / fragility**:
  - High coupling via many `extern` globals increases hidden dependencies.
  - Bitfields and `memcmp`-compared structs rely on layout assumptions (explicitly noted for `monitor_indices`).
  - Header breadth raises regression surface when changing core structs/enums.
- **Study notes**:
  - Use this as the map: locate an exported symbol here, then jump to its `.c` implementation.
  - Track state ownership carefully: thread-level (`x11drv_thread_data`) vs window-level (`x11drv_win_data`).

