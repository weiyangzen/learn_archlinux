# Research: sources/gaming/wine/dlls/user.exe16/Makefile.in

Source group: `group-019539-e984a14384fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/user.exe16/Makefile.in`
- **Purpose:** Build config for the Win16 `user.exe16` module in Wine.
- **Important config:** `MODULE=user.exe16`; imports `mpr user32 gdi32 win32u`; `EXTRADLLFLAGS=-m16 -Wb,--main-module,user32.dll,--heap,65520` indicates 16-bit build mode, tied to `user32.dll`, with small fixed heap.
- **Composition:** Compiles `bidi.c`, `comm.c`, `dialog.c`, `hook.c`, `message.c`, `network.c`, `user.c`, `window.c`.
- **Integration role:** This is the aggregation point for Win16 USER compatibility surface, bridging into 32-bit user32/gdi/win32u internals.
- **Risks:** Tight heap (`65520`) and mixed 16/32 ABI boundaries increase fragility; many source files contain stubs so exported API coverage can be partial.
- **Study notes:** Track exports by ordinal comments (`USER.xxx`) in source files; this makefile shows exactly which Win16 subsystems are implemented here.

## FILE: `sources/gaming/wine/dlls/user.exe16/bidi.c`
- **Purpose:** Win16 BiDi/multilingual API entry points.
- **Important symbols:** `GetLanguageName16` has minimal real behavior (`English` only for `(0,0)`); `GetProcessDefaultLayout16`/`SetProcessDefaultLayout16` forward to Win32 APIs; most other functions are `FIXME` stubs returning `0`.
- **Dependencies:** `wine/winuser16.h`, Win32 layout APIs, error handling via `SetLastError`.
- **Integration role:** Preserves Win16 export/ordinal compatibility so legacy apps can link/call even when behavior is mostly unimplemented.
- **Risks:** Silent fallback values (`0`) can mislead callers into thinking operations succeeded; incomplete language/codepage behavior may break non-English or RTL workloads.
- **Study notes:** Treat this file as compatibility scaffolding, not functional BiDi support; prioritize callsites relying on codepage/resource-language APIs.

## FILE: `sources/gaming/wine/dlls/user.exe16/comm.c`
- **Purpose:** Win16 serial/parallel comm API implementation (`OpenComm16`, `ReadComm16`, `WriteComm16`, etc.).
- **Important symbols/config:**
  - `struct DosDeviceStruct` holds per-port state, ring buffers, event masks, async OVERLAPPED structs, notification window, and undocumented status block.
  - Globals `COM[MAX_PORTS]`, `LPT[MAX_PORTS]`; `FLAG_LPT` tags LPT IDs.
  - Async callbacks `COMM16_ReadComplete`/`COMM16_WriteComplete` drive buffer movement and `WM_COMMNOTIFY`.
  - `USER16_AlertableWait++/--` in open/close ties into alertable message waiting in `message.c`.
- **Dependencies:** Win32 file/comm APIs (`CreateFileA`, `ReadFileEx`, `WriteFileEx`, `ClearCommError`, `EscapeCommFunction`, etc.), `MapLS/MapSL` segmented pointer helpers, Win16 DCB structs.
- **Integration role:** Emulates Win16 communication semantics on top of Win32 overlapped I/O while exposing old error/event models.
- **Risks:**
  - Potential indexing bug in `GetDeviceStruct` (`<= MAX_PORTS` with arrays sized `MAX_PORTS`).
  - `WriteComm16` appears to `memcpy` in reverse direction when enqueueing output (likely defect).
  - Multiple `FIXME`/approximate behaviors (IRQ/base reporting, error mapping, queue semantics).
  - Async recursion/reentrancy note in read callback.
- **Study notes:** Focus on ring-buffer head/tail invariants, `MapLS` lifetime correctness, and notification thresholds (`CN_RECEIVE`/`CN_TRANSMIT`).

## FILE: `sources/gaming/wine/dlls/user.exe16/dialog.c`
- **Purpose:** Win16 dialog creation/parsing and helper APIs (`DialogBox*16`, `CreateDialog*16`, control utilities).
- **Important symbols/config:**
  - Template parsers: `DIALOG_ParseTemplate16`, `DIALOG_GetControl16`.
  - Core constructor: `DIALOG_CreateIndirect16` handles menu/font loading, unit conversion, positioning, owner disable/enable for modal dialogs.
  - Control creation: `DIALOG_CreateControls16` sends font/init messages and tracks default pushbutton.
  - `wow_handlers32.get_dialog_info` and `wow_handlers32.dialog_box_loop` are key bridge hooks.
- **Dependencies:** Win32 dialog/window APIs, monitor APIs for centering/fit logic, Win16 resource loaders (`FindResource16`, `LoadResource16`, etc.), WOW handler table from `message.c`.
- **Integration role:** Converts old Win16 binary dialog templates into live Win32 windows/controls while preserving Win16 behavior contracts.
- **Risks:** Parsing relies on legacy packed template format and undocumented integer control text IDs; malformed templates can cause fragile behavior. Modal owner state handling must stay consistent on failure paths.
- **Study notes:** This file is central for UX compatibility; examine DS_* style handling and base-unit conversion for layout fidelity.

## FILE: `sources/gaming/wine/dlls/user.exe16/hook.c`
- **Purpose:** Win16 hook API bridge (`SetWindowsHook*16`, `CallNextHookEx16`, `DefHookProc16`) over Win32 hooks.
- **Important symbols/config:**
  - `hook_procs[]` maps supported Win16 hook IDs to adapter callbacks; unsupported entries are `NULL`.
  - Per-thread state in TLS: `struct hook16_queue_info` tracks installed Win32 hook handles and original 16-bit procs.
  - `call_hook_16` invokes 16-bit callbacks via `WOWCallback16Ex`; includes Win16 return-value quirk handling.
  - Rich structure translation for `WH_CALLWNDPROC`, `WH_CBT`, `WH_MOUSE`, `WH_GETMESSAGE`.
- **Dependencies:** WOW callback/runtime helpers (`WINPROC_CallProc*`, `MapLS/MapSL`, handle converters), Win32 hook APIs.
- **Integration role:** Maintains legacy hook semantics while routing execution through current thread Win32 hook infrastructure.
- **Risks:** Explicitly incomplete support (`FIXME` for global hooks, multiple hooks per task, unsupported hook types); translation gaps can alter hook chaining behavior.
- **Study notes:** Validate hook ID lifecycle (`info->id`) because `CallNextHookEx16` behavior depends on current hook context.

## FILE: `sources/gaming/wine/dlls/user.exe16/message.c`
- **Purpose:** Core Win16↔Win32 messaging/thunk layer and WOW handler registration.
- **Important symbols/config:**
  - Global bridge state: `DWORD USER16_AlertableWait`; `struct wow_handlers32 wow_handlers32`.
  - Window proc thunking: `WINPROC_THUNK`, `WINPROC_AllocProc16`, `WINPROC_GetProc16`, `call_window_proc16`.
  - Massive message translators: `WINPROC_CallProc16To32A` and `WINPROC_CallProc32ATo16` cover struct/handle/wParam/lParam rewriting across many messages (DDE, MDI, control messages, owner-draw structs, etc.).
  - Control-specific proc shims: `button_proc16`, `combo_proc16`, `edit_proc16`, `listbox_proc16`, `mdiclient_proc16`, `scrollbar_proc16`, `static_proc16`.
  - `register_wow_handlers()` wires 16-bit handlers into user subsystem and enables thunk lock callback.
- **Dependencies:** NT callback/thunk APIs, USER/GDI message semantics, DDE packing/unpacking, local/global 16-bit heap APIs, WOW runtime.
- **Integration role:** This is the compatibility backbone for almost all Win16 USER message traffic and proc dispatch.
- **Risks:**
  - Extremely high complexity and many special cases; regressions can be subtle.
  - Several `FIXME` paths (untranslated messages, DDE handle lifetime leaks).
  - Manual pointer mapping/unmapping and dual-heap buffering increase memory-safety/reentrancy risk.
- **Study notes:** Start from dispatch path (`SendMessage16`/`DispatchMessage16`) then trace per-message translators; correlate with `hook.c` and `dialog.c` callbacks.

## FILE: `sources/gaming/wine/dlls/user.exe16/network.c`
- **Purpose:** Win16 WNet (network/print/browse/admin/error) API surface.
- **Important symbols/config:**
  - Most entry points are stubs returning `WN16_NOT_SUPPORTED` or `WN16_NET_ERROR`.
  - Partial implementations: `WNetGetConnection16`, `WNetGetCaps16`, `WNetGetUser16`, `WNetGetDirectoryType16`.
  - Capability masks in `WNetGetCaps16` advertise many functions as supported, modeled after WfW 3.11 values.
- **Dependencies:** Win32 network/storage helpers (`WNetGetUserA`, `GetDriveTypeA`, `GetVolumeInformationA`), Win16 WNet constants.
- **Integration role:** Provides compatibility exports and enough behavior for apps that probe network capability or simple user/drive status.
- **Risks:** Capability reporting may over-promise versus stubbed operations; apps may attempt unsupported calls and fail at runtime.
- **Study notes:** Reconcile `WNetGetCaps16` advertised bits with actual implementations before trusting feature detection behavior in legacy apps.

