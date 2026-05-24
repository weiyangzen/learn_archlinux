# Research: sources/gaming/wine/dlls/mmsystem.dll16/mmsystem.dll16.spec

Source group: `group-019034-99ea6736d40d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/Makefile.in`
- **Purpose:** Build definition for Wine’s 16-bit `mmsystem.dll16` shim.
- **Key config/symbols:**  
  - `MODULE = mmsystem.dll16`  
  - `IMPORTS = winmm user32`  
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,winmm.dll` (16-bit build + tied to `winmm.dll` main module)
  - `SOURCES`: `driver.c`, `mci16.c`, `message16.c`, `mmio16.c`, `mmsystem.c`.
- **Dependencies:** 32-bit `winmm` runtime APIs and `user32` messaging/callback plumbing.
- **Integration role:** Declares this DLL16 as a thunk/compat layer over Wine’s multimedia stack.
- **Risks:** Build-time coupling to `winmm.dll` and legacy 16-bit mode flags can make refactors brittle.
- **Study notes:** Treat this as the top-level map of functional slices: generic driver mgmt, MCI, message thunks, MMIO, and API surface wrappers.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/driver.c`
- **Purpose:** Implements 16-bit generic driver lifecycle (`DrvOpen/Close/SendMessage/...`) and dispatch to 16-bit `DRIVERPROC`.
- **Important symbols:** `WINE_DRIVER` list node; global `lpDrvItemList`; `DRIVER_AddToList`, `DRIVER_RemoveFromList`, `DRIVER_TryOpenDriver16`; public exports `DrvOpen16`, `DrvClose16`, `DrvSendMessage16`, `DrvDefDriverProc16`.
- **Dependencies:** `LoadLibrary16`, `GetProcAddress16`, `FreeLibrary16`, `GetPrivateProfileStringA` (`SYSTEM.INI` lookup), `WOWCallback16Ex` for 16-bit callback invocation.
- **Integration role:** Entry point for legacy `DRV_*` message-based drivers; bridges module loading and per-instance open/close semantics.
- **Risks:**  
  - No locking around global driver list (thread-safety concerns).  
  - TODO acknowledges module ref/unload cleanup is imperfect (possible leak/lifetime mismatch).  
  - `drvName[128]` + `strcpy` can overflow if input is oversized.
- **Study notes:** Understand message ordering (`DRV_LOAD`/`DRV_ENABLE` before `DRV_OPEN`, reverse on last close). Handle IDs are synthetic (`DRIVER_hDrvr16Counter`), not raw module handles.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/mci16.c`
- **Purpose:** 16->32 thunking for MCI commands, including rich parameter struct/string conversion and yield callback bridging.
- **Important symbols:** `MCI_MapMsg16To32W`, `MCI_UnMapMsg16To32W`, `mciSendCommand16`; thunk pool `MCI_Thunks`/`MCI_AddThunk`; `MCI_strdupAtoW`.
- **Dependencies:** `mciSendCommandW`, `mciSetYieldProc`, `mciGetYieldProc`, `WOWCallback16Ex`, `MapSL`, Win32 heap/Unicode conversion APIs.
- **Integration role:** Converts segmented ANSI-era MCI payloads into modern 32-bit/Unicode forms, then maps results back to 16-bit caller memory.
- **Risks:**  
  - Many message paths are partial or FIXME-hacked; unknown mappings return error.  
  - Fixed thunk cap (`MCI_MAX_THUNKS=32`).  
  - RWX trampoline allocation via `VirtualAlloc(PAGE_EXECUTE_READWRITE)`.  
  - `MCI_OPEN` extended-struct copy is explicitly flagged as potentially unsafe in comments.
- **Study notes:** Most complexity is per-message marshalling, especially ownership/freeing rules in `*_MAP_OKMEM` paths.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/message16.c`
- **Purpose:** Core low-level thunk engine for mixer/midi/wave driver messages and callbacks between 16-bit callers and 32-bit winmm drivers.
- **Important symbols:**  
  - Per-device mappers: `MMSYSTDRV_*_Map16To32W`, `..._UnMap16To32W`, `..._MapCB`.  
  - Thunk object `mmsystdrv_thunk` + pool `MMSYSTDRV_Thunks`.  
  - Dispatcher `MMSYSTDRV_Message`; callback bridge `MMSYSTDRV_Callback3216`.
- **Dependencies:** `mmdrv_cs` lock, `MapSL`, `WOWCallback16Ex`, and winmm APIs (`midiOutPrepareHeader`, `waveOutWrite`, `mixerMessage`, etc.).
- **Integration role:** Shared backend used by `mmsystem.c` wrappers to safely translate headers/caps/time structs and callback semantics.
- **Risks:**  
  - Mixer and parts of MidiIn mappings are largely unimplemented (`MMSYSTEM_MAP_MSGERROR`).  
  - Fixed thunk cap (`32`) + RWX trampolines.  
  - Relies on pointer side-channels (`lpNext`, prepended segptr metadata); corruption breaks unmap/assert flows.
- **Study notes:** This file is the central place to debug callback shape mismatches (`CALLBACK_WINDOW/TASK/FUNCTION/EVENT`) and header lifecycle bugs.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/mmio16.c`
- **Purpose:** 16-bit MMIO API wrappers, including thunked `IOProc` callback support and segmented buffer tracking.
- **Important symbols:** `mmio_thunk` pool; `MMIO_Callback3216`; `MMIO_Map32To16`/`MMIO_UnMap32To16`; exports like `mmioOpen16`, `mmioGetInfo16`, `mmioInstallIOProc16`.
- **Dependencies:** `mmio*` Win32 APIs, `MapSL/MapLS/UnMapLS`, `WOWCallback16Ex`, `mmio_cs` critical section.
- **Integration role:** Preserves 16-bit MMIO behavior while delegating core I/O to 32-bit MMIO; maintains segmented view of mmio buffers.
- **Risks:**  
  - Fixed thunk cap (`MMIO_MAX_THUNKS=32`).  
  - Some paths still FIXME/not fully handled (e.g., rename with custom non-fourcc proc).  
  - Implicit assumptions about mmio internals (`mmioAdvance16` comment calls this out).
- **Study notes:** Track ownership of mapped buffers carefully; `MMIO_SetSegmentedBuffer` and close/unprepare paths are key for leak prevention.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/mmsystem.c`
- **Purpose:** Main exported 16-bit MMSYSTEM API surface (time, sound, mixer, aux, midi, wave, joystick, task/thread utilities), mostly forwarding to winmm with thunk conversion.
- **Important symbols/config:**  
  - Global lock `mmdrv_cs`.  
  - `MMSYSTEM_MMTIME32to16`.  
  - Timer bridge list (`timer_entry`, `timeCB3216`, `timeSetEvent16/timeKillEvent16`).  
  - Thread/task emulation (`mmTask*`, `mmThread*`, `WINE_mmThreadEntryPoint`).  
  - Device open/message paths using `MMSYSTDRV_AddThunk` + `MMSYSTDRV_Message`.
- **Dependencies:** winmm APIs across mixer/midi/wave/time/joy, WOW thunk helpers, `message16.c` thunk backend, legacy 16-bit loader/task primitives.
- **Integration role:** User-facing compatibility layer; orchestrates per-subsystem thunking and callback routing.
- **Risks:**  
  - Multiple stubs/FIXMEs (`WMMMidiRunOnce16`, `mixerSetControlDetails16`, `joySetCalibration16`, broken `mmTaskCreate16` path).  
  - Legacy concurrency and lifetime complexity in `mmThread*`.  
  - `timeCB3216` argument packing looks suspicious (possible `dw1` low-word mix-up).
- **Study notes:** Best read by subsystem sections; for data corruption issues, follow open/prepare/message/unprepare chains into `message16.c`.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/mmsystem.dll16.spec`
- **Purpose:** Ordinal export table defining 16-bit calling conventions and symbol bindings.
- **Important symbols/config:** Maps ordinals to functions (e.g., `1100 DrvOpen16`, `701 mciSendCommand16`, `1210 mmioOpen16`), includes `stub` entries and Wine-only ordinal `2047 __wine_mmThreadEntryPoint`.
- **Dependencies:** Must stay consistent with implementations in `driver.c`, `mci16.c`, `mmio16.c`, `mmsystem.c`.
- **Integration role:** ABI contract for 16-bit apps expecting classic `MMSYSTEM` ordinal layout.
- **Risks:** Signature/ordinal drift causes hard compatibility breaks; stubbed exports indicate feature gaps.
- **Study notes:** Use this as the authoritative index when tracing unknown calls from legacy binaries.

### FILE: `sources/gaming/wine/dlls/mmsystem.dll16/winemm16.h`
- **Purpose:** Internal shared declarations for DLL16 multimedia thunking.
- **Important symbols:**  
  - Handle conversion macros (`HWAVEOUT_32`, `HWAVEOUT_16`, etc.).  
  - `MMSYSTEM_MapType` enum.  
  - `MMSYSTEM_DriverType` enum.  
  - Thunk API declarations (`MMSYSTDRV_AddThunk`, `MMSYSTDRV_Message`, etc.).  
  - `WINE_MMTHREAD` struct + lifecycle signatures (`WINE_MMTHREAD_CREATED/DELETED`).
- **Dependencies:** `wine/mmsystem16.h`, `wownt32.h`; shared across `mmsystem.c`, `message16.c`, `mci16.c`.
- **Integration role:** Defines the cross-file ABI for thunk dispatch, handle conversion, and mmThread bookkeeping.
- **Risks:** Extensive 16/32 cast macros depend on low-word handle semantics; misuse can cause subtle truncation/lifetime bugs.
- **Study notes:** Keep this header in view while reading implementation files; most cross-module contracts are declared here.

