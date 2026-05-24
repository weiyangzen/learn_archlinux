# Research: sources/gaming/wine/dlls/winmm/playsound.c

Source group: `group-019782-2e947e33ca66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winmm/Makefile.in`

- **Purpose**: Build definition for `winmm.dll` in Wine.
- **Key configuration**
  - `MODULE = winmm.dll`, `IMPORTLIB = winmm`.
  - `EXTRADEFS = -D_WINMM_` toggles internal compile path.
  - `IMPORTS = uuid user32 advapi32 ole32 msacm32`, `DELAYIMPORTS = dinput8`.
  - `SOURCES` includes driver management, joystick, MCI, MMIO, PlaySound, timing, waveform, and resources.
- **Dependencies**: Core Win32/UI/registry/COM libs; delayed DirectInput load for joystick path.
- **Integration role**: Central assembly point of the multimedia subsystem glue code.
- **Risks/notes**: Delay-load `dinput8` means joystick behavior can fail late at runtime; source list reveals broad legacy API surface (higher compatibility burden).

---

## `sources/gaming/wine/dlls/winmm/driver.c`

- **Purpose**: Generic installable-driver lifecycle and dispatch (`OpenDriver*`, `CloseDriver`, `SendDriverMessage`, callbacks).
- **Important symbols**
  - Global driver list: `lpDrvItemList`; synchronization: `mmdriver_lock`.
  - Handle validation: `DRIVER_FindFromHDrvr()` with page-fault guard and `WINE_DI_MAGIC`.
  - Lifecycle: `DRIVER_AddToList()` (`DRV_LOAD/ENABLE/OPEN`), `DRIVER_RemoveFromList()` (`DRV_DISABLE/FREE`).
  - Lookup/config: `DRIVER_GetLibName()` (registry + `SYSTEM.INI` fallback).
  - Notifications: `DriverCallback()` supports window/thread/function/event callback types.
- **Dependencies**: Registry APIs, module loading (`LoadLibraryW`/`GetProcAddress`), WinMM/driver messages, Win32 messaging/events.
- **Integration role**: Base abstraction all higher WinMM domains rely on to bind a driver module to handle-based API calls.
- **Risks**
  - Mixed legacy semantics (registry vs `SYSTEM.INI`) can diverge from modern setups.
  - Session-open two-phase logic (`WINE_GDF_SESSION`) is complex and flagged with `FIXME`.
  - Global mutable list with manual lifetime management is sensitive to ordering/reentrancy.

---

## `sources/gaming/wine/dlls/winmm/joystick.c`

- **Purpose**: WinMM joystick API implementation backed by DirectInput8.
- **Important symbols**
  - Device cache: `instances[16]`, `joysticks[16]`, global `dinput`.
  - State model: `struct joystick_state` (axes, POV, 32 buttons).
  - Data format mapping: `set_data_format()` maps HID usages to WinMM axis layout.
  - Device refresh: `find_joysticks()` with periodic re-enumeration (~2s throttle in callers).
  - APIs: `joyGetDevCaps*`, `joyGetPos*`, capture/timer path (`joySetCapture`, `joystick_timer`).
- **Dependencies**: `dinput8` COM interfaces, HID usage definitions, Win32 timers/messages/events.
- **Integration role**: Compatibility bridge from modern input stack to legacy `joy*` WinMM contract.
- **Risks**
  - Hard caps (`16` devices, `32` buttons) may truncate newer hardware capabilities.
  - Several operations degrade to `JOYERR_PARMS` on failures, limiting diagnosability.
  - Capture polling/message logic is legacy and window-message dependent.

---

## `sources/gaming/wine/dlls/winmm/lolvldrv.c`

- **Purpose**: Low-level multimedia driver registry/dispatch for AUX/MIXER/MIDI/WAVE classes.
- **Important symbols**
  - Per-type state: `llTypes[MMDRV_MAX]` (`wMaxId`, mapper index, ID translation table).
  - Driver table: `MMDrvs[8]`; open handle table: `MM_MLDrvs[40]`.
  - Core routines: `MMDRV_Install`, `MMDRV_InitPerType`, `MMDRV_Message`, `MMDRV_Open/Close/Get`.
  - Bootstrap: `MMDRV_Init()` installs `mmdevapi`, `msacm32.drv` wavemapper, `midimap.dll`.
- **Dependencies**: Generic driver layer (`OpenDriverA`, `DRIVER_FindFromHDrvr`), exported `xxxMessage` entrypoints from installed modules.
- **Integration role**: Device-ID and mapper indirection layer used by higher WinMM wave/midi/mixer APIs.
- **Risks**
  - Fixed-size tables (`MMDrvs[8]`, `MM_MLDrvs[40]`) can exhaust under heavy/open-handle scenarios.
  - Mapper handling uses special `-1` slot and pointer offset tricks (`lpMlds[-1]`), easy to misuse.
  - Multiple `FIXME/NIY` paths in physical feature queries and cleanup behavior.

---

## `sources/gaming/wine/dlls/winmm/mci.c`

- **Purpose**: Full MCI command pipeline (string and message APIs), driver loading, command-table parsing, A/W mapping.
- **Important symbols**
  - Device list: `MciDrivers`; device IDs start at `MCI_MAGIC`.
  - Command table cache: `S_MciCmdTable[MAX_MCICMDTABLE]`, verb index arrays.
  - Core flows: `mciSendStringW`, `MCI_ParseOptArgs`, `MCI_SendCommand`, `MCI_Open/MCI_Close/MCI_SysInfo`.
  - Driver operations: `MCI_LoadMciDriver`, `MCI_FinishOpen`, `MCI_UnLoadMciDriver`.
  - ANSI/Wide translation: `MCI_MapMsgAtoW` and `MCI_UnmapMsgAtoW`.
- **Dependencies**: Driver layer (`SendDriverMessage`, `DRIVER_GetLibName`), registry (`MCI` + extension mappings), resources (`RT_RCDATA` command tables), PlaySound for `MCI_SOUND`.
- **Integration role**: Legacy multimedia command interpreter and dispatcher across device-specific MCI drivers.
- **Risks**
  - File header explicitly notes known thread-safety gaps (command table handling) and TODOs.
  - Manual parser + dynamic param marshalling is error-prone and hard to audit.
  - Auto-open behavior and close semantics have edge cases (including leak warning for async commands).

---

## `sources/gaming/wine/dlls/winmm/mmio.c`

- **Purpose**: MMIO abstraction for buffered file/memory I/O, custom I/O procs, and RIFF chunk operations.
- **Important symbols**
  - Object list: `MMIOList`; per-handle state `WINE_MMIO`.
  - Built-ins: `mmioDosIOProc`, `mmioMemIOProc`; registry list `pIOProcListAnchor`.
  - Buffer engine: `MMIO_SetBuffer`, `MMIO_Flush`, `MMIO_GrabNextBuffer`.
  - Public operations: `mmioOpen*`, `mmioRead/Write/Seek`, `mmioDescend/Ascend/CreateChunk`, `mmioInstallIOProc*`.
- **Dependencies**: Win32 file APIs and old `_lread/_hwrite/_llseek`-style calls; shared `WINMM_cs`.
- **Integration role**: Foundational stream/chunk layer used by WAV/RIFF consumers (notably `PlaySound`).
- **Risks**
  - File comments acknowledge missing thread-safety and incomplete A/W mapping in custom I/O message path.
  - Memory I/O proc has several `FIXME` behaviors (expansion/read/write/seek edge cases).
  - Handle/IOProc lifetime and temp-proc removal can be fragile under concurrent use.

---

## `sources/gaming/wine/dlls/winmm/playsound.c`

- **Purpose**: Implements `PlaySound*`/`sndPlaySound*` using MMIO WAV parsing + waveOut playback.
- **Important symbols**
  - Global playback state: `PlaySoundCurrent`, `bPlaySoundStop`.
  - Worker: `proc_PlaySound()` parses RIFF (`fmt ` + `data`), streams two alternating `WAVEHDR` buffers.
  - Resolution helpers: `get_mmioFromFile`, `get_mmioFromProfile` (profile + AppEvents registry lookup).
  - Control flow: `MULTIMEDIA_PlaySound()` handles sync/async, stop/purge semantics, and single-active-playback coordination.
- **Dependencies**: `mmio*`, `waveOut*`, registry/profile APIs, thread/event primitives, shared `WINMM_cs`.
- **Integration role**: User-facing simple sound playback path and MCI sound backend reuse point.
- **Risks**
  - Global single-instance model serializes playback and can conflict across callers.
  - Uses `THREAD_PRIORITY_TIME_CRITICAL` for async worker (potential scheduling side effects).
  - Some legacy behaviors/fallbacks are heuristic (`SND_ALIAS` mappings, profile/registry precedence).

---

## `sources/gaming/wine/dlls/winmm/resource.h`

- **Purpose**: Resource ID definitions for localized strings used by winmm resources.
- **Important symbols**: `IDS_MAPPER_NAME`, `IDS_VOLUME`, `IDS_MASTER_VOLUME`, `IDS_MUTE`.
- **Dependencies**: Consumed by `.rc` files and UI/resource-loading code.
- **Integration role**: Stable numeric contract between code and compiled resources.
- **Risks/notes**: Small, low-risk header; ID stability matters for localization/resource compatibility.

---

## `sources/gaming/wine/dlls/winmm/time.c`

- **Purpose**: Multimedia timer services (`timeSetEvent`, `timeKillEvent`) with dedicated scheduler thread.
- **Important symbols**
  - Timer slots: `timers[16]`, ID generation via `timers_created`.
  - Thread/sync: `TIME_hMMTimer`, `TIME_cv`, `WINMM_cs`, `TIME_cbcrst`.
  - Scheduler: `TIME_MMSysTimeThread()` + `TIME_MMSysTimeCallback()` nearest-deadline processing.
  - Callback modes: function, event-set, event-pulse; supports `TIME_PERIODIC`, `TIME_KILL_SYNCHRONOUS`.
- **Dependencies**: Win32 threads/condition variables/events, `timeGetTime`, shared winmm critical section.
- **Integration role**: Legacy high-frequency timer API used by older multimedia/game code.
- **Risks**
  - Fixed 16-slot capacity can fail under many concurrent timers.
  - `wResol` accepted but not truly honored (`FIXME`), so behavior may diverge from expectations.
  - Complex lock choreography around callbacks is deadlock-sensitive; correctness relies on strict ordering.

