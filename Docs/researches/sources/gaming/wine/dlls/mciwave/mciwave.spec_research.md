# Research: sources/gaming/wine/dlls/mciwave/mciwave.spec

Source group: `group-018997-4d255cbca9c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mciwave/Makefile.in`
- **Purpose**: Build definition for Wine’s `mciwave.dll` MCI waveform-audio driver module.
- **Important symbols/configuration**:
  - `MODULE = mciwave.dll`
  - `IMPORTS = winmm user32` (core multimedia + UI/notification support)
  - `SOURCES = mciwave.c` (single translation unit)
- **Dependencies**: Links against Wine/Win32 multimedia stack (`winmm`) and window messaging APIs (`user32`).
- **Integration role**: Registers this DLL into Wine’s build so MCI wave commands are routed to `MCIWAVE_DriverProc`.
- **Risks**:
  - Single-source module increases coupling; any regression in `mciwave.c` breaks whole driver.
  - Import surface is small but tightly tied to legacy WinMM/MCI behavior compatibility.
- **Study notes**:
  - Start here to confirm module boundaries and external DLL dependencies before diving into runtime behavior.

### `sources/gaming/wine/dlls/mciwave/mciwave.c`
- **Purpose**: Full implementation of Wine’s MCI waveform-audio driver: open/play/record/stop/pause/resume/seek/save/status/devcaps/info handling via WinMM wave APIs and RIFF/WAV I/O.
- **Important symbols/configuration**:
  - `WINE_MCIWAVE`: central per-device state (`hWave`, `hFile`, `lpWaveFormat`, `dwStatus`, position/time format, callback/event sync, RIFF chunk metadata).
  - Async infrastructure: `MCI_SendCommandAsync`, `MCI_SCAStarter`, `struct SCA` (spawns thread, forces `MCI_WAIT` in worker).
  - Device lifecycle: `WAVE_drvOpen`, `WAVE_drvClose`, `WAVE_mciOpen`, `WAVE_mciClose`, `WAVE_mciGetOpenDev`.
  - Data/time conversion: `WAVE_ConvertByteToTimeFormat`, `WAVE_ConvertTimeFormatToByte` for `MCI_FORMAT_MILLISECONDS/BYTES/SAMPLES`.
  - WAV/RIFF handling: `WAVE_mciReadFmt`, `WAVE_mciCreateRIFFSkeleton`, `WAVE_mciOpenFile`, `create_tmp_file`.
  - Playback/record engines: `WAVE_mciPlay`, `WAVE_mciRecord` with callback-driven double buffering and event-count synchronization.
  - Dispatcher: `MCIWAVE_DriverProc` maps `DRV_*` and `MCI_*` messages to handlers.
- **Dependencies**:
  - Win32/Wine headers: `mmddk.h`, `digitalv.h`, `wownt32.h`, `wine/debug.h`, etc.
  - WinMM APIs: `waveOut*`, `waveIn*`, `mmio*`, `mciDriverNotify`, `mciGet/SetDriverData`.
  - Threading/sync APIs: `CreateThread`, `CreateEventW`, `WaitForMultipleObjects`, `Interlocked*`.
- **Integration role**:
  - Acts as the MCI backend for waveform audio commands in Wine.
  - Bridges high-level MCI command semantics (including notify behavior and status resources) to low-level wave input/output devices and RIFF file handling.
- **Risks**:
  - Concurrency complexity: shared mutable state (`dwStatus`, `hCallback`, `dwEventCount`) across callbacks/threads; race windows are explicitly acknowledged in comments.
  - Busy-wait (`Sleep(10)`) during stop path can be timing-sensitive and fragile under load.
  - Memory management asymmetry: mixture of `HeapAlloc`, `malloc/calloc/free`; correctness depends on strict path discipline.
  - Known behavioral gaps/FIXMEs: unsupported commands, incomplete `MCI_WAIT` in save, resume/play notification differences, limited decompression/seek correctness assumptions.
  - File-save semantics caveat noted in comments (`Save` rename behavior across repeated saves/original filename handling).
- **Study notes**:
  - Read `MCIWAVE_DriverProc` first for control-flow map.
  - Then trace `WAVE_mciOpen` → `WAVE_mciPlay`/`WAVE_mciRecord` → callback + wait loops.
  - Pay close attention to notification supersession model (`WAVE_mciNotify`) and state transitions (`STOP/PLAY/RECORD/PAUSE/NOT_READY`).

### `sources/gaming/wine/dlls/mciwave/mciwave.spec`
- **Purpose**: Export specification for the DLL entrypoint consumed by Wine/WinMM driver loading.
- **Important symbols/configuration**:
  - `@ stdcall -private DriverProc(long long long long long) MCIWAVE_DriverProc`
- **Dependencies**: ABI contract between loader/driver manager and `mciwave.c` implementation.
- **Integration role**: Exposes `DriverProc` as private stdcall symbol, binding runtime driver messages to `MCIWAVE_DriverProc`.
- **Risks**:
  - Signature/ABI mismatch here would break driver invocation even if C implementation is correct.
- **Study notes**:
  - Keep this in sync with `MCIWAVE_DriverProc` prototype and calling convention during refactors.

