# Research: sources/gaming/wine/dlls/mciqtz32/mciqtz_private.h

Source group: `group-018995-b7e4f7ecee8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mciqtz32/Makefile.in`
- **Purpose:** Build definition for Wine’s `mciqtz32.dll` (DirectShow-backed MCI digital video driver).
- **Key configuration:** `MODULE = mciqtz32.dll`; `SOURCES` includes runtime code (`mciqtz.c`) plus MCI command resource table (`mciavi_res.rc`).
- **Dependencies:** Links/imports `strmiids`, `oleaut32`, `ole32`, `winmm`, `user32`, `gdi32`, matching COM/DirectShow, MCI, windowing, and GDI paths used in code.
- **Integration role:** Declares version/description metadata and marks `VER_OLESELFREGISTER = 1`, consistent with COM-oriented media stack usage.
- **Risks/notes:** Build-time dependency drift is likely high if DirectShow or MCI interfaces change; resource file is central to command grammar and must stay aligned with dispatcher behavior in `mciqtz.c`.

## `sources/gaming/wine/dlls/mciqtz32/mciavi_res.rc`
- **Purpose:** Defines the MCI command table resource (`MCIAVI` `RCDATA`) consumed by `mciLoadCommandResource`, mapping textual MCI commands/flags to numeric IDs.
- **Important symbols/config:** Massive command grammar for `play/open/status/set/...` plus many Digital Video extensions (`MCI_DGV_*`); custom `#define MCI_DWORD_PTR 13` for status return typing.
- **Dependencies:** Uses `mmddk.h`/`digitalv.h` constants and MCI parser conventions (`MCI_COMMAND_HEAD`, `MCI_FLAG`, `MCI_CONSTANT`, `MCI_END_COMMAND_LIST`).
- **Integration role:** Front-end command vocabulary for this driver; parser can accept many commands even when backend implementation is partial.
- **Risks:** Significant command/implementation mismatch risk: resource advertises broad capabilities (capture/edit/quality/etc.) while C dispatcher marks many as unimplemented, causing runtime `MCIERR_UNRECOGNIZED_COMMAND` or stubs.
- **Study notes:** Useful to diff against implemented `switch (wMsg)` in `MCIQTZ_DriverProc` and per-command handlers to identify unsupported-but-advertised surface area.

## `sources/gaming/wine/dlls/mciqtz32/mciqtz.c`
- **Purpose:** Core driver implementation: lifecycle (`DRV_OPEN/CLOSE`), DirectShow graph setup, MCI command handling, playback control, status/query/window/audio operations.
- **Important symbols/flows:**  
  - `WINE_DEFAULT_DEBUG_CHANNEL(mciqtz)` for traceability.  
  - `MCIQTZ_drvOpen/Close` allocate/free `WINE_MCIQTZ`, load/free command table, manage window class and stop event.  
  - `MCIQTZ_mciOpen` initializes COM, creates `IGraphBuilder`, queries `IMediaControl/Seeking/Event/VideoWindow/BasicVideo/BasicAudio`, renders file, creates playback window.  
  - `MCIQTZ_mciPlay` sets seek bounds, runs graph, starts notify thread.  
  - `MCIQTZ_notifyThread` waits on stop/media event handle, emits `MCI_NOTIFY_*`, handles repeat playback.  
  - Dispatcher `MCIQTZ_DriverProc` routes MCI messages; many commands explicitly unimplemented.
- **Dependencies:** WinMM/MCI (`mmddk.h`, `digitalv.h`), Win32 window APIs, COM (`ole32`), DirectShow interfaces (`dshow.h`/`strmiids`), GDI path for `MCI_UPDATE`.
- **Integration role:** Bridges legacy MCI command model to DirectShow playback/seek/video window ownership in Wine.
- **Risks:**  
  - `notify_devid` appears used for notifications but is not obviously assigned in this file, risking wrong device ID in callbacks.  
  - `callback` stored as `HANDLE` but used as window callback handle; type semantics are loose.  
  - `MCIQTZ_mciSeek` only supports `TO_START`; `TO_END`/`TO` return internal error.  
  - `MCIQTZ_mciUpdate` has arithmetic/size handling that is fragile (`StretchDIBits` width/height params use sums, and heap pointer is advanced before free).  
  - Many `FIXME`/stubbed branches mean behavior diverges from full MCI DGV expectations.
- **Study notes:** Best learning path is command-by-command trace from `DriverProc` to handler, then compare each handler’s flags against RC command definitions to map supported subset and error semantics.

## `sources/gaming/wine/dlls/mciqtz32/mciqtz32.spec`
- **Purpose:** Export definition for DLL entrypoint.
- **Important symbols/config:** One private stdcall export mapping `DriverProc(...)` to `MCIQTZ_DriverProc`.
- **Dependencies:** Matches Wine driver loading model for MCI drivers.
- **Integration role:** Required glue so WinMM/driver manager can invoke this module’s dispatcher.
- **Risks/notes:** Very small surface; correctness depends on signature/ABI stability with caller expectations.

## `sources/gaming/wine/dlls/mciqtz32/mciqtz_private.h`
- **Purpose:** Internal state definition shared by implementation units.
- **Important symbols:** `WINE_MCIQTZ` struct encapsulates device/session state: COM interfaces, time format, seek bounds, command table ID, parent/window handles, notify/thread/stop-event synchronization fields.
- **Dependencies:** `dshow.h` with `COBJMACROS`; WinMM types (`MCIDEVICEID`) and Win32 handles.
- **Integration role:** Central in-memory contract for all handlers; `mciGetDriverData`/`mciSetDriverData` pass this object across message dispatches.
- **Risks:** State-field invariants are manual (no explicit ownership model); easy to introduce lifetime bugs across open/play/stop/close, especially for thread handle, callback handle, and COM init/uninit coordination.
- **Study notes:** Tracking transitions of `opened`, `thread`, `stop_event`, `callback`, and COM interface pointers is key to understanding shutdown/notify correctness.

