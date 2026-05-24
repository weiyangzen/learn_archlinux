# Research: sources/gaming/wine/dlls/mciseq/mciseq.spec

Source group: `group-018996-b6d9af789472`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mciseq/Makefile.in`

**Purpose**  
Build definition for Wine’s `mciseq` MCI sequencer driver DLL.

**Important symbols/configuration**  
- `MODULE = mciseq.dll`: output module name.  
- `IMPORTS = winmm user32`: links against multimedia and user APIs.  
- `SOURCES = mcimidi.c`: single implementation unit.

**Dependencies**  
- Build-time dependency on Wine build system conventions (`MODULE`, `IMPORTS`, `SOURCES`).  
- Runtime dependencies implied by imports: `winmm` (MCI/MIDI I/O) and `user32` (callback/window notification paths).

**Integration role**  
- Registers `mcimidi.c` as the entire functional backend for the MCI sequencer device.

**Risks**  
- Single-source implementation means high coupling; any regression in `mcimidi.c` impacts entire module.

**Study notes**  
- Start here to confirm linkage surface before tracing runtime behavior in `mcimidi.c`.

---

## `sources/gaming/wine/dlls/mciseq/mcimidi.c`

**Purpose**  
Implements Wine’s MCI sequencer driver logic: device lifecycle, MIDI file parsing (`MThd`/`MTrk`), playback thread, status/control commands, and MCI notifications.

**Important symbols/configuration**  
- Core state structs: `WINE_MCIMIDI`, `MCI_MIDITRACK`.  
- Entry point: `MCIMIDI_DriverProc` dispatching `DRV_*` and `MCI_*` messages.  
- Lifecycle: `MIDI_drvOpen`, `MIDI_drvClose`, `MIDI_mciOpen`, `MIDI_mciClose`.  
- Playback/control: `MIDI_mciPlay`, `MIDI_mciStop`, `MIDI_mciPause`, `MIDI_mciResume`, `ensurePlayerThread`, `MIDI_player`.  
- Parsing: `MIDI_mciReadMThd`, `MIDI_mciReadMTrk`, `MIDI_mciReadNextEvent`, variable-length and endian readers.  
- Time conversion: `MIDI_ConvertPulseToMS`, `MIDI_ConvertTimeFormatToMS`, `MIDI_ConvertMSToTimeFormat`.  
- Capability/status/info handlers: `MIDI_mciStatus`, `MIDI_mciGetDevCaps`, `MIDI_mciInfo`, `MIDI_mciSet`, `MIDI_mciSeek`.  
- Error mapping: `mmr2mci` translates WinMM errors to MCI errors.  
- Notification model: `MIDI_mciNotify` implements “single pending callback” supersede semantics via `InterlockedExchangePointer`.

**Dependencies**  
- WinMM/MMIO APIs: `midiOutOpen/Close/ShortMsg/Reset`, `mmioOpenW/Read/Seek/Descend/Close`, `mciDriverNotify`, `mciGetDriverData`.  
- Win32 threading/sync: `CreateThread`, `WaitForSingleObject`, `Sleep`, `SetThreadPriority`, `InterlockedExchangePointer`.  
- String/memory conversion: `MultiByteToWideChar`, `HeapAlloc/HeapFree`, `lstrcpyW/lstrcpynW`.  
- Debug infra: `WINE_DEFAULT_DEBUG_CHANNEL(mcimidi)` with `TRACE/WARN/FIXME`.

**Integration role**  
- Acts as the MCI “sequencer” backend in Wine (`MCI_DEVTYPE_SEQUENCER`), bridging MCI command protocol to WinMM MIDI output.  
- Handles both direct MIDI files and RIFF `RMID` container with `data` chunk offset handling.  
- Exposes device capabilities and status in MCI-compatible resource-return format.

**Risks**  
- Documented incompleteness: TODOs for correctness, async command completion, and non-wait behavior.  
- Timing accuracy limitations: conversions assume mostly static tempo; comments acknowledge wrong lengths/positions with tempo changes.  
- Busy-wait pause loop (`while ... == MCI_MODE_PAUSE`) can waste CPU.  
- Thread/state races are possible; many fields are shared across control and player threads with limited synchronization.  
- Partial feature support: SysEx not handled, many meta events only logged, SMPTE path marked untested.  
- Track/event parsing uses fixed-size text buffers (truncation warnings) and some assumptions (event length bounds).  
- Callback semantics are intentionally one-slot; callers expecting queued notifications may see superseded/aborted outcomes.

**Study notes**  
- Command flow to trace first: `MCIMIDI_DriverProc -> MIDI_mciPlay -> ensurePlayerThread -> MIDI_player`.  
- File-load path to trace second: `MIDI_mciOpen -> (RMID detect) -> MIDI_mciReadMThd -> per-track scan`.  
- Status correctness hotspots: `dwPositionMS`, `dwPulse`, tempo updates (`0x51` meta), and `MCI_STATUS_LENGTH/POSITION`.  
- If modifying behavior, validate `MCI_NOTIFY_*` transitions carefully (`SUCCESSFUL`, `ABORTED`, `SUPERSEDED`, `FAILURE`).

---

## `sources/gaming/wine/dlls/mciseq/mciseq.spec`

**Purpose**  
Exports the driver entrypoint symbol for Wine module loading.

**Important symbols/configuration**  
- `@ stdcall -private DriverProc(long long long long long) MCIMIDI_DriverProc`

**Dependencies**  
- Ties module export ABI to `MCIMIDI_DriverProc` implementation in `mcimidi.c`.  
- `-private` indicates internal/private export behavior in Wine’s spec system.

**Integration role**  
- Enables the multimedia driver framework to invoke this DLL’s `DriverProc` dispatch function.

**Risks**  
- Signature/export mismatch would break all message dispatch at runtime.

**Study notes**  
- Keep this spec aligned with `MCIMIDI_DriverProc` calling convention and parameters when refactoring.

